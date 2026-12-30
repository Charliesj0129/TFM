#!/usr/bin/env python3
"""理解模式的離線旁白。先試聲，再依每一句的唸法合成與聽寫。"""

import argparse
import json
import os
import re
import shutil
import subprocess
from difflib import SequenceMatcher
from hashlib import sha256
from pathlib import Path

import numpy as np
import sherpa_onnx as so
from opencc import OpenCC
from pypinyin import lazy_pinyin
from understanding import PROFILE, ROOT, checked, clip_id, lines, speech

CONFIG = json.loads(PROFILE.read_text("utf8"))
MODELS = Path(os.environ.get("SF_MODELS", ROOT / "models"))
CACHE = ROOT / "work" / "voice"
SAMPLES = [
    "先看那個點。我們把它往右挪一點。",
    "如果只能沿著這條線走，你會停在哪裡？",
    "剩下的那一小段，剛好跟路垂直。",
]


def model():
    folder = MODELS / CONFIG["model"]
    if not (folder / "model.onnx").is_file():
        raise SystemExit("找不到 Kokoro，請先跑 bash tools/setup_voice.sh")
    kokoro = so.OfflineTtsKokoroModelConfig(
        model=str(folder / "model.onnx"),
        voices=str(folder / "voices.bin"),
        tokens=str(folder / "tokens.txt"),
        data_dir=str(folder / "espeak-ng-data"),
        dict_dir=str(folder / "dict"),
        lexicon=f"{folder}/lexicon-us-en.txt,{folder}/lexicon-zh.txt",
    )
    cfg = so.OfflineTtsModelConfig(kokoro=kokoro, num_threads=2)
    return so.OfflineTts(
        so.OfflineTtsConfig(model=cfg, rule_fsts=str(folder / "number-zh.fst"))
    )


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


def encode(tts, text, speaker, speed, output):
    generated = tts.generate(text, sid=speaker, speed=speed)
    samples = np.asarray(generated.samples, dtype=np.float32)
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
            str(generated.sample_rate),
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


def audit(asr, text, wav):
    stream = asr.create_stream()
    stream.accept_waveform(16000, wav)
    asr.decode_stream(stream)
    transcript = stream.result.text

    def sounds(s):
        return lazy_pinyin(re.sub(r"[^\u4e00-\u9fff]", "", s))

    expected = sounds(text)
    score = (
        SequenceMatcher(None, expected, sounds(transcript)).ratio() if expected else 0
    )
    return score, transcript


def audition():
    import parselmouth

    folder = CACHE / "audition"
    folder.mkdir(parents=True, exist_ok=True)
    cc, tts, asr = OpenCC("tw2s"), model(), recognizer()
    for sid in (63, 75, 77, 87, 94, 99):
        freq, scores = [], []
        for i, sample in enumerate(SAMPLES):
            path = folder / f"{sid}-{i}.mp3"
            text = cc.convert(sample)
            encode(tts, text, sid, 1.0, path)
            wav = decode(path)
            f0 = (
                parselmouth.Sound(wav, sampling_frequency=16000)
                .to_pitch(pitch_floor=75, pitch_ceiling=350)
                .selected_array["frequency"]
            )
            freq.extend(f0[f0 > 0])
            score, heard = audit(asr, text, wav)
            scores.append(score)
            print(sid, i, f"{len(wav)/16000:.2f}s {score:.3f}", heard)
        print(f"sid={sid} median={np.median(freq):.1f} Hz match={np.mean(scores):.3f}")


def sample(output):
    """短試聽保留觀察與收束的停頓。中間的固定空白只供比較聲線。"""
    if output.suffix.lower() != ".mp3" or output.exists():
        raise SystemExit("試聽請選尚未使用的 .mp3 檔名")
    output.parent.mkdir(parents=True, exist_ok=True)
    folder = CACHE / "preview"
    folder.mkdir(parents=True, exist_ok=True)
    cc = OpenCC(CONFIG["converter"])
    tts = None
    chunks = []
    rate = CONFIG["sample_rate"]
    for message, pause in zip(SAMPLES, (0.6, 2.5, 1.25)):
        path = folder / (clip_id({"say": message}, CONFIG) + ".mp3")
        if not path.exists():
            tts = tts or model()
            encode(tts, cc.convert(message), CONFIG["speaker"], CONFIG["speed"], path)
        chunks.append(decode(path, rate))
        chunks.append(np.zeros(int(pause * rate), dtype=np.float32))
    signal = np.concatenate(chunks)
    subprocess.run(
        [
            "ffmpeg",
            "-n",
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
            "-b:a",
            CONFIG["bitrate"],
            str(output),
        ],
        input=signal.tobytes(),
        check=True,
    )
    print(
        f"三句試聽 {output.name}，{len(signal)/rate:.1f} 秒，原生聲線 {CONFIG['speaker']}。"
    )


def render(lid, recheck=False):
    data = checked(lid)
    cc = OpenCC(CONFIG["converter"])
    folder = CACHE / lid
    folder.mkdir(parents=True, exist_ok=True)
    tts = asr = None
    report = []
    jobs = {clip_id(s, CONFIG): cc.convert(speech(s)) for s in lines(data)}
    for code, message in jobs.items():
        path = folder / f"{code}.mp3"
        existing = ROOT / "site" / lid / "voice" / path.name
        result = path.with_suffix(".json")
        if not path.exists() and existing.exists():
            shutil.copy2(existing, path)
        if not path.exists():
            tts = tts or model()
            encode(tts, message, CONFIG["speaker"], CONFIG["speed"], path)
        signature = sha256(path.read_bytes()).hexdigest()
        audit_data = json.loads(result.read_text("utf8")) if result.exists() else {}
        if recheck or audit_data.get("sha256") != signature:
            asr = asr or recognizer()
            wav = decode(path)
            score, heard = audit(asr, message, wav)
            result.write_text(
                json.dumps(
                    {
                        "clip": code,
                        "sha256": signature,
                        "seconds": len(wav) / 16000,
                        "score": score,
                        "expected": message,
                        "heard": heard,
                    },
                    ensure_ascii=False,
                ),
                "utf8",
            )
        report.append(json.loads(result.read_text("utf8")))
    (folder / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), "utf8"
    )
    flagged = [r["clip"] for r in report if r["score"] < 0.93]
    print(
        f"{lid}｜{len(jobs)} 個片段，{sum(r['seconds'] for r in report):.1f} 秒，"
        f"平均拼音相符 {np.mean([r['score'] for r in report]):.3f}，"
        f"須複聽 {len(flagged)} 句。明細只留在 work/voice/{lid}/report.json。"
    )
    if flagged:
        print("請複聽", *flagged)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lesson", nargs="?")
    examples = parser.add_mutually_exclusive_group()
    examples.add_argument(
        "--audition", action="store_true", help="六聲線各三句，另需 praat-parselmouth"
    )
    examples.add_argument("--sample", type=Path, help="用選定聲線輸出三句試聽 MP3")
    parser.add_argument("--recheck", action="store_true", help="已有的音檔再聽寫一次")
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        parser.error("請先安裝 ffmpeg 並確認能從 PATH 執行")
    if args.sample:
        sample(args.sample)
    elif args.audition:
        audition()
    elif args.lesson:
        render(args.lesson, args.recheck)
    else:
        parser.error("請指定課程代號或 --audition")
