#!/usr/bin/env python3
"""理解模式的離線旁白。先試聲，再依每一句的唸法合成與聽寫。"""

import argparse
import json
import os
import re
import shutil
import subprocess
from concurrent.futures import ProcessPoolExecutor
from difflib import SequenceMatcher
from functools import partial
from hashlib import sha256
from multiprocessing import get_context
from pathlib import Path

import numpy as np
import sherpa_onnx as so
from gates import GATES, failures
from opencc import OpenCC
from pypinyin import lazy_pinyin
from understanding import PROFILE, ROOT, checked, clip_id, lines, speech

CONFIG = json.loads(PROFILE.read_text("utf8"))
MODELS = Path(os.environ.get("SF_MODELS", ROOT / "models"))
CACHE = ROOT / "work" / "voice"
REFERENCE = PROFILE.with_name(CONFIG["reference"])
SAMPLES = [
    "先看那個點。我們把它往右挪一點。",
    "如果只能沿著這條線走，你會停在哪裡？",
    "剩下的那一小段，剛好跟路垂直。",
]


def model(kind):
    """kind 是 design 或 clone。有 CUDA 走 Torch 圖，沒有就走 GGML，介面相同。"""
    import torch
    from faster_qwen3_tts import FasterQwen3TTS

    if torch.cuda.is_available():
        return FasterQwen3TTS.from_pretrained(CONFIG["models"][kind])
    talker, codec = (MODELS / "qwen3-tts" / CONFIG["gguf"][k] for k in (kind, "codec"))
    if not (talker.is_file() and codec.is_file()):
        raise SystemExit("找不到 Qwen3-TTS，請先跑 bash tools/setup_voice.sh")
    return FasterQwen3TTS.from_pretrained(
        CONFIG["models"][kind],
        backend="ggml",
        gguf_talker_path=talker,
        gguf_codec_path=codec,
    )


def seeded(tts, seed):
    """兩個後端各自固定亂數，重錄同一句才比得出差別。"""
    import torch

    torch.manual_seed(seed)
    if hasattr(tts, "runtime"):
        plain = type(tts.runtime).synthesize
        tts.runtime.synthesize = partial(plain, tts.runtime, seed=seed)
    return tts


def design(tts, text, instruct, seed):
    audio, rate = seeded(tts, seed).generate_voice_design(
        text=text, instruct=instruct, language=CONFIG["language"]
    )
    return audio[0], rate


def narrate(tts, text, seed):
    audio, rate = seeded(tts, seed).generate_voice_clone(
        text=text,
        language=CONFIG["language"],
        ref_audio=str(REFERENCE),
        ref_text=CONFIG["reference_text"],
        max_new_tokens=limit(text),
    )
    return audio[0], rate


def limit(text):
    """每秒 12.5 格。給一般語速兩倍以上的空間，擋住不肯收尾的合成。"""
    return 60 + 8 * len(text)


def pitch(wav, rate=16000):
    import parselmouth

    f0 = (
        parselmouth.Sound(np.asarray(wav, dtype=float), sampling_frequency=rate)
        .to_pitch(pitch_floor=75, pitch_ceiling=500)
        .selected_array["frequency"]
    )
    return f0[f0 > 0]


def recognizer():
    folder = MODELS / "sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17"
    if not (folder / "model.int8.onnx").is_file():
        raise SystemExit("找不到 SenseVoice，請先跑 bash tools/setup_voice.sh")
    return so.OfflineRecognizer.from_sense_voice(
        model=str(folder / "model.int8.onnx"),
        tokens=str(folder / "tokens.txt"),
        language="zh",
        use_itn=False,
        num_threads=2,
    )


def encode(samples, rate, output):
    samples = np.asarray(samples, dtype=np.float32)
    if (
        not samples.size
        or not np.isfinite(samples).all()
        or np.abs(samples).max() < 0.001
    ):
        raise ValueError("語音為空或失真")
    mp3 = subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-f",
            "f32le",
            "-ar",
            str(rate),
            "-ac",
            "1",
            "-i",
            "-",
            "-af",
            CONFIG["filter"],
            "-ar",
            str(CONFIG["sample_rate"]),
            "-b:a",
            CONFIG["bitrate"],
            "-f",
            "mp3",
            "-",
        ],
        input=samples.tobytes(),
        capture_output=True,
        check=True,
    ).stdout
    output.write_bytes(mp3)


def decode(file, rate=16000):
    data = subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-i",
            str(file),
            "-f",
            "f32le",
            "-ar",
            str(rate),
            "-ac",
            "1",
            "-",
        ],
        capture_output=True,
        check=True,
    ).stdout
    return np.frombuffer(data, dtype=np.float32)


def sounds(s):
    return lazy_pinyin(re.sub(r"[^\u4e00-\u9fff]", "", s))


def audit(asr, text, wav):
    stream = asr.create_stream()
    stream.accept_waveform(16000, wav)
    asr.decode_stream(stream)
    heard = stream.result.text
    expected = sounds(text)
    score = SequenceMatcher(None, expected, sounds(heard)).ratio() if expected else 0
    return score, heard


