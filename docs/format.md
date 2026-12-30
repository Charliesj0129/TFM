# 理解模式的課稿格式

新課放在 `lessons/<代號>/film.yaml`。先看[備課順序](teaching.md)與[骨架](../lessons/_understanding/film.yaml)。最小的完整例子是[二分搜尋習題](../lessons/first-bad/film.yaml)。新增一堂課通常只需要課稿、`verify.js`，畫專業圖時再加 `scene.js`。不用複製播放器。

## 從空白到成品

```bash
python3 tools/new_lesson.py my-class --kind lecture
# 讀完原稿填寫 lessons/my-class/film.yaml，補圖與獨立驗算
python3 tools/produce.py my-class --voice --fonts --output work/exports/my-class.html
```

草稿中的「待填」會被擋下。原檔已存在就沿用或選新代號。`produce.py` 依序檢查課稿、選配錄音、建置、目標量測、瀏覽器試上，最後才另存新檔並測離線開啟。手動拆開可用下列指令。

```bash
python3 tools/build.py nearest-point
python3 tools/goals.py nearest-point
node tools/test_page.js nearest-point shots/nearest-point
python3 tools/pack_film.py nearest-point work/exports/projection-check.html
node tools/test_pack.js work/exports/projection-check.html
```

## 最外層

| 欄位 | 寫法 |
|---|---|
| `id`、`kind`、`revision` | 代號同目錄，小寫英數與連字號。選 `lecture`、`exercise`、`paper`。版次用引號，如 `'1'`。隔天題、複核標準或會影響比較的教學內容改版時更換版次。 |
| `title`、`puzzle`、`core` | 封面短題名、開場矛盾、結尾能講給同學聽的核心關係。前兩項都不能劇透。 |
| `sources` | 每筆以代名為鍵。`title` 和 `where` 必填，可附 `url`。點「看依據」時會看見。原稿、自編與延伸分開列，詳見[出處](sources.md)。 |
| `terms` | 記號或操作對應圖、物理或系統意義。教過的記號會出現在「看依據」。多字記號建議加引號，避免 YAML 把 `on`、日期或數字讀成其他型別。 |
| `boards` | 每張板必有 `alt`，描述當下能看到的線索。選 `lines` 一到四行、`rows` 最多四列十欄的等寬資料表，或 `custom: true` 自訂圖。 |
| `chapters` | 依序列出段落。最後一段專供白紙重建和教給新生，先前的紀錄不混進結尾。 |
| `next_day` | `prompt` 完整新題，`change` 說明相對課中改了什麼，`start`、`reason`、`check` 各寫一項能人工核對的判準，包含可接受的解法和結果。 |

檢查器會擋重複鍵、未知欄位和未完成的提示文字。只寫能交給學生的內容。靜態網頁的原始碼包含課稿與隔天解答，沒有監考或保密功能。

## 段落與一步的大小

段落必有唯一的 `id`、短 `title`、`source` 和 `steps`。研究論文另用 `claim` 區分 `observation`、`inference`、`extension`，觀測必須能定位到圖、表或頁。換證據層級時換段。每段第一步選 `board`。之後不寫 `board` 就留著這張圖，重選會清板重畫。句子的 `source` 可以覆寫本段來源。

| 每步擇一 | 做什麼 |
|---|---|
| `say` | 一次說明一個可指認的動作。 |
| `think` | 提問並等候。附 `name`、`hints` 陣列。`back` 可指到本段或之前的段落代號。下一步要給核對理由，不能連問。途中及結尾各自的題名不可重複。 |
| `derive` | 落筆一行數學或邏輯操作，附 `why` 說明為什麼成立、`uses` 陣列對回 `terms`。同一白板最多三行推導。結果要等學生動筆後再寫。 |
| `insight` | 畫黃線強調兩條路相遇的那句話。可不使用。 |

每步可加 `read` 口語讀法、`pause` 留白秒數、`lens` 視角名稱、`role` 教學任務。請標出至少兩個有意義且不同的 `lens`。不要靠名稱相異湊數。符號與數字的唸法見[聲音規格](voice.md)。

