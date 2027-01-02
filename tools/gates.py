#!/usr/bin/env python3
"""一堂課能不能交付。數字關卡由程式擋，判斷關卡由人簽核。不需要語音模型。

python3 tools/gates.py nearest-point
python3 tools/gates.py nearest-point --sign 聽感 --by 名字 --note 聽了什麼
python3 tools/gates.py nearest-point --release   # 還有未簽核就失敗
"""

import argparse
import json
import sys
from datetime import date
from hashlib import sha256

import yaml

from understanding import PROFILE, ROOT, clip_id, lines, read, validate

GATES = json.loads(PROFILE.with_name("gates.json").read_text("utf8"))


def failures(clip):
    """一句錄音沒過的關卡。錄音當下與交付前用同一把尺。"""
    g = GATES["voice"]
    return [
        name
        for name, bad in (
            ("咬字", clip["score"] < g["pinyin"]),
            ("數字", clip["numerals"] < g["numerals"]),
            ("聲紋", clip["speaker"] < g["speaker"]),
            ("收尾", clip["runaway"]),
        )
        if bad
    ]


def voice(data, report, folder, profile):
    """核對錄音是不是這份課稿、這個聲線、這些檔案，再看門檻。"""
    g, problems = GATES["voice"], []
    reference = PROFILE.with_name(profile["reference"]).read_bytes()
    if not (
        sha256(reference).hexdigest()
        == profile["reference_sha256"]
        == report["reference_sha256"]
    ):
        problems.append("參考音和定版聲線不同")
    clips = {c["clip"]: c for c in report["clips"]}
    wanted = {clip_id(s, profile) for s in lines(data)}
    if wanted != set(clips):
        problems.append(f"課稿與錄音對不上 {len(wanted ^ set(clips))} 句")
    for code in sorted(wanted & set(clips)):
        clip, path = clips[code], folder / f"{code}.mp3"
        if (
            not path.is_file()
            or sha256(path.read_bytes()).hexdigest() != clip["sha256"]
        ):
            problems.append(f"{code} 檔案缺少或和報告不同")
        if failures(clip):
            problems.append(
                f"{code} {'、'.join(failures(clip))}｜{clip['expected']}｜{clip['heard']}"
            )
    if clips:
        base = report["reference_pitch"]
        steady = sum(
            abs(c["pitch"] / base - 1) <= g["pitch_drift"] for c in clips.values()
        ) / len(clips)
        if steady < g["pitch_share"]:
            problems.append(f"音高穩定的句子只有 {steady:.0%}")
        summary = (
            f"{len(clips)} 句，{sum(c['seconds'] for c in clips.values()):.0f} 秒，"
            f"咬字最低 {min(c['score'] for c in clips.values()):.3f}，"
            f"數字最低 {min(c['numerals'] for c in clips.values()):.0%}，"
            f"聲紋最低 {min(c['speaker'] for c in clips.values()):.3f}，"
            f"音高穩定 {steady:.0%}"
        )
    else:
        summary = "沒有錄音"
    return summary, problems


def fingerprint(lid, item):
    """會影響這項判斷的來源檔。改了就要重看。重錄旁白只讓聽感失效。"""
    folder, digest = ROOT / "lessons" / lid, sha256()
    names = ("film.yaml", "voice-report.json" if item == "聽感" else "scene.js")
    for name in names:
        path = folder / name
        digest.update(path.read_bytes() if path.is_file() else b"-")
    return digest.hexdigest()[:16]


def reviews(lid):
    path = ROOT / "lessons" / lid / "review.yaml"
    return (yaml.safe_load(path.read_text("utf8")) or {}) if path.is_file() else {}


def sign(lid, item, by, note):
    if item not in GATES["review"]:
        raise ValueError("可簽核的項目有 " + "、".join(GATES["review"]))
    if not (by and note):
        raise ValueError("簽核要寫 --by 是誰，以及 --note 看了或聽了什麼")
    signed = reviews(lid)
    signed[item] = {
        "by": by,
        "date": date.today().isoformat(),
        "note": note,
        "version": fingerprint(lid, item),
    }
    (ROOT / "lessons" / lid / "review.yaml").write_text(
        yaml.safe_dump(signed, allow_unicode=True, sort_keys=False), "utf8"
    )


def unsigned(lid):
    signed = reviews(lid)
    return {
        item: "改過之後還沒重看" if item in signed else "還沒有人看"
        for item in GATES["review"]
        if signed.get(item, {}).get("version") != fingerprint(lid, item)
    }


def check(lid):
    """回傳所有數字關卡的問題，並印出每一關的實測。"""
    problems = []

    def gate(name, summary, found):
        print("通過  " if not found else "沒過  ", name, "｜", summary)
        for problem in found:
            print("        ", problem)
        problems.extend(found)

    data = read(lid)
    gate("課稿結構", data["title"], validate(data))
    verify = ROOT / "lessons" / lid / "verify.js"
    gate(
        "獨立驗算",
        "誤差由 tools/test_page.js 實跑",
        [] if verify.is_file() else ["缺 verify.js"],
    )
    report = ROOT / "lessons" / lid / "voice-report.json"
    if report.is_file():
        profile = json.loads(PROFILE.read_text("utf8"))
        gate(
            "旁白",
            *voice(
                data,
                json.loads(report.read_text("utf8")),
                ROOT / "site" / lid / "voice",
                profile,
            ),
        )
    else:
        print("略過   旁白｜沒有錄音報告，只能交付無聲版")
    return problems


def main():
    cli = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    cli.add_argument("lesson")
    cli.add_argument("--sign", metavar="項目")
    cli.add_argument("--by")
    cli.add_argument("--note")
    cli.add_argument("--release", action="store_true", help="判斷關卡也要全部簽核")
    args = cli.parse_args()
    try:
        if args.sign:
            sign(args.lesson, args.sign, args.by, args.note)
        problems = check(args.lesson)
    except (ValueError, OSError) as error:
        cli.error(str(error))
    waiting = unsigned(args.lesson)
    for item, why in waiting.items():
        print("待簽核", item, "｜", why, "｜", GATES["review"][item])
    if problems:
        sys.exit(f"{len(problems)} 項沒過，不能交付")
    print("可以發布" if not waiting else f"數字關卡全過。還差 {len(waiting)} 項人工判斷")
    if args.release and waiting:
        sys.exit(1)


if __name__ == "__main__":
    main()