def numerals(text, heard):
    """數字、正負與分母唸對的比例。整句九成相符，也可能剛好錯在數字上。"""
    chars = re.sub(r"[^\u4e00-\u9fff]", "", text)
    match = SequenceMatcher(None, sounds(text), sounds(heard), autojunk=False)
    right = {
        i for a, _, size in match.get_matching_blocks() for i in range(a, a + size)
    }
    marks = [i for i, c in enumerate(chars) if c in "零一二两三四五六七八九十百千万点负"]
    return sum(i in right for i in marks) / len(marks) if marks else 1.0


def speaker(tts, path):
    """聲紋向量。只用來攔住明顯跑掉的一句，沒有校準成辨識真人的工具。"""
    if hasattr(tts, "runtime"):
        vector = tts.runtime.extract_voice_ref(decode(path, 24000)).ref_spk_emb
    else:
        prompt = tts.model.create_voice_clone_prompt(
            ref_audio=(decode(path, 24000), 24000), x_vector_only_mode=True
        )
        vector = prompt[0].ref_spk_embedding.float().cpu().numpy()
    vector = np.asarray(vector, dtype=np.float32).ravel()
    return vector / np.linalg.norm(vector)


def audition():
    """每段描述配兩個亂數，各唸同一段稿。人耳挑，數字只拿來排除壞掉的。"""
    import soundfile as sf

    folder = CACHE / "audition"
    folder.mkdir(parents=True, exist_ok=True)
    tts, asr = model("design"), recognizer()
    # 描述另存一檔。加候選不會改變錄音代號，也就不必重錄。
    designs = json.loads(PROFILE.with_name("voice-designs.json").read_text("utf8"))
    for name, instruct in designs["designs"].items():
        for seed in (1, 2):
            path = folder / f"{name}-{seed}.wav"
            if not path.exists():
                sf.write(path, *design(tts, CONFIG["reference_text"], instruct, seed))
            wav = decode(path)
            f0 = pitch(wav)
            low, high = np.percentile(f0, [10, 90])
            score, heard = audit(asr, CONFIG["reference_text"], wav)
            print(
                f"{path.relative_to(ROOT)} {len(wav)/16000:.1f}s "
                f"{np.median(f0):.0f} Hz 起伏 {12*np.log2(high/low):.1f} 半音 "
                f"{score:.3f} {heard}",
                flush=True,
            )


def adopt(path, text):
    """換全站聲線。參考音一換，錄音代號全變，舊錄音不會混進新課。"""
    import soundfile as sf

    audio, rate = sf.read(path)
    sf.write(REFERENCE, audio, rate, subtype="PCM_16")
    CONFIG["reference_text"] = text
    CONFIG["reference_sha256"] = sha256(REFERENCE.read_bytes()).hexdigest()
    PROFILE.write_text(json.dumps(CONFIG, ensure_ascii=False, indent=2) + "\n", "utf8")
    print(f"參考音改為 {path}。接著要重錄每一堂課。")


def sample(output):
    """短試聽保留觀察與收束的停頓。中間的固定空白只供比較聲線。"""
    if output.suffix.lower() != ".mp3" or output.exists():
        raise SystemExit("試聽請選尚未使用的 .mp3 檔名")
    output.parent.mkdir(parents=True, exist_ok=True)
    cc = OpenCC(CONFIG["converter"])
    jobs = {clip_id({"say": m}, CONFIG): cc.convert(m) for m in SAMPLES}
    record([(CACHE / "preview", code, text) for code, text in jobs.items()], 1)
    chunks, rate = [], CONFIG["sample_rate"]
    for code, pause in zip(jobs, (0.6, 2.5, 1.25)):
        chunks.append(decode(CACHE / "preview" / f"{code}.mp3", rate))
        chunks.append(np.zeros(int(pause * rate), dtype=np.float32))
    signal = np.concatenate(chunks)
    encoder = f"ffmpeg -n -loglevel error -f f32le -ar {rate} -ac 1 -i -".split()
    subprocess.run(
        [*encoder, "-b:a", CONFIG["bitrate"], str(output)],
        input=signal.tobytes(),
        check=True,
    )
    print(f"三句試聽 {output.name}，{len(signal)/rate:.1f} 秒。")


TOOLS = {}


