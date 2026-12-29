# 有洞見的理工課

把理工科教材轉成一頁有核心論點的互動講義。做新課時用 `make-lesson` skill。

- 對使用者用繁體中文（台灣用語）。
- 取捨前先讀 `docs/design-principles.md`；宣稱「變好了」前先跑 `docs/project-goals.md` 的量法；想加新東西，先在 `docs/research/` 寫下可以被推翻的主張和門檻。
- 改完依序跑 `tools/build.py`、`tools/goals.py`、`tools/test_page.js`，再親眼看截圖。
- 不加旁白、音效、可聽化、抽籤、分數。理由見 `docs/research/2026-12-29-interaction-audit.md`。
- `site/` 是產生的，改 `lessons/` 或 `engine/`。
- 不要把使用者的講義、考卷或 `work/` 放進 git。
- `lessons/mos-switch` 是舊格式（有聲音），等待重寫，不要當範本。`tools/voice.py`、`check.py`、`test.js` 只給它用。
