# TFM 有洞見的理工課

把理工教材做成一堂手繪課。學生先碰到一個矛盾，試寫第一步，再從兩個角度看懂同一件事。最後收起白板，自己重建，講給新生聽。隔天回來的題目會換一個條件。

## 直接試上

下載或開啟這份專案後，用瀏覽器打開下方的 `index.html`，保留旁邊的資料夾。三堂課都能離線使用。預設無聲，勾選「開啟旁白一起想」才有旁白。[先聽 14 秒](docs/voice-sample.mp3)。

| 教材 | 先問學生 | 兩條路 |
|---|---|---|
| [理工講義 · 不可能調準的旋鈕](site/nearest-point/index.html) | 兩筆讀數需要不同的倍率，只有一顆旋鈕，停哪裡才公平？ | 幾何投影與配平方 |
| [研究論文 · 早到的那一瞬間](site/sky-ring/index.html) | 重力波的兩條曲線幾乎重疊，能認定兩站同時收到嗎？ | 讀圖、波前的路程與旋轉後不變的投影 |
| [習題 · 第一次出錯在哪裡](site/first-bad/index.html) | 第零版正常，第八版出錯。只准測三次，夠嗎？ | 保住端點的證據與能分辨的結局數 |

按「看依據」查這一步的原文位置和已出現的符號。提問時拿紙試，不限時。可以逐級看提示，或只重看一段。若要做隔天題，第一次請從開頭上完，隔天在同一裝置、同一瀏覽器開啟同一檔案。首次作答方式只留在本機，自願下載才有複核檔案。瀏覽器限制本機儲存時不保證能保留進度。

## 要把整個範圍講完時

講演模式從一個起點一路推到底，同一份稿子出講義，也出會跟著旁白畫圖的影片。範例是[一個電壓，怎麼控制另一邊的電流](site/gate-line/index.html)，寫法、畫法和指令都在[講演模式](docs/lecture.md)。影片在本機或雲端合成，成品不進 git。

## 下次只要給教材

在本專案用 Codex 的 `$make-lesson` 或 Claude Code 的 `/make-lesson`，附上材料和你真正在意的問題。例如

> $make-lesson 把這份論文的圖二和方法段做成理解課。我學過微積分，但不懂這張圖怎麼支持作者的主張。請保留原符號，交付能離線試上的單檔。

也可以說「把第 3 至 12 頁教到我能自己寫出第一行」。可以用 `$review-lesson` 或 `/review-lesson` 複核既有課程。兩個技能各有一份共用原稿。未自動載入時讀[製課技能](.claude/skills/make-lesson/SKILL.md)與[複核技能](.claude/skills/review-lesson/SKILL.md)。

工具會匯入素材、檢查課稿、製作聲音、試播與封裝。找出矛盾、閱讀圖表、核對原文、推導和設計新題仍由製課者或執行技能的助理負責。沒有把整份原稿丟給外部語音服務的步驟。

## 本機製課

只試上現有課程不需要安裝。製課測試環境為 Python 3.12、Node.js 22、Chromium、FFmpeg。下列指令從專案根目錄執行。依作業系統安裝 FFmpeg 與 Chromium 所需的系統函式庫。

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-authoring.txt
npm install --no-save --no-package-lock playwright@1.66.1
npx playwright install chromium --only-shell
bash tools/setup_fonts.sh
bash tools/setup_voice.sh
```

最後兩步分別下載字型與語音模型（Qwen3-TTS，約 4.5 GB，會一併安裝 `requirements-voice.txt`）。舊課 `mos-switch` 另用 `bash tools/setup_voice.sh --legacy`。省略它們仍能用系統字型和無聲版。支援 PDF、PPTX、DOCX、Markdown、TXT，也能直接讀貼上的材料。匯入會留在 `work/`。從一份 PDF 開始的例子如下，檔名和頁碼依原稿調整。

```bash
python3 tools/new_lesson.py thermal-note handout.pdf --kind lecture --pages 3-12
# 製課者依 docs/teaching.md 編寫 lessons/thermal-note/film.yaml、驗算與必要的圖
python3 tools/produce.py thermal-note --voice --fonts --output work/exports/thermal-note.html
```

新課只建立草稿，留空會中止。`--kind` 還可選 `exercise` 或 `paper`。只製作無聲版用 `--silent`。沒有指定時會沿用完整的既有錄音。`--output` 只接受新檔名，產生一個內含所需字型、程式、課稿和選配錄音的 HTML。每次改課後重建字型建議加 `--fonts`。原始教材與學生紀錄不會被封裝。

不準備新教材也可直接跑

```bash
python3 tools/produce.py first-bad --output work/exports/first-bad-copy.html
python3 tools/transfer.py
```

## 驗收與維護

```bash
python3 -m unittest discover -s tests -v
node --test tests/*.test.js
for id in nearest-point sky-ring first-bad first-line two-springs cv-ruler pinch-off
do
  python3 tools/build.py "$id" || exit 1
  python3 tools/goals.py "$id" || exit 1
  node tools/test_page.js "$id" "shots/$id" || exit 1
done
```

打開 `shots/` 查畫面。無真人紀錄時，隔天推導比例是「量不到」。工程檢查與機器聽寫都無法代替學習成效或實聽。舊手繪課和圖文頁保留無聲，另有歷史版本 `mos-switch` 與 `two-vp`，沒有改成新課格式。

| 想解決的事 | 專案文件 |
|---|---|
| 取捨與驗收 | [設計原則](docs/design-principles.md) · [主要目標與人工複核](docs/project-goals.md) |
| 名師怎麼教，能推論到哪裡 | [21 位教師與教育研究](docs/research/2026-12-29-teachers.md) · [試作計畫](docs/research/2026-12-29-understanding-plan.md) · [實測結果與限制](docs/research/2026-12-30-understanding-results.md) |
| 備課與製作 | [流水線與關卡](docs/pipeline.md) · [教學做法](docs/teaching.md) · [各類來源](docs/sources.md) · [課稿格式](docs/format.md) · [聲音與留白](docs/voice.md) · [講演模式](docs/lecture.md) |

程式碼採 [MIT](LICENSE)。舊圖文頁含 [KaTeX](https://katex.org)（MIT）。隨課字型子集附 [Iansui](site/nearest-point/fonts/iansui-OFL.txt) 和 [Chiron GoRound TC](site/nearest-point/fonts/chiron-OFL.txt) 的 OFL 授權。教材、模型與第三方資源各有自己的授權。未取得原作者或使用者授權前請留在本機。
