# TFM：有感課堂

把理工科的講義、習題和論文，變成一堂**聽得到、摸得到、會被點名**的課。

示範課「一個沒有零件會動的開關」教 MOS 電晶體的起始電壓，約 15 分鐘：你拉動電壓，會聽見電洞離開、一片安靜，再聽見電子出現；你用兩隻手比出強反轉；老師抽籤，抽到你就要回答。

![示範課畫面](docs/preview.png)

## 先上一堂課

下載後直接用瀏覽器打開，戴上耳機：

| 課 | 打開 | 時間 |
|---|---|---|
| 一個沒有零件會動的開關（起始電壓） | `site/mos-switch/index.html` | 約 15 分鐘 |
| 路斷了，電流卻沒斷（夾止與飽和） | `site/pinch-off/index.html` | 約 17 分鐘 |

「用說的」需要支援語音辨識的瀏覽器（例如 Chrome），語音可能會送到瀏覽器廠商的辨識服務。不用也可以上完整堂課。

## 把你的教材變成課

用 Claude Code 打開這個資料夾，附上檔案，然後說：

> 把這份講義第 12 到 30 頁做成課。我後天要考，請照老師的符號。

支援 PDF、PPTX、DOCX、Markdown 和純文字。講義、習題、論文各有不同的[轉換方式](docs/sources.md)。

## 一堂課怎麼進行

1. **謎題**：先下注，不公布答案。
2. **動手**：沒有公式，拉一拉、聽一聽。
3. **點名**：同學說錯話，你來挑錯；或直接抽到你。先想三秒才有選項。
4. **比劃**：把抽象的量變成手的位置。
5. **推導**：一行公式，一個理由。
6. **老師偷懶的地方**：近似在哪裡會失效。
7. **閉眼聽**：不看畫面，用耳朵判斷。
8. **地圖**：你在整門課的哪裡。
9. **收謎題**：回看你當初猜什麼，再換你當老師。

設計理由和研究依據在 [docs/teaching.md](docs/teaching.md) 與 [docs/senses.md](docs/senses.md)。

## 自己動手做

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

```bash
bash tools/setup_voice.sh
```

```bash
.venv/bin/python tools/check.py mos-switch
```

```bash
.venv/bin/python tools/voice.py mos-switch
```

```bash
.venv/bin/python tools/build.py mos-switch
```

`setup_voice.sh` 下載約 530 MB 的離線語音模型，另外需要 `ffmpeg`。沒有錄音時，課堂會改用裝置內建的中文語音。自動試上（`node tools/test.js mos-switch shots`）需要 Playwright。

## 目前的限制

- 目前有兩堂課，都是 MOS 元件。轉換流程還沒有用論文實際做過。
- 旁白是合成語音，中文偏中國大陸口音，個別字的讀音可能和台灣不同。
- 「換你當老師」只比對關鍵字，不會真的理解你說的話。
- 還沒有測過學習成效，也沒有請老師審過內容。
- 閉眼聽的題目需要聲音，聽障學生目前沒有替代版本。

## 授權

程式碼採 MIT。內含 [KaTeX](https://katex.org)（MIT）。旁白由 [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh)（Apache-2.0）產生。你轉換的教材仍屬於原作者。
