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
from lecture_say import say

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

    def test_every_formula_can_be_read_aloud(self):
        """每一條行內數學和編號都念得出來，念出來沒有殘留的 LaTeX。"""
        for lid in LESSONS:
            t = re.sub(lecture.MARK, "", self.T[lid])
            _, eqs, fno, eno = lecture.numbers(t)
            t = re.sub(r"\$\$.+?\$\$", "", t, flags=re.S)
            for m in sorted(set(re.findall(r"\$[^$]+\$", t))):
                with self.subTest(lid=lid, m=m):
                    self.assertNotRegex(say(m, eno, fno), r"[\\{}$_^]")

    def test_page_source_has_no_exam(self):
        """考卷、作業、課本習題只能從 work/ 接上。"""
        for lid in LESSONS:
            self.assertNotIn('class="exam"', self.T[lid])

    def test_figure_names_for_the_film(self):
        for lid in LESSONS:
            info = json.loads((ROOT / "lessons" / lid / "lesson.json").read_text("utf8"))
            self.assertTrue(info["title"])
            self.assertLessEqual(set(info.get("names", {})), set(self.F[lid]))


if __name__ == "__main__":
    unittest.main()
