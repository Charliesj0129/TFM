"""把稿子的一句話（含 $數學$、{代號}）變成聽得懂的中文。

畫面與讀音分開寫，規矩在 docs/voice.md。符號念它的意思，不照字母念，對照表在 lessons/<代號>/read.json：
symbols 是單一符號的名字，phrases 是整條數學的念法，lines 是整句改寫（左邊是自動念法），
sounds 把模型念不準的字換成同音字，字幕不受影響。
念不出來的記號直接報錯，不會偷偷跳過。"""

import json
import re

DG = "零一二三四五六七八九"
UNIT = (("mV/dec", "毫伏，每十倍"), ("mV", "毫伏"), ("eV", "電子伏特"), ("nm", "奈米"), ("μm", "微米"))
TERM = {
    "n⁺-p-n⁺": "n p n", "n⁺-n-n⁺": "n n n", "n⁺": "重摻雜 n 型區", "SiO₂": "二氧化矽", "HfO₂": "二氧化鉿",
    "C-V": "電容電壓", "I-V": "電流電壓", "pn": "p n ", "npn": "n p n ", "MOS(p)": "p 型 MOS", "MOS(n)": "n 型 MOS",
    "roll-off": "roll off", "Debye": "德拜", "Poisson": "帕松", "FinFET": "Fin FET",
}
OPS = (
    (r"\approx", "約等於"), (r"\gg", "遠大於"), (r"\ll", "遠小於"), (r"\le", "不超過"), ("&lt;", "小於"), ("&gt;", "大於"),
    ("<", "小於"), (">", "大於"), ("=", "等於"), ("+", "加"), ("/", "除以"), (r"\times", "乘以"),
)
SYMBOL = re.compile(r"(\\mathcal ?E|\\[a-zA-Z]+|[A-Za-z])(_\{[^}]*\}|_\w|')?")


def num(s):
    """整數與小數 → 中文數字"""
    if "." in s:
        a, b = s.split(".")
        return num(a) + "點" + "".join(DG[int(c)] for c in b)
    if int(s) < 10:
        return DG[int(s)]
    if int(s) >= 1000:
        return "".join(DG[int(c)] for c in s)
    out, gap = "", False
    for i, c in enumerate(s):
        p = len(s) - 1 - i
        if c != "0":
            out += ("零" if gap else "") + ("" if c == "1" and p == 1 and i == 0 else DG[int(c)]) + ["", "十", "百"][p]
            gap = False
        else:
            gap = bool(out)
    return out


def tex(s, names):
    """$…$ 裡面 → 中文"""
    s = s.strip()
    if s in names["phrases"]:
        return names["phrases"][s]
    o = re.sub(r"(?<![\d.])2\|", "兩倍的|", s).replace("|", "")
    for a, b in OPS:
        o = o.replace(a, b)
    o = re.sub(r"(^|於)\s*-", r"\1負", o).replace("-", "減")

    def name(m):
        key = m[0].replace(r"\mathcal E", r"\mathcal E").strip()
        if key in names["symbols"] and names["symbols"][key]:
            return names["symbols"][key]
        raise SystemExit(f"不知道 {key} 怎麼念（在 ${s}$ 裡），請補進 read.json")

    o = re.sub(r"\\Delta ?" + SYMBOL.pattern, lambda m: SYMBOL.sub(name, m[0][6:].strip()) + "的變化", o)
    return SYMBOL.sub(name, o)


def say(x, eno, fno, names):
    """整句的念法"""
    def ref(m):
        return f"第{num(str(eno[m[1]]))}式" if m[1] in eno else f"第{num(str(fno[m[1]]))}張圖"

    x = re.sub(r"\$(.+?)\$", lambda m: "\x02" + tex(m[1], names) + "\x03", x)
    x = re.sub(r"\{(\w+)\}", ref, x)
    x = re.sub(r"<[^>]+>", "", x).replace("&lt;", "小於").replace("&gt;", "大於")
    for a in sorted(TERM, key=len, reverse=True):
        x = re.sub(r"(?<![A-Za-z])" + re.escape(a) + r"(?![A-Za-z])", TERM[a], x)
    # 名字後面緊接著同一個名字的符號，只念一次
    for n in sorted({v for v in names["symbols"].values() if len(v) > 1}, key=len, reverse=True):
        x = re.sub(f"{re.escape(n)}[的，]?\\s*\x02{re.escape(n)}(?=\x03|的變化)", n, x)
    x = x.replace("\x02", "").replace("\x03", "")
    for a, b in UNIT:
        x = re.sub(r"(?<=\d) ?" + re.escape(a), b, x)
        x = x.replace(a, b)
    x = re.sub(r"(\d{4})(?= ?年| ?第)", lambda m: "".join(DG[int(c)] for c in m[1]), x)
    x = re.sub(r"(\d+)-(\d+)", r"\1 之 \2", x)
    x = re.sub(r"\d+(?:\.\d+)?", lambda m: num(m[0]), x)
    x = x.replace("(a)", "小題 A").replace("(b)", "小題 B").replace(" - ", "對").replace("-", "")
    x = re.sub(r"[「」]", "", x)
    x = re.sub(r"[：（）　]", "，", x)
    # 中文之間不留空白
    x = re.sub(r"(?<=[\u4e00-\u9fff，。？！；、]) +(?=[\u4e00-\u9fff，。？！；、])", "", re.sub(r"\s+", " ", x))
    x = re.sub(r" ?([，。？！；、]) ?", r"\1", x)
    x = re.sub("，+", "，", x)
    x = re.sub("，([。？！；、])", r"\1", x).strip(" ，")
    if x in names.get("lines", {}):
        names.setdefault("hit", set()).add(x)
        x = names["lines"][x]
    for a, b in names.get("sounds", {}).items():
        x = x.replace(a, b)
    return x


def load(path):
    return {"symbols": {}, "phrases": {}, "lines": {}, "sounds": {}, **json.loads(path.read_text("utf8"))}