```yaml
- id: triangle
  title: 路程藏在哪一邊
  source: geometry
  claim: extension
  steps:
    - board: angle
      say: 紅邊是波前往前走的距離。黑邊連著兩座天文台。
      lens: 看直角三角形的投影
    - think: 只用黑邊和角度，把同一條紅邊寫出來。
      name: 同一條紅邊
      hints: [黑邊是斜邊。紅邊在角的哪一側？]
    - derive: d = D cos θ
      uses: [d, D, cos, θ]
      why: 把黑邊投到波走的方向。紅邊同時是路程，也是站距的影子。
      role: bridge
```

這是段落片段。完整的記號、圖、來源與前提在[論文課稿](../lessons/sky-ring/film.yaml)。字幕與板書支援 `V_{fb}`、`x_i`、`e^{x_i}` 等簡單上下標。複雜分式或矩陣請拆步，或做專業圖。這一版沒有完整的 LaTeX 解析器。自動檢查涵蓋列入 `uses` 的記號、拉丁與希臘字母及部分算子，作者仍要逐字核對。

## 固定的思考要求

下列是編輯標記，不會變成畫面上的制式清單。可多次停筆，不固定題數。

| `role` | 學生得到的機會 |
|---|---|
| `first` | 第一行推導出現以前先自己起步。用 `think`。 |
| `bridge` | 指出兩個物件、步驟或表示法在哪裡相等。 |
| `trap` | 發現容易犯的錯，知道為什麼有誘惑力。 |
| `limit` | 用反例或具體尺度找到適用邊界。 |
| `use` | 做一次真正的工程、觀測或計算選擇。 |
| `research` | 回到有依據的研究問題，說清證據和未決之處。 |
| `transfer` | 用 `think` 在另一個情境當場試一次，先於重建。 |
| `recall` | 最後一段用 `think` 收掉答案，只留已知條件。 |
| `teach` | 重建後用 `think` 講給新生聽。下一句提供對照。 |

## 專業圖與驗算

自訂板書由課程自己的 `scene.js` 提供 `function illustrate(view, pen)`。`view` 是 `boards` 的鍵。用 720 × 558 的座標，上方 350 留給圖，下面留給推導。`pen.write(x,y,text,color,{size})` 寫字，`pen.draw(points,color,seconds)` 畫點列，`pen.line(x0,y0,x1,y1)` 生成手繪線。`pen.show((t,p)=>svgString,seconds)` 以 0 到 1 的進度畫自訂 SVG。只放自己寫、看過的程式。禁止把原稿的 HTML、腳本或未處理文字拼進 SVG。

- 可用 `ink`、`red`、`blue`、`green`、`dim` 與 `orange`。方向與差別也要有標籤。看直角時兩軸同尺度，示意圖和實測資料要標清楚。
- 有數值或邏輯結果時寫 `verify.js`，內容為無參數函式運算式，回傳各項名稱與相對誤差。條件檢查用 0 表示通過、1 表示錯誤。每項必須有限、非負、小於 0.01。用獨立做法驗實際畫面的數值，零值另選有意義的尺度或精確比對。例見[格點搜尋](../lessons/nearest-point/verify.js)、[路徑長差](../lessons/sky-ring/verify.js)、[窮舉](../lessons/first-bad/verify.js)。
- 打開 `shots/<代號>/` 看桌機、手機、停筆、提示、結尾、隔天題。需要每句都截時加 `SF_ALL_SHOTS=1`。測試只攔部分版面與提前揭曉錯誤。線穿過字、圖例不清、數學錯誤與不自然的語氣仍須人工查。

## 舊課

既有 `index.html + script.js` 的手繪片與 `index.html + page.js` 的圖文頁維持原引擎。最早的 `mos-switch` 另有[歷史格式](legacy-format.md)和裝置語音流程，只供維護舊課。`site/` 是建置產物，改動從 `lessons/` 或 `engine/` 開始。
