#!/usr/bin/env python3
"""講演模式的旁白。聲線、音量和錄音關卡和理解模式同一套，規矩在 docs/voice.md。

python3 tools/lecture_voice.py gate-line --list      先看每一句怎麼念
python3 tools/lecture_voice.py gate-line --jobs 2    錄音，每句錄完就驗，沒過最多重錄三次
python3 tools/lecture_voice.py gate-line --report    只看哪些句子要人聽
--lines 檔案   在別台機器錄的時候，只帶一份一行一句的稿子過去

錄音按聲線和唸法存檔，改一句只重錄一句，中途停掉再跑會接著錄。"""

import argparse
import json
import sys
from pathlib import Path

from understanding import PROFILE, ROOT, clip_id

CONFIG = json.loads(PROFILE.read_text("utf8"))


def code(text):
    return clip_id({"say": text}, CONFIG)


def folder(lid):
    return ROOT / "work" / lid / "voice"


def script(lid, path=None):
    """這一課要錄的句子，重複的只錄一次。"""
    if path:
        rows = Path(path).read_text("utf8").splitlines()
    else:
        film = json.loads((ROOT / "work" / lid / "film.json").read_text("utf8"))
        rows = [b["say"] for b in film["beats"] if b.get("say")]
    return list(dict.fromkeys(r for r in rows if r.strip()))


def report(lid, rows):
    """整課的錄音報告，回傳沒過關的句子"""
    from gates import GATES, failures

    clips = []
    for text in rows:
        path = folder(lid) / f"{code(text)}.json"
        if path.is_file():
            clips.append(json.loads(path.read_text("utf8")))
    if not clips:
        return ["還沒有錄音"]
    bad = [f"{'、'.join(failures(c))}｜{c['expected']}｜{c['heard']}" for c in clips if failures(c)]
    base = sorted(c["pitch"] for c in clips)[len(clips) // 2]
    steady = sum(abs(c["pitch"] / base - 1) <= GATES["voice"]["pitch_drift"] for c in clips) / len(clips)
    print(
        f"{len(clips)}/{len(rows)} 句，{sum(c['seconds'] for c in clips) / 60:.1f} 分鐘，"
        f"咬字平均 {sum(c['score'] for c in clips) / len(clips):.3f}，"
        f"聲紋最低 {min(c['speaker'] for c in clips):.3f}，音高穩定 {steady:.0%}，必聽 {len(bad)} 句"
    )
    return bad


def main():
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("lesson")
    cli.add_argument("--lines")
    cli.add_argument("--list", action="store_true")
    cli.add_argument("--report", action="store_true")
    cli.add_argument("--jobs", type=int, default=1, help="有顯示卡用 1，只有 CPU 可以用 2")
    args = cli.parse_args()
    rows = script(args.lesson, args.lines)
    if args.list:
        print("\n".join(rows))
        return
    if not args.report:
        import film_voice as fv

        cc = fv.OpenCC(CONFIG["converter"])
        fv.record([(folder(args.lesson), code(t), cc.convert(t)) for t in rows], args.jobs)
    print("\n".join("必聽 " + x for x in report(args.lesson, rows)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    main()
