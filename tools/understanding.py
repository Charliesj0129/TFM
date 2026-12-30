"""理解模式共用的讀取、結構檢查與旁白索引。只解析資料，沒有執行教材裡的程式。"""

import hashlib
import json
import math
import re
from pathlib import Path
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "engine" / "understanding" / "voice.json"
CUES = ("say", "think", "derive", "insight")
ROLES = (
    "first",
    "bridge",
    "trap",
    "limit",
    "use",
    "research",
    "transfer",
    "recall",
    "teach",
)
ID = re.compile(r"[a-z0-9][a-z0-9-]*")
PLACEHOLDER = re.compile("待填|待核|TODO|〈填|請取代")


class LessonLoader(yaml.SafeLoader):
    """PyYAML 預設保留最後一個同名欄位，課稿應該指出兩份互相衝突的資料。"""

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep=deep)
        keys = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=deep)
            if key in keys:
                raise ValueError(
                    f"film.yaml 第 {key_node.start_mark.line+1} 行有重複欄位 {key}"
                )
            keys.add(key)
        return mapping


def read(lid):
    if not ID.fullmatch(lid):
        raise ValueError("課程代號只接受小寫英文、數字、連字號")
    path = ROOT / "lessons" / lid / "film.yaml"
    try:
        data = yaml.load(path.read_text("utf8"), Loader=LessonLoader)
    except yaml.YAMLError as error:
        mark = getattr(error, "problem_mark", None)
        location = f"第 {mark.line+1} 行" if mark else ""
        raise ValueError(
            f"film.yaml {location}格式有誤，請核對縮排、引號與欄位"
        ) from error
    if not isinstance(data, dict) or data.get("id") != lid:
        raise ValueError("film.yaml 的 id 和資料夾不一致")
    return data


def text(s):
    return isinstance(s, str) and bool(s.strip()) and not PLACEHOLDER.search(s)


def speech(step):
    return (
        step.get("read") or step.get("why") or next(step[k] for k in CUES if k in step)
    )


def lines(data):
    for chapter in data["chapters"]:
        yield from chapter["steps"]


