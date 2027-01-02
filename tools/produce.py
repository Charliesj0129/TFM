#!/usr/bin/env python3
"""把寫好的 film.yaml 檢查、選配離線旁白、建置、試上、過關卡。可同時輸出單檔。"""

import argparse
import subprocess
import sys
from pathlib import Path

from pack_film import pack
from understanding import ROOT, checked


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("lesson")
    sound = cli.add_mutually_exclusive_group()
    sound.add_argument("--voice", action="store_true", help="以本機模型補錄並聽寫")
    sound.add_argument("--silent", action="store_true", help="只建置無聲版")
    cli.add_argument("--jobs", default="1", help="同時錄幾句，見 film_voice.py")
    cli.add_argument("--fonts", action="store_true", help="從 work/fonts/ 擷取離線用字")
    cli.add_argument("--output", type=Path, help="測試通過後另存為新 HTML")
    args = cli.parse_args()
    lid = args.lesson
    if args.output and args.output.exists():
        cli.error("輸出檔已存在，請另選檔名")
    try:
        checked(lid)
    except (ValueError, FileNotFoundError) as e:
        cli.error(str(e))

    def run(*command):
        subprocess.run(command, cwd=ROOT, check=True)

    if args.voice:
        run(sys.executable, "tools/film_voice.py", lid, "--jobs", args.jobs)
    flags = [
        flag
        for flag, active in (("--fonts", args.fonts), ("--silent", args.silent))
        if active
    ]
    run(sys.executable, "tools/build.py", lid, *flags)
    run(sys.executable, "tools/goals.py", lid)
    run("node", "tools/test_page.js", lid, "shots/" + lid)
    if not args.silent:
        run(sys.executable, "tools/gates.py", lid)
    if args.output:
        target = pack(lid, args.output)
        run("node", "tools/test_pack.js", str(target.resolve()))
    print(f"接著看 shots/{lid}/，再用 tools/gates.py {lid} --sign 逐項簽核。")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        sys.exit(e.returncode)
