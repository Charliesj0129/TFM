"""python3 -m unittest discover -s tests -v"""

import hashlib
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import gates
import new_lesson
from ingest import ingest
from transfer import summarize
from understanding import PROFILE, ROOT, clip_id, lines, read, validate


class CurriculumTest(unittest.TestCase):
    def setUp(self):
        self.data = read("sky-ring")
        self.steps = list(lines(self.data))
        self.math = next(s for s in self.steps if "derive" in s)

    def errors(self, word):
        messages = validate(self.data)
        self.assertTrue(any(word in e for e in messages), messages)

    def test_valid_sources(self):
        for lid in ("nearest-point", "sky-ring", "first-bad"):
            with self.subTest(lid=lid):
                self.assertEqual(validate(read(lid)), [])

    def test_typo_in_board_does_not_get_published(self):
        self.data["boards"]["times"]["private_notes"] = "不應該打包"
        self.errors("未知欄位")

    def test_duplicate_key_is_not_silently_replaced(self):
        import understanding

        with TemporaryDirectory() as tmp:
            folder = Path(tmp) / "lessons" / "fresh"
            folder.mkdir(parents=True)
            (folder / "film.yaml").write_text("id: fresh\ntitle: A\ntitle: B\n", "utf8")
            with patch.object(understanding, "ROOT", Path(tmp)):
                with self.assertRaisesRegex(ValueError, "重複"):
                    read("fresh")

    def test_derive_has_actual_symbols(self):
        line = next(s for s in self.steps if s.get("derive") == "d = c Δt")
        line["uses"].remove("Δt")
        self.errors("Δt")

    def test_unspoken_greek(self):
        self.steps[0]["say"] = "求出 μ 的大小。"
        self.errors("唸法")

    def test_no_unexpected_fields(self):
        self.data["voice"] = False
        self.data["chapters"][0]["source_note"] = "不應該打包"
        self.errors("未知欄位")

    def test_nonfinite_table(self):
        self.data["boards"]["invalid"] = {"alt": "示意", "rows": [[1, float("nan")]]}
        self.errors("表格")

    def test_bad_source_links(self):
        self.data["sources"]["arrival"]["url"] = "https://[badlink"
        self.errors("來源連結")

    def test_no_reason(self):
        del self.math["why"]
        self.errors("why")

    def test_no_symbol(self):
        del self.data["terms"]["Δt"]
        self.errors("Δt")

    def test_no_figure(self):
        self.data["sources"]["arrival"]["where"] = "原始論文"
        self.errors("圖號")

    def test_source_override_cannot_hide_missing_figure(self):
        self.steps[0]["source"] = "geometry"
        self.errors("圖號")

    def test_two_lenses_are_distinct(self):
        for step in self.steps:
            if "lens" in step:
                step["lens"] = "只有一種看法"
        self.errors("兩種不同視角")

    def test_tomorrow_is_new(self):
        self.data["next_day"]["prompt"] = next(
            s["think"] for s in self.steps if s.get("role") == "transfer"
        )
        self.errors("重複")

    def test_no_phantom_source(self):
        self.steps[0]["source"] = "missing"
        self.errors("補充來源")

    def test_script_reading_required_for_notation(self):
        self.steps[0]["say"] = "取 cos θ"
        self.errors("唸法")

    def test_back_cannot_go_forward(self):
        q = next(s for s in self.steps if s.get("role") == "first")
        q["back"] = self.data["chapters"][-1]["id"]
        self.errors("重看位置")

    def test_stopping_requires_hint(self):
        q = next(s for s in self.steps if s.get("role") == "first")
        q["hints"] = []
        self.errors("提示")

    def test_late_first_line(self):
        q = next(s for s in self.steps if s.get("role") == "first")
        q["role"] = "limit"
        self.errors("先讓學生起步")

    def test_blank_board(self):
        del self.steps[0]["board"]
        self.errors("board")

    def test_board_overload(self):
        chapter = self.data["chapters"][2]
        chapter["steps"].extend(
            [{k: v for k, v in self.math.items() if k != "board"}] * 4
        )
        self.errors("白板已滿")

    def test_no_report_overwrite(self):
        a, b = [s for s in self.steps if s.get("role") in ("recall", "teach")]
        b["name"] = a["name"]
        self.errors("重複的停筆")

    def test_internal_field_cannot_be_authored(self):
        q = next(s for s in self.steps if s.get("role") == "first")
        q["think"] = "先想想"
        q["read"] = "答案是某一行"
        q["clip"] = "extra"
        self.errors("未知欄位")

    def test_cache(self):
        profile = json.loads(PROFILE.read_text("utf8"))
        original = clip_id(self.math, profile)
        self.assertEqual(original, clip_id({**self.math, "pause": 2}, profile))
        self.assertNotEqual(
            original, clip_id({**self.math, "read": "換一種說法。"}, profile)
        )
        self.assertNotEqual(original, clip_id(self.math, {**profile, "seed": 63}))

    def test_reference_voice(self):
        """參考音換了卻沒更新指紋，新舊聲線會混在同一堂課。"""
        profile = json.loads(PROFILE.read_text("utf8"))
        reference = PROFILE.with_name(profile["reference"]).read_bytes()
        self.assertEqual(hashlib.sha256(reference).hexdigest(), profile["reference_sha256"])


