#!/usr/bin/env python3
"""由課程原稿建置 site/<課程>/。理解模式預設有完整錄音才提供開關。"""

import argparse
import html
import json
import re
import shutil
import tempfile
from pathlib import Path

from check import check
from common import ROOT, load
from understanding import ID, PROFILE, checked, clip_id, lines


def archive_unused(folder, cache, active):
    """舊的產出不隨網頁散布。優先回存快取，同名時保留兩份。"""
    previous = None
    for old in folder.glob("*.mp3"):
        if old.name in active or not re.fullmatch(r"[a-f0-9]{20}\.mp3", old.name):
            continue
        cache.mkdir(parents=True, exist_ok=True)
        target = cache / old.name
        if target.exists():
            if previous is None:
                previous = Path(tempfile.mkdtemp(prefix="previous-", dir=cache))
            target = previous / old.name
        shutil.move(old, target)


def build_film(lid, *, fonts=False, silent=False):
    data = checked(lid)
    src = ROOT / "lessons" / lid
    out = ROOT / "site" / lid
    engine = ROOT / "engine/understanding"
    out.mkdir(parents=True, exist_ok=True)
    if fonts:
        from lesson_fonts import prepare

        prepare(out / "fonts", src)
    for directory in (ROOT / "engine/film", engine):
        for asset in directory.iterdir():
            if asset.suffix in (".css", ".js"):
                shutil.copy2(asset, out / asset.name)
    scene = src / "scene.js"
    if scene.is_file():
        shutil.copy2(scene, out / scene.name)
    else:
        (out / "scene.js").write_text("// 本課只用內建板書。\n", "utf8")
    template = (engine / "index.html").read_text("utf8")
    page = template.replace("__TITLE__", html.escape(data["title"])).replace(
        "__ABOUT__", html.escape(data["puzzle"])
    )
    (out / "index.html").write_text(page, "utf8")
    profile = json.loads(PROFILE.read_text("utf8"))
    clips = [(step, clip_id(step, profile) + ".mp3") for step in lines(data)]
    cache = ROOT / "work/voice" / lid
    media = out / "voice"
    wanted = {name for _, name in clips}
    missing = {
        name
        for name in wanted
        if not any(
            (f / name).is_file() and (f / name).stat().st_size > 0
            for f in (cache, media)
        )
    }
    data["recorded"] = not missing and not silent
    archive_unused(media, cache, wanted if data["recorded"] else set())
    if data["recorded"]:
        media.mkdir(exist_ok=True)
        for step, name in clips:
            if (cache / name).is_file() and (cache / name).stat().st_size:
                shutil.copy2(cache / name, media / name)
            step["clip"] = Path(name).stem
    script = (
        "const LESSON = "
        + json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)
        + ";\nstartLesson(LESSON);\n"
    )
    (out / "script.js").write_text(script, "utf8")
    if not all((out / "fonts" / f).is_file() for f in ("hand.woff2", "round.woff2")):
        css = (engine / "lesson.css").read_text("utf8")
        (out / "lesson.css").write_text(
            "\n".join(s for s in css.splitlines() if not s.startswith("@font-face"))
            + "\n",
            "utf8",
        )
    state = (
        "旁白可選，預設無聲"
        if data["recorded"]
        else ("無聲版" if silent else f"無聲版，缺 {len(missing)} 段錄音")
    )
    print(f"完成 site/{lid}/，{len(clips)} 句。{state}。")


def build_page(src, out):
    """原有講義與手繪課程維持各自的入口。"""
    shutil.copytree(src, out, dirs_exist_ok=True)
    kind = "film" if (src / "script.js").is_file() else "page"
    for asset in (ROOT / "engine" / kind).iterdir():
        shutil.copy2(asset, out)
    if kind == "page":
        shutil.copytree(ROOT / "engine/katex", out / "katex", dirs_exist_ok=True)


def build_legacy(lid, src, out, draft):
    """只供最早的 lesson.yaml 課程。"""
    data, items = load(lid)
    errors, _, _ = check(data)
    if errors and not draft:
        raise SystemExit("結構檢查沒過，先跑 tools/check.py。要看草稿請加 --draft")
    shutil.copytree(
        ROOT / "engine",
        out,
        dirs_exist_ok=True,
        ignore=shutil.ignore_patterns("page", "film", "understanding"),
    )
    (out / "audio").mkdir(exist_ok=True)
    have = {f.stem for f in (src / "audio").glob("*.mp3")}
    want = {item["a"] for item in items}
    for f in (out / "audio").glob("*.mp3"):
        if f.stem not in want:
            f.unlink()
    for a in want & have:
        shutil.copy2(src / "audio" / (a + ".mp3"), out / "audio")

    def clean(obj):
        if isinstance(obj, dict):
            return {
                k: clean(v)
                for k, v in obj.items()
                if k != "_voice" and not (k == "a" and v not in have)
            }
        return [clean(x) for x in obj] if isinstance(obj, list) else obj

    (out / "lesson.js").write_text(
        "const LESSON=" + json.dumps(clean(data), ensure_ascii=False, indent=1) + ";\n",
        "utf8",
    )
    shutil.copy2(src / "scene.js", out)
    page = out / "index.html"
    page.write_text(
        page.read_text("utf8")
        .replace("__TITLE__", html.escape(data["title"]))
        .replace("__ABOUT__", html.escape(data["about"])),
        "utf8",
    )
    print(
        f"有 {len(want-have)} 句沒有錄音，會改用裝置語音" if want - have else "旁白齊全"
    )


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("lesson")
    cli.add_argument("--draft", action="store_true", help="僅供舊版 lesson.yaml")
    cli.add_argument("--silent", action="store_true", help="理解模式只產生無聲版")
    cli.add_argument("--fonts", action="store_true", help="重建理解模式離線字型")
    args = cli.parse_args()
    lid = args.lesson
    src = ROOT / "lessons" / lid
    out = ROOT / "site" / lid
    if not ID.fullmatch(lid) or not src.is_dir():
        cli.error("請指定 lessons/ 裡已有的課程代號")
    if (src / "film.yaml").is_file():
        build_film(lid, fonts=args.fonts, silent=args.silent)
        return
    if args.silent or args.fonts:
        cli.error("只有 film.yaml 的課程能指定 --silent 或 --fonts")
    if (src / "lesson.json").is_file():
        import lecture

        lecture.page(lid, None, out / "index.html")
    elif (src / "index.html").is_file():
        build_page(src, out)
    elif (src / "lesson.yaml").is_file():
        build_legacy(lid, src, out, args.draft)
    else:
        cli.error("找不到課程原稿")
    print(f"完成 site/{lid}/")


if __name__ == "__main__":
    main()
