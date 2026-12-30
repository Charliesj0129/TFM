#!/usr/bin/env python3
"""開一堂理解課，匯入可選的參考材料。既有課程一律保留。"""

import argparse
from pathlib import Path

from ingest import ingest
from understanding import ID, ROOT


def create(lid, kind, files=(), pages=None):
    if not ID.fullmatch(lid):
        raise ValueError("代號限小寫英數與連字號，不能是路徑")
    if kind not in ("lecture", "exercise", "paper"):
        raise ValueError("未知教材種類")
    target = ROOT / "lessons" / lid
    if target.exists() or (ROOT / "site" / lid).exists():
        raise ValueError("代號已經使用，請選另一個或直接編輯既有的 film.yaml")
    if pages and len(files) != 1:
        raise ValueError("--pages 請搭配單一 PDF")
    for source in files:
        ingest(source, pages, parent=ROOT / "work" / lid)
    template = (ROOT / "lessons/_understanding/film.yaml").read_text("utf8")
    if kind != "paper":
        template = (
            "\n".join(
                line
                for line in template.splitlines()
                if not line.startswith("    claim:")
            )
            + "\n"
        )
    target.mkdir()
    path = target / "film.yaml"
    path.write_text(template.replace("__ID__", lid).replace("__KIND__", kind), "utf8")
    print(
        f"已建立 {path.relative_to(ROOT)}。這是待編寫的骨架，請依 docs/teaching.md 核對原稿後再製課。"
    )
    return path


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("lesson")
    cli.add_argument("files", nargs="*", type=Path)
    cli.add_argument("--kind", choices=["lecture", "exercise", "paper"], required=True)
    cli.add_argument("--pages", help="只限一份 PDF，例如 3-12")
    args = cli.parse_intermixed_args()
    try:
        create(args.lesson, args.kind, args.files, args.pages)
    except ValueError as e:
        cli.error(str(e))
