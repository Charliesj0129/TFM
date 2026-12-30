# TFM 理解模式交接 · 2026-12-30

工作分支 `claude/gifted-fermat-dgbrtj`，由 PR #2 併向 `main`，基準 `526299c`。請以 `git rev-parse HEAD` 核對目前版本。原始碼、三堂可直接開啟的課、離線字型、可選錄音、文檔和技能都在這個分支。原始講義、模型、私人試作與學生紀錄留在本機。

## 先試一堂

1. 用瀏覽器開 [不可能調準的旋鈕](site/nearest-point/index.html)，保留旁邊的資源。拿紙筆從頭上一次。另有[論文讀圖](site/sky-ring/index.html)和[演算法習題](site/first-bad/index.html)。
2. 預設無聲。可勾選旁白或播放中切換。[短試聽](docs/voice-sample.mp3)是定版聲線「說書人・更亮」。先自己決定怎麼做，再看提示。要做隔天題請從頭上完，隔天用同一瀏覽器和檔案回來。
3. 下次附上素材，說「$make-lesson 把這份教材做成理解課，保留記號，附離線單檔」。驗課可用 `$review-lesson`。[README](README.md) 有環境設定、手動命令和完整回歸。

## 維護入口

- 從教材到單檔的七站與關卡見[流水線](docs/pipeline.md)。先跑 `python3 tools/gates.py <代號>`，看哪一關沒過、哪些還沒有人簽核。
- 聲線已定錨在 `engine/understanding/storyteller.wav`。來由見[試作紀錄](docs/research/2026-12-30-storyteller-voice-results.md)。沒有使用者要求不換。
- 先看[設計原則](docs/design-principles.md)、[實測結果](docs/research/2026-12-30-understanding-results.md)與[21 位教師的教學研究](docs/research/2026-12-29-teachers.md)。理解模式適用所有理工教材。保留第一性原理、先寫、兩種視角、失效條件、實務研究、當堂遷移、闔書重建、教給新生和隔天新題。題型隨內容選。
- [課稿規格](docs/format.md) 與[聲音規格](docs/voice.md)分開維護。改 `lessons/<代號>/film.yaml`、必要的 `scene.js` 與 `verify.js`。共用白板在 `engine/film/`，課稿播放、資料來源、旁白和隔天題在 `engine/understanding/`。不要手改 `site/`。
- 只需把既有成品攜出時，從根目錄執行 `python3 tools/pack_film.py sky-ring work/exports/sky-ring-copy.html`，檔名需尚未使用。再執行 `node tools/test_pack.js work/exports/sky-ring-copy.html`。改稿後請依 README 改用 `produce.py` 從頭製作。
- [技能原稿](.claude/skills/make-lesson/SKILL.md)與[複核步驟](.claude/skills/review-lesson/SKILL.md)放在 `.claude/skills/`。`.agents/skills/` 使用相對符號連結。尚未在其他使用者的 Codex 或 Claude Code 工作階段驗證自動發現。

## 已驗與待驗

38 項 Python、7 項 JavaScript 測試、三堂新課的桌機／手機 Chromium、離線單檔和四份舊課回歸均通過。126 段旁白跑過本機聽寫。技術結果與原則盲測見實測文件。未實測 Safari、Firefox、真人聽感、學科教師審稿或真實學習遷移。

接續工作優先取得同意後做隔天紙本推導，按[量測說明](docs/project-goals.md)複核。`python3 tools/transfer.py` 目前沒有真人資料。先確認題目和回收方式，再由使用者決定目標值。另有四項原則和兩項目標問題保留在各文件，不把草稿當成已確認要求。
