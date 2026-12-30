# lesson.yaml 格式

每堂課是 `lessons/<代號>/`，裡面有 `lesson.yaml`、`scene.js` 和自動產生的 `audio/`。

## 開頭

`id`、`title`、`promise`（一句話說學完能做什麼）、`about`、`minutes`、`source_note`、`mates`（同學的名字、座號 1–12、聲線）、`senses`（`channel`、`means`、`checked_by` 填驗收的段落標題）、`beats`。

## 段落 beats

`id`、`title`、`color`（舞台底色）、`scene`（`scene.js` 裡的名稱）、`set`（場景初始狀態）、`src`（依據）、`steps`。

## 步驟 steps

任何一句話都可以加 `v`：唸出來的版本。畫面上有符號、公式或英文時一定要寫。`$…$` 是公式。`say` 還可以加 `set`（同時改變場景）和 `fx: click`。

| 步驟 | 作用 | 欄位 |
|---|---|---|
| `say` | 老師講一句 | |
| `predict` | 先猜，不計對錯 | `key`、`opts`（文字陣列）、`after` |
| `reveal` | 收謎題，秀出當初的猜測 | `key` |
| `do` | 拉滑桿達成目標，會播可聽化 | `goal: {key, min, max}`、`done`、`keep: 1`（多聽一下） |
| `feel` | 用身體做 | `lines`（一串 `say`）、`btn` |
| `mate` | 抽到同學，同學說一句話 | `who`、`seat` |
| `call` | 抽到你 | `opts: [{t, re, ok: 1}]`，每個選項的 `re` 都要針對那個想法 |
| `listen` | 遮住畫面，用聽的回答 | `set`、`opts` |
| `eq` | 黑板加一行公式 | `why`、`say` |
| `again` | 重點一次剛才答錯的 | `none`（全對時說的話） |
| `open` | 換你當老師 | `ideas: [{t, any: [關鍵字]}]`、`model` |

選項順序會自動打亂，正解寫在哪都可以。

## scene.js

```js
const SCENES={
  名稱(el, st, api){            // el 是舞台，st 是狀態
    // 畫 SVG；要滑桿就放一個 <input type="range" id="knob">
    return {
      set(n){},                 // 合併新狀態並重畫
      get:k=>st[k],             // do 用它檢查目標
      sound:()=>[{rate:10,f:440,g:.1,t:.07}], // 可省略：每秒幾粒、音高、音量、長度
      stop(){}                  // 可省略：清掉計時器
    };
  }
};
```

舞台底色一律偏亮，文字用深色 `#1c1326`。地圖場景請命名為 `map`。
