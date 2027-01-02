"""講演模式：稿子的規矩、念法、分鏡。python3 -m unittest discover -s tests -v"""

import json
import re
import runpy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import lecture
from lecture_say import load, say

LESSONS = [p.parent.name for p in sorted((ROOT / "lessons").glob("*/lesson.json"))]


class LectureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.F = {i: lecture.figures(i) for i in LESSONS}
        cls.T = {i: lecture.source(i) for i in LESSONS}

    def test_lessons_follow_the_rules(self):
        self.assertTrue(LESSONS)
        for lid in LESSONS:
            with self.subTest(lid=lid):
                self.assertEqual(lecture.check(self.T[lid], self.F[lid]), [])

    def test_rules_catch_mistakes(self):
        lid = LESSONS[0]
        for add, word in (
            ("<p>費曼說過。</p>", "人名"),
            ("<ul><li>一</li></ul>", "條列"),
            ("<p>這裡——停一下。</p>", "破折號"),
            ("<p>看{nowhere}。</p>", "不存在"),
            ("<p>@{nofig}看這裡。</p>", "分鏡"),
        ):
            with self.subTest(add=add):
                bad = lecture.check(self.T[lid] + add, self.F[lid])
                self.assertTrue(any(word in b for b in bad), bad)

    def test_numbers_agree_with_an_independent_calculation(self):
        for lid in LESSONS:
            rows = runpy.run_path(str(ROOT / "lessons" / lid / "verify.py"))["results"]()
            for name, ok in rows:
                with self.subTest(lid=lid, name=name):
                    self.assertTrue(ok)

    def test_symbols_are_read_as_words(self):
        """旁白念意思，不念字母。單獨的 n、p、m 和 A、B、C 是例外。"""
        for lid in LESSONS:
            names = load(ROOT / "lessons" / lid / "read.json")
            t = re.sub(lecture.MARK, "", self.T[lid])
            _, _, fno, eno = lecture.numbers(t)
            t = re.sub(r"\$\$.+?\$\$", "", t, flags=re.S)
            for m in sorted(set(re.findall(r"\$[^$]+\$", t))):
                with self.subTest(lid=lid, m=m):
                    heard = say(m, eno, fno, names)
                    self.assertNotRegex(heard, r"[\\{}$_^]")
                    self.assertNotRegex(heard, r"[A-Za-z] [A-Za-z]")

    def test_same_name_is_not_said_twice(self):
        names = {"symbols": {"V_G": "閘極電壓"}, "phrases": {}}
        self.assertEqual(say("閘極電壓 $V_G$ 變大。", {}, {}, names), "閘極電壓變大。")
        names["sounds"] = {"矽": "細"}
        self.assertEqual(say("矽的 $V_G$ 變大。", {}, {}, names), "細的閘極電壓變大。")
        with self.assertRaises(SystemExit):
            say("$V_X$ 變大。", {}, {}, names)

    def test_page_source_has_no_exam(self):
        """考卷、作業、課本習題只能從 work/ 接上。"""
        for lid in LESSONS:
            self.assertNotIn('class="exam"', self.T[lid])

    def test_figure_names_for_the_film(self):
        for lid in LESSONS:
            info = json.loads((ROOT / "lessons" / lid / "lesson.json").read_text("utf8"))
            self.assertTrue(info["title"])
            self.assertLessEqual(set(info.get("names", {})), set(self.F[lid]))

    def test_pace_fills_the_length_with_thinking_time(self):
        """放慢和加長停頓以後，全長要準，換氣的停頓不能跟著拉長。"""
        from lecture_film import timeline

        def film(minutes):
            beats = [{"kind": "say", "say": "一句沒有錄過的話" * 2, "gap": g} for g in (0.2, 0.6, 2.5) * 20]
            return timeline({"beats": beats, "pace": {"speed": 0.9, "minutes": minutes}}, Path("沒有這個資料夾"), True)

        d = film(6)
        self.assertAlmostEqual(d["total"], 360, delta=0.2)
        self.assertEqual({b["gap"] for b in d["beats"][::3]}, {0.2})
        self.assertGreater(d["beats"][1]["gap"], 0.6)
        with self.assertRaises(SystemExit):
            film(60)


if __name__ == "__main__":
    unittest.main()
