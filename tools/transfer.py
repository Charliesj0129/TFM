#!/usr/bin/env python3
"""統計匿名的隔天首次推導。教師看紙本後，以三項布林值覆核，絕不自動用關鍵字判分。"""

import argparse
import json
import re
from pathlib import Path

from understanding import ID, ROOT, read


def summarize(records):
    seen = {}
    for data in records:
        required = {
            "schema",
            "attempt",
            "lesson",
            "revision",
            "learned",
            "tested",
            "familiar",
            "assisted",
            "review",
        }
        if not isinstance(data, dict) or set(data) != required or data["schema"] != 1:
            raise ValueError("紀錄格式不是已提交的第 1 版")
        if not isinstance(data["lesson"], str) or not ID.fullmatch(data["lesson"]):
            raise ValueError("課程代號錯誤")
        if not isinstance(data["attempt"], str) or not re.fullmatch(
            "[a-f0-9]{20}", data["attempt"]
        ):
            raise ValueError("缺少匿名試次")
        if not isinstance(data["revision"], str) or not data["revision"]:
            raise ValueError("缺少題目版本")
        if not all(
            isinstance(data[k], int) and not isinstance(data[k], bool) and data[k] > 0
            for k in ("learned", "tested")
        ):
            raise ValueError("日期不完整")
        if not all(isinstance(data[k], bool) for k in ("familiar", "assisted")):
            raise ValueError("缺見題或提示紀錄")
        review = data["review"]
        if review is not None and not (
            isinstance(review, dict)
            and set(review) == {"start", "reason", "check"}
            and all(isinstance(v, bool) for v in review.values())
        ):
            raise ValueError("人工複核必須有 start、reason、check 三個布林值")
        key = data["attempt"]
        if key in seen and seen[key] != data:
            raise ValueError("同一試次內容不一致，請保留複核完成的那一份")
        seen[key] = data
    valid = [
        r
        for r in seen.values()
        if r["tested"] - r["learned"] == 1 and not r["familiar"]
    ]
    pending = sum(not r["assisted"] and r["review"] is None for r in valid)
    passed = sum(
        1
        for r in valid
        if not r["assisted"] and r["review"] and all(r["review"].values())
    )
    return {
        "passed": passed,
        "total": len(valid),
        "pending": pending,
        "excluded": len(seen) - len(valid),
        "rate": passed / len(valid) if valid and not pending else None,
    }


def measure(directory, lesson=None):
    records = []
    for file in sorted(directory.glob("*.json")):
        data = json.loads(file.read_text("utf8"))
        if not isinstance(data, dict):
            raise ValueError("每檔只收一份匿名紀錄")
        if lesson and data.get("lesson") != lesson:
            continue
        lid = data.get("lesson")
        if (
            not isinstance(lid, str)
            or not ID.fullmatch(lid)
            or not (ROOT / "lessons" / lid / "film.yaml").exists()
        ):
            raise ValueError("找不到紀錄對應的課程")
        if read(lid)["revision"] != data.get("revision"):
            raise ValueError("題目版本不同，請分開彙整")
        records.append(data)
    return summarize(records)


def display(r):
    rate = "量不到" if r["rate"] is None else f"{r['rate']:.1%}"
    return (
        f"隔天無提示推導陌生題｜{rate}　已確認通過 {r['passed']}，"
        f"合格首次紀錄 {r['total']}，待複核 {r['pending']}，排除 {r['excluded']}"
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--dir", type=Path, default=ROOT / "work/reviews")
    cli.add_argument("--lesson")
    args = cli.parse_args()
    try:
        print(display(measure(args.dir, args.lesson)))
    except (ValueError, OSError) as e:
        cli.error(f"量不到，{e}")