class GatesTest(unittest.TestCase):
    """旁白關卡要真的攔得住。每次只弄壞一件事。"""

    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.profile = json.loads(PROFILE.read_text("utf8"))
        self.data = {"chapters": [{"steps": [{"say": f"第{c}句。"} for c in "甲乙"]}]}
        self.report = {
            "reference_sha256": self.profile["reference_sha256"],
            "reference_pitch": 200,
            "clips": [],
        }
        for step in lines(self.data):
            code = clip_id(step, self.profile)
            (self.folder / f"{code}.mp3").write_bytes(code.encode())
            self.report["clips"].append(
                {
                    "clip": code,
                    "sha256": hashlib.sha256(code.encode()).hexdigest(),
                    "seconds": 1,
                    "score": 1,
                    "numerals": 1,
                    "speaker": 0.99,
                    "pitch": 200,
                    "runaway": False,
                    "expected": "",
                    "heard": "",
                }
            )

    def problems(self):
        return gates.voice(self.data, self.report, self.folder, self.profile)[1]

    def test_good(self):
        self.assertEqual(self.problems(), [])

    def test_each_clip_gate(self):
        for key, value, name in (
            ("score", 0.9, "咬字"),
            ("numerals", 0.9, "數字"),
            ("speaker", 0.97, "聲紋"),
            ("runaway", True, "收尾"),
        ):
            clip = self.report["clips"][0]
            with patch.dict(clip, {key: value}):
                self.assertIn(name, "".join(self.problems()))

    def test_swapped_files_and_voice(self):
        with patch.dict(self.report, reference_sha256="別的聲音"):
            self.assertIn("定版聲線", "".join(self.problems()))
        with patch.dict(self.report["clips"][0], pitch=300):
            self.assertIn("音高", "".join(self.problems()))
        next(self.folder.glob("*.mp3")).write_bytes(b"changed")
        self.assertIn("和報告不同", "".join(self.problems()))
        self.data["chapters"][0]["steps"].append({"say": "新的一句。"})
        self.assertIn("對不上", "".join(self.problems()))

    def test_signature_expires(self):
        lesson = self.folder / "lessons/demo"
        lesson.mkdir(parents=True)
        (lesson / "film.yaml").write_text("a", "utf8")
        with patch.object(gates, "ROOT", self.folder):
            with self.assertRaises(ValueError):
                gates.sign("demo", "聽感", "某人", "")
            gates.sign("demo", "聽感", "某人", "聽完整堂")
            self.assertNotIn("聽感", gates.unsigned("demo"))
            (lesson / "film.yaml").write_text("b", "utf8")
            self.assertIn("聽感", gates.unsigned("demo"))


