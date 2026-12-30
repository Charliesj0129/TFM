const LESSON = {
  "id": "sky-ring",
  "kind": "paper",
  "revision": "1",
  "title": "早到的那一瞬間",
  "puzzle": "兩座天文台收到同一段重力波。一座早了幾毫秒，望遠鏡該往哪裡看？",
  "core": "兩站的到時差只告訴我們傳播方向在兩站連線上的投影。轉動方向仍能保留同一個讀數，所以單靠時差通常只圈出一條環帶。",
  "sources": {
    "arrival": {
      "title": "B. P. Abbott 等，Observation of Gravitational Waves from a Binary Black Hole Merger，PRL 116, 061102 (2016)",
      "where": "第 2 頁圖 1 第一列及圖說，DOI 10.1103/PhysRevLett.116.061102。對照曲線為合成示意。時間標記依圖說自繪，未擷取原波形。",
      "url": "https://dcc.ligo.org/public/0122/P150914/014/LIGO-P150914_Detection_of_GW150914.pdf#page=2"
    },
    "location": {
      "title": "同一篇 GW150914 論文",
      "where": "第 3 頁左欄，§II，第二段。天區為當時的推估，與下方的另一個事件分開。",
      "url": "https://dcc.ligo.org/public/0122/P150914/014/LIGO-P150914_Detection_of_GW150914.pdf#page=3"
    },
    "geometry": {
      "title": "LIGO Scientific Collaboration，GW170814 科學摘要",
      "where": "定位段落，兩站約三千公里，最長時差約十毫秒。平面波投影及五毫秒例題是教學推導。",
      "url": "https://ligo.org/science-summaries/gw170814/"
    },
    "virgo": {
      "title": "LIGO Scientific Collaboration，GW170814 科學摘要",
      "where": "圖 3 圖說。只比較完整參數估計下的兩站與三站，不混用快速定位值。",
      "url": "https://ligo.org/science-summaries/gw170814/"
    },
    "network": {
      "title": "LIGO 報導，100 New Gravitational-Wave Signals Challenge our Understanding of the Universe",
      "where": "2026 年 12 月 16 日，第四輪觀測後兩個階段的 115 則三站公開警報，100 則後來確認為訊號。分母為警報總數。",
      "url": "https://www.ligo.caltech.edu/news/ligo20261216"
    },
    "follow": {
      "title": "IGWN 公開警報使用指南，Sky Map Visualizations and Credible Regions in Aladin",
      "where": "天區可信區域與望遠鏡指向。麥克風與浮標為自編遠場例題。",
      "url": "https://emfollow.docs.ligo.org/userguide/resources/aladin.html"
    }
  },
  "terms": {
    "L": "先收到的 Livingston 站。圖上的左端點，與實際地圖方位無關。",
    "H": "後收到的 Hanford 站。圖上的右端點。",
    "Δt": "後者抵達時刻減前者，固定用 H 減 L。正值表示先到 L，單位毫秒。",
    "c": "模型中的重力波傳播速率，約每毫秒三百公里。",
    "D": "從 L 指向 H 的直線距離，約三千公里。畫成黑線。",
    "d": "波前沿自己的法線移動的帶號距離。投影為正時朝前畫紅邊，方向反過來時取負。",
    "θ": "從 L 指向 H 的基線和波傳播方向的夾角。朝向波源得反過來看。",
    "cos": "餘弦，將方向沿基線投影的帶號比例。在此銳角三角形裡是鄰邊除以斜邊。",
    "÷": "拿讀到的時差跟最大時差比較，單位相消，留下比例。"
  },
  "boards": {
    "overlay": {
      "custom": true,
      "alt": "時間軸上兩條示意曲線接近重疊，圖例標記第二條經過平移與反相"
    },
    "times": {
      "custom": true,
      "alt": "兩條時間軸，依原論文圖一的文字說明重畫兩個時刻"
    },
    "base": {
      "custom": true,
      "alt": "兩站連線約三千公里"
    },
    "parallel": {
      "custom": true,
      "alt": "波前沿兩站連線從左向右掃過"
    },
    "across": {
      "custom": true,
      "alt": "波前跟兩站連線平行，兩站同時到達"
    },
    "half": {
      "custom": true,
      "alt": "波走過的紅邊是三角形的鄰邊，站距是斜邊"
    },
    "angle": {
      "custom": true,
      "alt": "紅色投影與黑色基線構成直角三角形，角度採實際時差的近似值"
    },
    "rotate": {
      "custom": true,
      "alt": "一根傳播方向箭頭繞著站軸旋轉，軸上的投影不變"
    },
    "circle": {
      "custom": true,
      "alt": "同一投影對應一圈方向，這是幾何示意而非論文的機率圖"
    },
    "region": {
      "alt": "作者給的是一塊天區",
      "lines": [
        "GW150914　兩站",
        "90% 可信天區",
        "約 600 平方度"
      ]
    },
    "compare": {
      "alt": "另一事件完整參數估計得到的可信天區",
      "lines": [
        "GW170814　另一個事件",
        "完整分析，90% 可信天區",
        "兩站　700 平方度",
        "三站　60 平方度"
      ]
    },
    "sound": {
      "alt": "兩支麥克風收到遠處聲音",
      "lines": [
        "兩支麥克風相隔 3.4 公尺",
        "聲速每秒 340 公尺",
        "報表寫時差 12 毫秒"
      ]
    }
  },
  "chapters": [
    {
      "id": "evidence",
      "title": "先讀圖說",
      "source": "arrival",
      "claim": "observation",
      "steps": [
        {
          "board": "overlay",
          "say": "我們先讀圖例。這裡用兩條示意線，重現論文第一張圖右上角的讀法。",
          "clip": "a6cc48be2579272a062e"
        },
        {
          "think": "兩條線幾乎疊在一起。這樣就能說，兩站同時收到訊號嗎？",
          "name": "讀圖例",
          "role": "first",
          "hints": [
            "先別看波峰。紅色那一行，除了站名還寫了什麼？",
            "如果先把一條線挪動過，還能拿重疊後的位置認定到站時間嗎？"
          ],
          "clip": "eee868d8311f9649df9c"
        },
        {
          "say": "先保留。為了比較形狀，作者把紅線往前移了一段，也把它上下翻過來。",
          "role": "trap",
          "clip": "75950e0f1419ae82204f"
        },
        {
          "say": "兩台儀器朝向不同。翻面是為了對照，時間差得另外讀。",
          "clip": "904a1342fc6302e022ac"
        },
        {
          "board": "times",
          "say": "L 站先到，H 站晚 6.9 毫秒。圖上只重畫了到站時刻。",
          "read": "左站先到，右站晚了六點九毫秒。圖上只重畫了到站時刻。",
          "clip": "6c87fef77812f41170af"
        },
        {
          "say": "這個數字還有不確定性。往上半毫秒，往下零點四毫秒。",
          "clip": "476583fc8a4fe48fd007"
        },
        {
          "think": "如果只留這一個時間差，畫得出波從哪來嗎？先寫你能確定的第一件事。",
          "name": "資料說到哪裡",
          "hints": [
            "想想哪個站先碰到波。這能排除哪些方向？",
            "還有什麼方向也會先碰到同一站？"
          ],
          "clip": "fb700c2d28f7ed7c9411"
        },
        {
          "say": "先後次序有了。可是還沒知道，波斜著走了多少。",
          "clip": "5bc60be12eb1f381ae07"
        }
      ]
    },
    {
      "id": "sweep",
      "title": "一片波前掃過來",
      "source": "geometry",
      "claim": "extension",
      "steps": [
        {
          "board": "base",
          "say": "想像遠處來的波，在地球這一小段，像一面平牆往前推。",
          "lens": "從波前移動的路程看時差",
          "clip": "c7905c4c728c93eb2df5"
        },
        {
          "say": "兩站相距約三千公里。光走一毫秒，大約三百公里。先用這個速度。",
          "clip": "e389182aac110630bcb0"
        },
        {
          "think": "兩座時鐘已經對準。哪個方向掃過來，會讓兩站等得最久？",
          "name": "最慢相遇",
          "hints": [
            "同一片波前碰到第一站以後，最多還能走多遠才碰到另一站？"
          ],
          "clip": "85bfd7b917389722fefe"
        },
        {
          "board": "parallel",
          "derive": "3000 ÷ 300 = 10 毫秒",
          "uses": [
            "D",
            "c",
            "÷"
          ],
          "why": "沿著連線走，得走完整段。三千除以三百，這是最大的時間差。",
          "clip": "c1bf80a253fe9987b9e3"
        },
        {
          "board": "across",
          "say": "換個方向。這一次，波前同時壓過兩站。時差縮到零。",
          "clip": "6ae7a20a03c9642fdfb3"
        },
        {
          "say": "兩站的距離沒變。會變的，是波在兩次相遇之間走了多遠。",
          "clip": "05f0fe698619901ce094"
        }
      ]
    },
    {
      "id": "triangle",
      "title": "路程藏在哪一邊",
      "source": "geometry",
      "claim": "extension",
      "steps": [
        {
          "board": "half",
          "say": "先拿五毫秒試一遍。看紅線，它是波往前走的路，跟藍色波前垂直。",
          "clip": "348c2c72ddd396fd6b86"
        },
        {
          "derive": "300 × 5 = 1500 公里",
          "why": "每毫秒三百公里。五毫秒剛好走了一千五百公里，也就是站距的一半。",
          "uses": [
            "c",
            "Δt",
            "d"
          ],
          "clip": "5a19d466366f71d8c0e6"
        },
        {
          "say": "黑邊是斜邊，紅邊靠著那個角。紅邊除以黑邊，就是餘弦。",
          "clip": "75df302880f5d8f7c20e"
        },
        {
          "derive": "cos θ = 1500 ÷ 3000 = 0.5",
          "why": "一半對應六十度。這個角量的是波往哪走，回頭看才是波源。",
          "uses": [
            "cos",
            "θ",
            "d",
            "D",
            "÷"
          ],
          "clip": "54e9407554a07e2ddad8"
        },
        {
          "board": "angle",
          "derive": "d = c Δt",
          "why": "換回論文的事件。用右站時間減左站時間，再乘速度，就是紅邊。",
          "uses": [
            "d",
            "c",
            "Δt",
            "H",
            "L"
          ],
          "clip": "5a8dbda7583a3221f52b"
        },
        {
          "think": "紅邊用路程算過一次了。現在只用黑邊和角度，把同一段寫出來。",
          "name": "同一條紅邊",
          "hints": [
            "黑邊往傳播方向投下去的影子有多長？",
            "剛才餘弦是紅邊除以黑邊。"
          ],
          "clip": "127c5ee9c22c1c964528"
        },
        {
          "derive": "d = D cos θ",
          "uses": [
            "d",
            "D",
            "cos",
            "θ"
          ],
          "why": "把黑邊投到波走的方向。紅邊同時是路程，也是站距的影子。",
          "role": "bridge",
          "clip": "1530d50065642e1a8ef7"
        },
        {
          "derive": "cos θ = c Δt ÷ D ≈ 0.69",
          "uses": [
            "cos",
            "θ",
            "c",
            "Δt",
            "D",
            "÷"
          ],
          "why": "兩個紅邊相等。六點九毫秒除以十毫秒，餘弦大約是零點六九。",
          "clip": "8747ad2f1ac04e11c10e"
        },
        {
          "say": "這約是四十六度。拿六十度的例子比，投影更長，角度應該更小。",
          "clip": "d66a0035241de3783428"
        }
      ]
    },
    {
      "id": "freedom",
      "title": "繞著兩站轉",
      "source": "geometry",
      "claim": "extension",
      "steps": [
        {
          "board": "angle",
          "think": "有人想把望遠鏡對準紙上那一點。把紙繞兩站連線翻過去，時差會變嗎？",
          "name": "少了哪一個角",
          "hints": [
            "兩站固定，紅邊的長度改變了嗎？"
          ],
          "clip": "232b18978f39594a5d1a"
        },
        {
          "board": "rotate",
          "say": "換個看法。手指指向波前進的方向，繞著兩站連線慢慢轉。",
          "lens": "固定投影後還有哪些旋轉自由度",
          "pause": 1.5,
          "clip": "546455803e5f3e0c3c0c"
        },
        {
          "say": "黑點是指尖投在軸上的影子。你繞了一圈，它一次也沒挪動。",
          "clip": "e7ad4ff2ceb88d0d1dac"
        },
        {
          "insight": "一個時間差，通常對應一整圈方向。",
          "clip": "a9a4cbfeaab6ca0df519"
        },
        {
          "board": "circle",
          "say": "指尖反過來，才指向天上的波源。反過來也還是一圈。",
          "clip": "0f057b787fd6f09ac28b"
        },
        {
          "say": "如果時差剛好達到上限，手指就順著軸，這圈才會縮成一點。",
          "role": "limit",
          "clip": "c9cf8bcca664e69ea655"
        },
        {
          "say": "真實時差有誤差。細圈會變成一條帶子，還得看兩台儀器對各方向有多敏感。",
          "clip": "cce4c269c8fed66b3535"
        }
      ]
    },
    {
      "id": "authors",
      "title": "回頭看作者怎麼寫",
      "source": "location",
      "claim": "inference",
      "steps": [
        {
          "board": "region",
          "say": "回到原論文第三頁。作者報的是一片天區，約六百平方度。",
          "clip": "79b4ede038f71875151d"
        },
        {
          "say": "在這套分析裡，這片區域包含九成的定位機率。面積沒有告訴我們它的形狀。",
          "clip": "5811b854414f91820ddc"
        },
        {
          "say": "只靠剛才的三角形算不出這個面積。別把我們的示意圈當成作者的機率圖。",
          "clip": "3a12895e14930703c9c5"
        }
      ]
    },
    {
      "id": "network",
      "title": "另一場事件怎麼查",
      "source": "virgo",
      "claim": "inference",
      "steps": [
        {
          "board": "base",
          "think": "加第三站。擺在原來的直線上，還是偏到旁邊，才多量到一個方向？",
          "name": "增加一條約束",
          "hints": [
            "想想繞原來的軸轉時，第三站的影子會不會動。"
          ],
          "back": "freedom",
          "clip": "3e27601a3b83e0e366ef"
        },
        {
          "board": "compare",
          "say": "偏到旁邊，就多一條不同方向的基線。兩圈相交，候選方向通常剩兩個。",
          "clip": "b6c27c79e5a9770faea6"
        },
        {
          "say": "看另一個事件。比較同一套完整分析，兩站約七百平方度，三站約六十。",
          "clip": "b99124a87cf142b0f4f8"
        },
        {
          "say": "加第三站縮小了搜尋區。但換了事件、雜訊或站的位置，比例都會變。",
          "clip": "fb5599fce44041aeeb17"
        },
        {
          "say": "後來的觀測報告也能檢查這點。他們回看了一百一十五則三站警報。",
          "role": "research",
          "source": "network",
          "clip": "8329fcab95b0f8d5b050"
        },
        {
          "say": "加入第三站後，約五分之一的警報，搜尋面積縮到十分之一或更小。",
          "source": "network",
          "clip": "657686a3509133cb039f"
        },
        {
          "say": "這是對警報做的統計。並非每一則警報，後來都確認是重力波。",
          "source": "network",
          "clip": "e7fe13ab4921c65b046a"
        }
      ]
    },
    {
      "id": "microphones",
      "title": "在另一個系統裡檢查",
      "source": "follow",
      "claim": "extension",
      "steps": [
        {
          "board": "circle",
          "say": "真要排望遠鏡觀測，團隊會讀天區機率圖，決定有限的視野先看哪一塊。",
          "role": "use",
          "clip": "c0b2cfbfa0e5717529f1"
        },
        {
          "board": "sound",
          "think": "換成兩支麥克風，遠方傳來同一聲音。報表的時差可信嗎？先算一道界線。",
          "role": "transfer",
          "name": "麥克風",
          "back": "sweep",
          "hints": [
            "最快跟最慢的兩條路，最多差多少公尺？",
            "三點四公尺除以每秒三百四十公尺。"
          ],
          "clip": "fa2a2171897a97f9e80c"
        },
        {
          "derive": "3.4 ÷ 340 = 0.01 秒",
          "uses": [
            "D",
            "÷"
          ],
          "why": "最多十毫秒。十二已經超過了，先查時鐘、回音，還有是不是認錯了訊號。",
          "clip": "73ddcffb1c9d90bbec1b"
        }
      ]
    },
    {
      "id": "rebuild",
      "title": "把論文闔上",
      "source": "geometry",
      "claim": "extension",
      "steps": [
        {
          "board": "base",
          "think": "站距三千公里，右站晚六點九毫秒。從白紙重畫三角形，推到一圈方向。",
          "name": "重建路程",
          "role": "recall",
          "back": "triangle",
          "hints": [
            "先畫通過右站的波前。從左站向它畫垂線。",
            "紅邊有兩種寫法，一次算路程，一次算投影。"
          ],
          "clip": "cf4c99e28132956a63ba"
        },
        {
          "board": "angle",
          "say": "路程除以站距，得到角度的餘弦。知道角度，卻還能繞著站軸轉。",
          "clip": "1c5e70c099a2f682b294"
        },
        {
          "board": "base",
          "think": "大一同學問，兩座鐘都換得更準，還缺什麼？用手比給他看。",
          "name": "講給新生",
          "role": "teach",
          "back": "freedom",
          "hints": [
            "把筆當站軸。另一支筆繞它轉一圈。"
          ],
          "clip": "f5e3645fbd459edc792d"
        },
        {
          "board": "rotate",
          "say": "鐘更準，圈就更細。但繞軸轉的那些方向，兩座鐘還是分不出來。",
          "pause": 2,
          "clip": "1f141817b285b5aa9492"
        }
      ]
    }
  ],
  "next_day": {
    "prompt": "海上的兩個浮標相距六百公尺，同時偵測到同一條遠方直線波峰。假設波只在水平面傳播、速度已知、時鐘同步。能斷定波從北方來嗎？已知兩標連成東西線。若再加一個浮標，放在哪裡才能分辨？",
    "change": "從三維、有時差，改到二維、零時差。需要設計一個能消除歧義的新測量。",
    "start": "畫東西基線與同時穿過兩個浮標的波峰，或寫到時差為零代表東西方向投影為零。",
    "reason": "在水平面，傳播方向只剩南、北兩個可能，單憑同時到站無法判斷波來自哪一邊。",
    "check": "第三標放在連線北側或南側。若放北側，北方來的波先抵達它，南方來的後抵達。共線則仍同時。"
  },
  "recorded": true
};
startLesson(LESSON);
