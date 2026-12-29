# TFM：有洞見的理工課

把講義、習題和論文，變成一頁講得透的互動講義。

每一頁只有一個核心論點，由一張圖推出整章的公式。互動只在能淘汰一個錯誤想法時才出現。沒有旁白、音效或分數。

## 怎麼用

用 Claude Code 打開這個資料夾，附上檔案，然後說：

> 把這份講義第 76 到 99 頁做成課。我後天要考，請照老師的符號。

## 怎麼決定做什麼

- [PRINCIPLES.md](PRINCIPLES.md)：衝突時選哪邊
- [GOALS.md](GOALS.md)：怎麼知道有變好
- [docs/research](docs/research)：做過的判斷和證據

這個流程取自 [elemental-agent-skills](https://github.com/frankchu91/elemental-agent-skills) 的三個 skill。

## 建置

```bash
python3 tools/build.py pinch-off
```

```bash
python3 tools/goals.py pinch-off
```

```bash
node tools/test_page.js pinch-off
```

## 限制

- 還沒有測過學習成效，也沒有請老師審過內容。
- `mos-switch` 是舊格式，等待重寫。

## 授權

程式碼採 MIT。內含 [KaTeX](https://katex.org)（MIT）。你轉換的教材仍屬於原作者。