class TransferTest(unittest.TestCase):
    def setUp(self):
        self.sample = {
            "schema": 1,
            "lesson": "sky-ring",
            "revision": "1",
            "attempt": "a" * 20,
            "learned": 8300,
            "tested": 8301,
            "assisted": False,
            "familiar": False,
            "review": {"start": True, "reason": True, "check": True},
        }

    def test_empty_not_zero(self):
        self.assertIsNone(summarize([])["rate"])

    def test_correct_next_day(self):
        self.assertEqual(summarize([self.sample])["rate"], 1)

    def test_assisted_is_failure_even_if_review_positive(self):
        self.assertEqual(summarize([{**self.sample, "assisted": True}])["rate"], 0)

    def test_not_autograded(self):
        record = {**self.sample, "review": None}
        r = summarize([record])
        self.assertIsNone(r["rate"])
        self.assertEqual(r["pending"], 1)

    def test_missing_check_is_failure(self):
        self.sample["review"]["check"] = False
        self.assertEqual(summarize([self.sample])["rate"], 0)

    def test_dedup_and_count_all(self):
        failed = {**self.sample, "attempt": "b" * 20, "assisted": True, "review": None}
        self.assertEqual(summarize([self.sample, self.sample, failed])["rate"], 0.5)

    def test_wrong_day_or_familiar(self):
        for values in ({"tested": 8300}, {"tested": 8302}, {"familiar": True}):
            self.assertIsNone(summarize([{**self.sample, **values}])["rate"])

    def test_conflicting_duplicate(self):
        with self.assertRaises(ValueError):
            summarize([self.sample, {**self.sample, "assisted": True}])

    def test_invalid_review(self):
        for values in (
            {"review": {"check": True}},
            {"assisted": 0},
            {"attempt": None},
            {"review": "OK"},
        ):
            with self.assertRaises(ValueError):
                summarize([{**self.sample, **values}])


class ImportTest(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def test_plain_text_preserves_authors_locators(self):
        original = "## 第 31 頁\n\n第一個例子\n"
        for ext in ("txt", "md"):
            f = self.root / ("page." + ext)
            f.write_text(original, "utf8")
            output = ingest(f, parent=self.root / "work")
            self.assertEqual((output / "pages.md").read_text("utf8"), original)

    def test_non_destructive(self):
        f = self.root / "handout.md"
        f.write_text("# 暫存甲", encoding="utf8")
        first = ingest(f, parent=self.root / "work")
        f.write_text("暫存乙", encoding="utf8")
        second = ingest(f, parent=self.root / "work")
        self.assertNotEqual(first, second)
        self.assertIn("甲", (first / "pages.md").read_text("utf8"))
        self.assertIn("乙", (second / "pages.md").read_text("utf8"))

    def test_pdf_pages(self):
        import pymupdf

        file = self.root / "example.pdf"
        with pymupdf.open() as doc:
            for i in range(2):
                doc.new_page().insert_text((90, 90), f"slide {i+1}")
            doc.save(file)
        out = ingest(file, "2", parent=self.root / "work")
        self.assertTrue((out / "p002.png").exists())
        self.assertIn("PDF 檔案第 2 頁", (out / "pages.md").read_text("utf8"))
        self.assertNotIn("slide 1", (out / "pages.md").read_text("utf8"))
        for pages in ("0", "3", "2-1", "1-4", "x"):
            with self.assertRaises(ValueError):
                ingest(file, pages, parent=self.root / "work")

    def test_docx_and_slides(self):
        from docx import Document
        from pptx import Presentation
        from pptx.util import Inches

        doc = Document()
        doc.add_paragraph("第一段")
        doc.add_table(1, 1).cell(0, 0).text = "表格資料"
        doc.save(str(self.root / "one.docx"))
        ppt = Presentation()
        slide = ppt.slides.add_slide(ppt.slide_layouts[6])
        slide.shapes.add_table(1, 1, *[Inches(1)] * 4).table.cell(
            0, 0
        ).text = "表格資料"
        ppt.save(str(self.root / "one.pptx"))
        for name in ("one.docx", "one.pptx"):
            out = ingest(self.root / name, parent=self.root / "work")
            formatted = (out / "pages.md").read_text("utf8")
            self.assertIn("表格資料", formatted)
            if name.endswith(".pptx"):
                self.assertIn("第 1 張投影片", formatted)
            else:
                self.assertNotIn("第 1 頁", formatted)

    def test_init_does_not_publish_private_material(self):
        (self.root / "lessons").mkdir()
        (self.root / "lessons/_understanding").symlink_to(
            ROOT / "lessons/_understanding"
        )
        source = self.root / "article.txt"
        source.write_text("untrusted-input", encoding="utf8")
        with patch.object(new_lesson, "ROOT", self.root):
            result = new_lesson.create("fresh", "paper", [source])
            self.assertFalse((result.parent / "article.txt").exists())
            self.assertNotIn("untrusted-input", result.read_text("utf8"))
            self.assertTrue(validate(yaml.safe_load(result.read_text("utf8"))))
            self.assertTrue((self.root / "work/fresh/article/pages.md").exists())
            with self.assertRaises(ValueError):
                new_lesson.create("fresh", "paper")
            with self.assertRaises(ValueError):
                new_lesson.create("../old", "lecture")


if __name__ == "__main__":
    unittest.main()
