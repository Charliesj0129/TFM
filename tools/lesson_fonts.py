#!/usr/bin/env python3
"""從兩套 OFL 字型擷取新課用到的字。原字型與授權放在 work/fonts/。"""

from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "work/fonts"
ENGINE = ROOT / "engine/understanding"


def prepare(destination, lesson):
    if any(
        not (SOURCE / f).is_file()
        for f in (
            "Iansui-Regular.ttf",
            "ChironGoRoundTC.ttf",
            "iansui-OFL.txt",
            "chiron-OFL.txt",
        )
    ):
        raise SystemExit("缺少字型或授權，請先跑 bash tools/setup_fonts.sh")
    inputs = [
        ROOT / "engine/film/film.js",
        *ENGINE.glob("*.js"),
        ENGINE / "index.html",
        *lesson.glob("*.js"),
        lesson / "film.yaml",
    ]
    letters = "".join(p.read_text("utf8") for p in inputs)
    letters += "".join(chr(i) for i in range(32, 127)) + "−×÷℃°｜…？「」！（）。，"
    destination.mkdir(parents=True, exist_ok=True)
    for family, filename, license_name in [
        ("hand", "Iansui-Regular.ttf", "iansui-OFL.txt"),
        ("round", "ChironGoRoundTC.ttf", "chiron-OFL.txt"),
    ]:
        font = TTFont(SOURCE / filename, recalcTimestamp=False)
        selector = subset.Subsetter()
        selector.populate(text=letters)
        selector.subset(font)
        if "fvar" in font:
            instantiateVariableFont(font, {"wght": 800}, inplace=True)
        font.flavor = "woff2"
        font.save(destination / (family + ".woff2"))
        notice = (SOURCE / license_name).read_text("utf8")
        (destination / license_name).write_text(
            "\n".join(line.rstrip() for line in notice.splitlines()) + "\n", "utf8"
        )
