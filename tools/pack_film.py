#!/usr/bin/env python3
"""將已建置的理解模式課打包成單一 HTML。只讀播放器用到的檔案，不包教材或學生紀錄。"""

import argparse
import base64
import html
import json
import re
from pathlib import Path

from understanding import ID, ROOT


def b64(file):
    return base64.b64encode(file.read_bytes()).decode("ascii")


def pack(lid, destination):
    if not ID.fullmatch(lid) or not (ROOT / "lessons" / lid / "film.yaml").is_file():
        raise ValueError("請指定理解模式課程代號")
    site = ROOT / "site" / lid
    content = (site / "index.html").read_text("utf8")

    def style(match):
        css = (site / match[1]).read_text("utf8")
        css = re.sub(
            r"url\((fonts/\w+\.woff2)\)",
            lambda m: "url(data:font/woff2;base64," + b64(site / m[1]) + ")",
            css,
        )
        return "<style>\n" + css + "\n</style>"

    def inline(match):
        js = (site / match[1]).read_text("utf8")
        js = re.sub("</script", r"<\\/script", js, flags=re.I)
        return "<script>\n" + js + "\n</script>"

    script = (site / "script.js").read_text("utf8")
    data = json.loads(
        script.removeprefix("const LESSON = ").split(";\nstartLesson(")[0]
    )
    clips = {
        step["clip"]
        for ch in data["chapters"]
        for step in ch["steps"]
        if "clip" in step
    }
    if any(not re.fullmatch("[0-9a-f]{20}", c) for c in clips):
        raise ValueError("不正確的旁白代號")
    media = {c: b64(site / "voice" / (c + ".mp3")) for c in sorted(clips)}
    content = re.sub(r'<link rel="stylesheet" href="([\w.-]+\.css)">', style, content)
    content = re.sub(r'<script src="([\w.-]+\.js)"></script>', inline, content)
    licenses = [ROOT / "LICENSE", *sorted((site / "fonts").glob("*-OFL.txt"))]
    notices = "\n".join(html.escape(p.read_text("utf8")) for p in licenses)
    included = (
        '<script type="application/json" id="voiceFiles">'
        + json.dumps(media)
        + "</script>\n"
        '<pre hidden id="licenses">' + notices + "</pre>\n"
    )
    content = content.replace("</body>", included + "</body>")
    destination = Path(destination)
    if destination.suffix.lower() != ".html":
        raise ValueError("請選用 .html 副檔名")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("x", encoding="utf8") as f:
        f.write(content)
    print(
        f"單檔 {destination.name}，{len(media)} 段旁白，{destination.stat().st_size/1e6:.2f} MB"
    )
    return destination


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("lesson")
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    try:
        pack(args.lesson, args.output)
    except FileExistsError:
        cli.error("已保留原檔，請另選輸出檔名")
    except (ValueError, FileNotFoundError) as e:
        cli.error(f"請先重新建置。{e}")