def take(job):
    """錄一句就驗一句。沒過就換亂數，仍不過則留下問題最少的一次，列為必聽。"""
    folder, code, text = job
    path, result = folder / f"{code}.mp3", folder / f"{code}.json"
    if not TOOLS:
        TOOLS.update(tts=model("clone"), asr=recognizer())
        TOOLS["voice"] = speaker(TOOLS["tts"], REFERENCE)
    folder.mkdir(parents=True, exist_ok=True)
    old = result.with_suffix(".old")
    known = json.loads(old.read_text("utf8")) if old.exists() else {}
    first = CONFIG["seed"]
    seeds = [None] if path.exists() else range(first, first + GATES["voice"]["takes"])
    best = None
    for seed in seeds:
        trial = path if seed is None else folder / f"{code}.{seed}.tmp"
        if seed is not None:
            encode(*narrate(TOOLS["tts"], text, seed), trial)
        wav = decode(trial)
        score, heard = audit(TOOLS["asr"], text, wav)
        f0 = pitch(wav)
        seconds = len(wav) / 16000
        data = {
            "clip": code,
            "sha256": sha256(trial.read_bytes()).hexdigest(),
            "seconds": round(seconds, 2),
            "score": round(score, 3),
            "numerals": round(numerals(text, heard), 3),
            "speaker": round(float(speaker(TOOLS["tts"], trial) @ TOOLS["voice"]), 4),
            "pitch": round(float(np.median(f0)), 1) if f0.size else 0,
            "runaway": seconds >= limit(text) / 12.5 - 0.5,
            "seed": known.get("seed") if seed is None else seed,
            "expected": text,
            "heard": heard,
        }
        rank = (-len(failures(data)), data["score"])
        if best is None or rank > best[0]:
            best = (rank, data, trial)
        if not failures(data):
            break
    _, data, trial = best
    if trial != path:
        trial.replace(path)
        for extra in folder.glob(f"{code}.*.tmp"):
            extra.unlink()
    result.write_text(json.dumps(data, ensure_ascii=False), "utf8")
    return f"{folder.name} {code} {data['seconds']}s {failures(data) or '通過'}"


def record(jobs, workers):
    jobs = [
        (folder, code, text)
        for folder, code, text in jobs
        if not (folder / f"{code}.json").exists()
        or not (folder / f"{code}.mp3").exists()
    ]
    if not jobs:
        return
    # 長句先錄，最後才不會只剩一個程序在等。
    jobs.sort(key=lambda job: -len(job[2]))
    if workers == 1:
        for n, job in enumerate(jobs, 1):
            print(f"[{n}/{len(jobs)}]", take(job), flush=True)
        return
    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as pool:
        for n, line in enumerate(pool.map(take, jobs), 1):
            print(f"[{n}/{len(jobs)}]", line, flush=True)


def render(lessons, workers, recheck=False):
    cc = OpenCC(CONFIG["converter"])
    plan = {}
    for lid in lessons:
        folder = CACHE / lid
        folder.mkdir(parents=True, exist_ok=True)
        plan[lid] = {
            clip_id(s, CONFIG): cc.convert(speech(s)) for s in lines(checked(lid))
        }
        for code in plan[lid]:
            path, result = folder / f"{code}.mp3", folder / f"{code}.json"
            existing = ROOT / "site" / lid / "voice" / path.name
            if not path.exists() and existing.exists():
                shutil.copy2(existing, path)
            if path.exists() and result.exists():
                known = json.loads(result.read_text("utf8")).get("sha256")
                if recheck or known != sha256(path.read_bytes()).hexdigest():
                    # 留著檔案供查亂數，改名後會重驗。
                    result.replace(result.with_suffix(".old"))
    record(
        [(CACHE / lid, code, t) for lid in plan for code, t in plan[lid].items()],
        workers,
    )
    for lid, jobs in plan.items():
        folder = CACHE / lid
        report = [json.loads((folder / f"{c}.json").read_text("utf8")) for c in jobs]
        # 這份隨課程進版本庫。沒有模型的人也能核對錄音與門檻。
        manifest = {
            "reference_sha256": CONFIG["reference_sha256"],
            "reference_pitch": round(float(np.median(pitch(decode(REFERENCE)))), 1),
            "clips": report,
        }
        (ROOT / "lessons" / lid / "voice-report.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", "utf8"
        )
        print(f"{lid}｜{len(report)} 段，{sum(r['seconds'] for r in report):.1f} 秒")
        for r in report:
            if failures(r):
                print("  必聽", r["clip"], failures(r), r["expected"], "｜", r["heard"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lessons", nargs="*")
    examples = parser.add_mutually_exclusive_group()
    examples.add_argument(
        "--audition", action="store_true", help="依 voice-designs.json 的描述設計候選聲線"
    )
    examples.add_argument("--adopt", type=Path, help="把選中的候選設為全站參考音")
    parser.add_argument("--text", help="配合 --adopt，參考音的簡體逐字稿")
    examples.add_argument("--sample", type=Path, help="用選定聲線輸出三句試聽 MP3")
    parser.add_argument("--recheck", action="store_true", help="已有的音檔再聽寫一次")
    parser.add_argument(
        "--jobs", type=int, default=1, help="同時錄幾句，每個約用 2 核與 5 GB 記憶體"
    )
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        parser.error("請先安裝 ffmpeg 並確認能從 PATH 執行")
    if args.sample:
        sample(args.sample)
    elif args.adopt:
        if not args.text:
            parser.error("--adopt 要附 --text，寫參考音唸的簡體逐字稿")
        adopt(args.adopt, args.text)
    elif args.audition:
        audition()
    elif args.lessons:
        render(args.lessons, max(1, args.jobs), args.recheck)
    else:
        parser.error("請指定課程代號或 --audition")
