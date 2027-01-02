# 一堂課的流水線

從教材到可以交付的單檔，固定走七站。每站都有**定量**關卡和**定性**關卡。定量的由程式擋，不過就停。定性的由人看，看完簽名。兩種分開回報，程式全過不等於教得好。

門檻只寫在程式讀得到的地方，這裡只說在哪裡。要改門檻，先在 `docs/research/` 寫下理由。

| 站 | 做什麼 | 定量，程式擋 | 定性，人簽核 |
|---|---|---|---|
| 1 匯入 | `new_lesson.py` 讀教材到 `work/` | 列出要對原圖的頁 | |
| 2 解題 | 自己先解兩次，找第一步、錯法、第二條路。見[教學做法](teaching.md) | | **第一步**、**第二視角** |
| 3 寫課稿 | 填 `film.yaml`。見[格式](format.md) | 欄位、九個教學任務、至少兩個視角、每個符號有解釋、每段有來源、旁白不含符號。在 `tools/understanding.py` | **推導**、**來源** |
| 4 驗算 | 用另一種算法寫 `verify.js` | 每項誤差小於 1%。在 `tools/test_film.js` | |
| 5 旁白 | 用定版聲線錄。見[聲音](voice.md) | 下表六項。在 `engine/understanding/gates.json` | **聽感** |
| 6 試播 | `test_page.js` 走完手機與桌機 | 預設無聲、該停就停、不先露答案、不溢出、隔天題會出現 | **畫面** |
| 7 封裝 | `pack_film.py` 做成單檔 | 離線打得開 | |

## 一次跑完

```bash
python3 tools/new_lesson.py thermal-note handout.pdf --kind lecture --pages 3-12
python3 tools/produce.py thermal-note --voice --jobs 2 --fonts --output work/exports/thermal-note.html
```

第二行會依序跑第 3 到第 7 站，任何一關沒過就停。第 1 行之後的解題與寫稿由製課者做，程式代替不了。

## 旁白的六道數字關

| 關卡 | 門檻 | 擋什麼 |
|---|---|---|
| 咬字 | 無聲調拼音相符至少 0.93 | 漏字、念錯 |
| 數字 | 數字、點、負全部相符 | 整句對了九成，偏偏錯在數字 |
| 聲紋 | 和參考音相似至少 0.98 | 突然變成另一個人 |
| 收尾 | 沒有撞到長度上限 | 念完還拖著雜音 |
| 音高 | 九成句子在參考音 ±15% 內 | 整堂課忽高忽低 |
| 指紋 | 課稿、錄音檔、參考音三者一致 | 改了稿沒重錄、混進舊聲音 |

前四項每錄一句就驗，沒過就換亂數，最多錄三次。聲紋分數沒有校準過，不同聲音之間的分數也常在 0.97 以上，所以只攔得住明顯跑掉的句子。聲調、口音、好不好聽，機器都量不到。

結果存在 `lessons/<代號>/voice-report.json`，跟著課程進版本庫。沒有模型的人也能核對。

## 簽核

```bash
python3 tools/gates.py nearest-point
python3 tools/gates.py nearest-point --sign 聽感 --by 名字 --note 聽了開頭、最長句和所有數字
python3 tools/gates.py nearest-point --release
```

簽核要寫是誰、看了什麼，存在 `lessons/<代號>/review.yaml`。改了課稿或圖，相關的簽核自動失效。重錄旁白只讓「聽感」失效。`--release` 要求六項全部簽完。助理可以簽自己真的看過的項目，不能替人簽「聽感」。

## 最後才是成效

這條流水線保證做出來的東西正確、一致、能用。學生隔天能不能自己推出陌生題，要另外照[專案目標](project-goals.md)量。
