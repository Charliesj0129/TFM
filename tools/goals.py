#!/usr/bin/env python3
"""python3 tools/goals.py <課程>：分開報告製課檢查與隔日遷移，不把結構當成學習成效。"""

import re
import sys

from transfer import display, measure
from understanding import ROOT, checked, lines

lid = sys.argv[1]
d = ROOT / "lessons" / lid
if (d / "lesson.json").exists():
    import runpy

    import lecture

    bad = lecture.check(lecture.source(d.name), lecture.figures(d.name))
    bad += [f"數值不符：{n}" for n, ok in runpy.run_path(d / "verify.py")["results"]() if not ok]
    print("\n".join(bad) or "講演模式：寫法和數值都過。學習成效沒有真人紀錄，量不到。")
    sys.exit(bool(bad))
if (d / "film.yaml").exists():
    data = checked(lid)
    cues = list(lines(data))
    print("理解模式結構檢查通過｜", data["title"])
    print(
        "兩個視角｜", "、".join(dict.fromkeys(s["lens"] for s in cues if "lens" in s))
    )
    print("逐行理由與符號對照｜", sum("derive" in s for s in cues), "行")
    try:
        print(display(measure(ROOT / "work/reviews", lid)))
    except (OSError, ValueError) as e:
        sys.exit(f"量不到，{e}")
    sys.exit(0)
if (d / "script.js").exists():
    js = (d / "script.js").read_text("utf8")
    print(f"手繪動畫舊格式｜{lid}，無隔天題，學習成效量不到。")
    if re.search(
        r"<audio|AudioContext|speechSynthesis|new Audio",
        js + (d / "index.html").read_text("utf8"),
    ):
        sys.exit("舊動畫不應自行播放聲音")
    print("影片可否停筆、重看與重建，請跑 node tools/test_page.js", lid)
    sys.exit(0)
if not (d / "page.js").exists():
    sys.exit("找不到理解模式動畫或圖文講義。舊版 mos-switch 使用 tools/check.py。")
h = (d / "index.html").read_text("utf8")
j = (d / "page.js").read_text("utf8")
eq = re.findall(r'<div class="eq"([^>]*)>', h)
core = re.search(r'data-core="(\w+)"', h)[1]
hit = len(re.findall(f'data-from="{core}"', h))
src = [(re.search(r'data-from="(\w+)"', e) or [0, None])[1] for e in eq]
fig = re.findall(r"<figure([^>]*)>(.*?)</figure>", h, re.S)
act = [a for a, b in fig if re.search(r'id="k\d', b)]
out = [a for a in act if re.search(r'data-out="[^"]{8,}"', a)]
body = re.sub(r"<head>.*?</head>|<[^>]+>", "", h, flags=re.S)
n = len(re.findall(r"[\u4e00-\u9fff]", body))
sec = re.findall(r"<section([^>]*)>", h)
qs = len(re.findall(r"^\[\'", j[j.index("const Q=[") :], re.M))
R = [
    ("核心圖推出的結果", hit, hit >= 5),
    ("沒有標明來源的公式", src.count(None), src.count(None) == 0),
    ("互動圖有登記要淘汰的想法", f"{len(out)}/{len(act)}", len(out) == len(act)),
    ("互動圖張數", len(act), len(act) <= 4),
    ("要動筆的題數", qs, qs >= 4),
    (
        "聲音元件",
        len(re.findall("<audio|AudioContext|speechSynthesis", h + j)),
        not re.search("<audio|AudioContext|speechSynthesis", h + j),
    ),
    ("主文中文字數", n, n <= 4000),
    (
        "沒有註明頁碼的段落",
        sum("data-src" not in s for s in sec),
        all("data-src" in s for s in sec),
    ),
]
for t, v, ok in R:
    print("達標  " if ok else "未達標", t, v)
sys.exit(not all(r[2] for r in R))
