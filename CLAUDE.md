# 有感課堂

把理工科教材轉成有聲音、會動手、會被點名的互動課堂。做新課時用 `make-lesson` skill。

- 對使用者用繁體中文（台灣用語）。
- 改完課堂依序跑：`tools/check.py`、`tools/voice.py`、`tools/build.py`、`tools/test.js`，再看截圖。
- `site/` 是產生的，改 `lessons/` 或 `engine/`，不要直接改 `site/`。
- 不加背景音樂、分數、連勝天數。理由見 `docs/senses.md` 與 `docs/teaching.md`。
- 要上傳到檔案數有限的地方時，用 `tools/pack.py` 併檔。
- 不要把使用者的講義、考卷或 `work/` 放進 git。