def clip_id(step, profile):
    # 停留長度屬於播放器，單改停頓不用重錄。合成條件和唸法都影響檔名。
    payload = json.dumps([profile, speech(step)], ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest()[:20]


def validate(d):
    errors = []

    def need(ok, where, msg):
        if not ok:
            errors.append(f"{where}｜{msg}")
        return bool(ok)

    def fields(obj, where, keys):
        for k in keys:
            need(text(obj.get(k)), where, f"{k} 缺少內容或仍是草稿")

    def only(obj, where, allowed):
        for key in obj.keys() - set(allowed):
            need(False, where, f"未知欄位 {key}")

    only(
        d,
        "課程",
        (
            "id",
            "kind",
            "title",
            "puzzle",
            "core",
            "revision",
            "chapters",
            "boards",
            "sources",
            "terms",
            "next_day",
        ),
    )
    fields(d, "課程", ("title", "puzzle", "core", "revision"))
    need(
        d.get("kind") in ("lecture", "exercise", "paper"),
        "課程",
        "kind 要選 lecture、exercise 或 paper",
    )
    sources = d.get("sources")
    if not need(isinstance(sources, dict) and sources, "課程", "需要來源 sources"):
        sources = {}
    for key, src in sources.items():
        need(text(key), "來源", "來源名稱必須是文字")
        if need(isinstance(src, dict), key, "來源格式錯誤"):
            only(src, key, ("title", "where", "url"))
            fields(src, key, ("title", "where"))
            if "url" in src:
                try:
                    url = urlparse(str(src["url"]))
                    valid = (
                        text(src["url"])
                        and url.scheme in ("https", "http")
                        and url.hostname
                        and url.username is None
                        and not re.search(r"\s", src["url"])
                    )
                except ValueError:
                    valid = False
                need(valid, key, "來源連結無效")
    terms = d.get("terms", {})
    if not need(isinstance(terms, dict), "課程", "terms 須為符號與圖像的對照"):
        terms = {}
    for key, value in terms.items():
        need(text(key) and text(value), "符號", f"{key} 缺圖像、操作或系統意義")
    boards = d.get("boards", {})
    if not need(isinstance(boards, dict) and boards, "課程", "需要 boards 定義核心圖"):
        boards = {}
    for key, b in boards.items():
        if not need(isinstance(b, dict), key, "board 格式錯誤"):
            continue
        need(text(key), "白板", "白板名稱必須是文字")
        only(b, key, ("alt", "lines", "rows", "custom"))
        fields(b, key, ("alt",))
        need(
            sum(k in b for k in ("custom", "rows", "lines")) == 1,
            key,
            "板書擇一 custom / rows / lines",
        )
        if "rows" in b:
            rows = b["rows"]
            if need(
                isinstance(rows, list)
                and 1 <= len(rows) <= 4
                and all(isinstance(r, list) and 1 <= len(r) <= 10 for r in rows),
                key,
                "表格至多四列、十欄",
            ):
                need(
                    len({len(row) for row in rows}) == 1
                    and all(
                        text(v) or (type(v) in (float, int) and math.isfinite(v))
                        for row in rows
                        for v in row
                    ),
                    key,
                    "請核對表格欄數與內容",
                )
        elif b.get("custom") is True:
            need(
                (ROOT / "lessons" / d["id"] / "scene.js").is_file(),
                key,
                "自訂圖缺少 scene.js",
            )
        elif need(
            isinstance(b.get("lines"), list) and 1 <= len(b["lines"]) <= 4,
            key,
            "請用一到四行板書，或標 custom",
        ):
            need(all(text(s) for s in b["lines"]), key, "板書仍有空白")
    chapters = d.get("chapters")
    if not need(isinstance(chapters, list) and chapters, "課程", "缺少段落 chapters"):
        return errors

    def check_locator(src, where):
        if not text(src) or not isinstance(sources.get(src), dict):
            return
        locator = sources[src].get("where", "")
        need(
            re.search(
                r"(圖|表|頁|Fig\.?|Table|p\.)\s*[\d一二三四五六七八九十]|[0-9]+\s*頁",
                str(locator),
                re.I,
            ),
            where,
            "觀察需核對論文圖號、表號或頁碼",
        )

    ids, lenses, claims, seen, questions, tasks = set(), set(), set(), {}, set(), set()
    i = 0
    first_derive = None
    for pos, ch in enumerate(chapters):
        place = f"第 {pos+1} 段"
        if not need(isinstance(ch, dict), place, "段落格式錯誤"):
            continue
        only(ch, place, ("id", "title", "source", "claim", "steps"))
        name = ch.get("id")
        if need(text(name) and ID.fullmatch(name), place, "id 無效"):
            need(name not in ids, place, "段落 id 重複")
            ids.add(name)
        fields(ch, place, ("title",))
        src = ch.get("source")
        need(text(src) and src in sources, place, "找不到對應來源")
        if d.get("kind") == "paper":
            kind = ch.get("claim")
            if need(
                kind in ("observation", "inference", "extension"),
                place,
                "論文必須標示 claim",
            ):
                claims.add(kind)
            if kind == "observation":
                check_locator(src, place)
        steps = ch.get("steps")
        if not need(isinstance(steps, list) and steps, place, "缺 steps"):
            continue
        board = None
        rows = 0
        for num, step in enumerate(steps):
            tag = f"{place}第 {num+1} 句"
            i += 1
            if not need(isinstance(step, dict), tag, "步驟格式錯誤"):
                continue
            keys = [k for k in CUES if k in step]
            if not need(len(keys) == 1, tag, "每步擇一 say / derive / think / insight"):
                continue
            key = keys[0]
            allowed = {key, "read", "source", "board", "role", "pause", "lens"}
            if key == "think":
                allowed.update(("name", "back", "hints"))
            if key == "derive":
                allowed.update(("why", "uses"))
            only(step, tag, allowed)
            fields(step, tag, (key,))
            if "board" in step:
                board = step["board"]
                rows = 0
            if "source" in step:
                need(
                    text(step["source"]) and step["source"] in sources,
                    tag,
                    "這一步的補充來源不存在",
                )
                if d.get("kind") == "paper" and ch.get("claim") == "observation":
                    check_locator(step["source"], tag)
            if key == "derive":
                rows += 1
                need(rows <= 3, tag, "白板已滿三行，請重畫或換段")
            if num == 0 or "board" in step:
                need(
                    text(board) and board in boards, tag, "每段開頭要指向已定義的 board"
                )
            role = step.get("role")
            if role is not None and need(role in ROLES, tag, f"不認得 role {role}"):
                seen.setdefault(role, i)
                if role in ("first", "transfer", "recall", "teach"):
                    need(key == "think", tag, f"{role} 要停下來讓學生自己想")
                if role in ("recall", "teach"):
                    need(pos == len(chapters) - 1, tag, "默寫與教人要留在最後一段")
            if "lens" in step and need(text(step["lens"]), tag, "視角不可空白"):
                lenses.add(step["lens"].strip())
            if key == "think":
                fields(step, tag, ("name",))
                slot = (pos == len(chapters) - 1, str(step.get("name")))
                need(slot not in tasks, tag, "重複的停筆名稱會覆蓋作答紀錄")
                tasks.add(slot)
                hints = step.get("hints")
                need(
                    isinstance(hints, list) and hints and all(text(h) for h in hints),
                    tag,
                    "提示要能逐級給，不可空白",
                )
                back = step.get("back", name)
                need(text(back) and back in ids, tag, "重看位置必須是本段或更早段落")
                questions.add(str(step[key]).strip())
                need(
                    num < len(steps) - 1
                    and isinstance(steps[num + 1], dict)
                    and "think" not in steps[num + 1],
                    tag,
                    "停筆後要讓學生核對理由",
                )
            if key == "derive":
                first_derive = first_derive or i
                fields(step, tag, ("why",))
                uses = step.get("uses")
                if need(
                    isinstance(uses, list) and uses,
                    tag,
                    "需要 uses 指回推導中用到的符號或操作",
                ):
                    for token in uses:
                        need(
                            text(token) and token in terms,
                            tag,
                            f"{token} 未在 terms 解釋",
                        )
                    # 只核對可辨別的記號。複合量可以整個列出，例如 Δt、V_{fb}、d/dt。
                    remaining = str(step["derive"])
                    for symbol in sorted(filter(text, uses), key=len, reverse=True):
                        remaining = remaining.replace(symbol, " ")
                    for unknown in set(
                        re.findall(r"[A-Za-zΑ-ω]+|[∫√∇∂∑∏∞∥∝]", remaining)
                    ):
                        need(
                            False,
                            tag,
                            f"推導中的 {unknown} 請列入 uses 並在 terms 說明",
                        )
            if "pause" in step:
                n = step["pause"]
                need(
                    type(n) in (float, int) and 0 <= n <= 30,
                    tag,
                    "pause 以秒為單位，限 0 到 30",
                )
            if "read" in step:
                fields(step, tag, ("read",))
            spoken = speech(step)
            if text(spoken):
                need(
                    not re.search(r"[a-zA-ZΑ-ω0-9_$^=<>±·×÷∫√∇∂∑∏∞→∥≈−%²³]", spoken),
                    tag,
                    "符號、數字和外文須用 read 寫唸法",
                )
                need(
                    not re.search("顯然|易知|不難看出|讀者自證", spoken),
                    tag,
                    "補上跳過的理由",
                )
    need(len(lenses) >= 2, "課程", "同一個問題要有兩種不同視角 lens")
    for k in ROLES:
        need(k in seen, "課程", f"缺 {k}")
    need(
        first_derive and seen.get("first", i + 1) < first_derive,
        "課程",
        "先讓學生起步，再給第一行推導",
    )
    need(
        seen.get("transfer", i + 1) < seen.get("recall", -1) < seen.get("teach", -1),
        "課程",
        "先換情境，再收起白板重建，最後教給新生",
    )
    if d.get("kind") == "paper":
        need(len(claims) == 3, "課程", "讀論文要分清量到的、作者推論、教學補充")
    next_day = d.get("next_day")
    if need(isinstance(next_day, dict), "課程", "需要隔天的陌生題 next_day"):
        only(next_day, "隔天", ("prompt", "change", "start", "reason", "check"))
        fields(next_day, "隔天", ("prompt", "change", "start", "reason", "check"))
        need(
            str(next_day.get("prompt", "")).strip() not in questions,
            "隔天",
            "不能重複課中問題",
        )
    return errors


def checked(lid):
    try:
        data = read(lid)
    except (FileNotFoundError, ValueError) as error:
        raise SystemExit(f"無法讀取課稿，{error}") from error
    errors = validate(data)
    if errors:
        raise SystemExit("\n".join(errors))
    return data
