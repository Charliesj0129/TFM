const LESSON = {
  "id": "nearest-point",
  "kind": "lecture",
  "revision": "1",
  "title": "不可能調準的旋鈕",
  "puzzle": "兩次量測各要不同的倍率。只准轉一顆旋鈕，停在哪裡才公平？",
  "core": "把兩次讀數當成一個點。旋鈕只能沿直線移動，離實測點最近時，剩下的誤差剛好垂直於這條線。",
  "sources": {
    "lab": {
      "title": "自編校正練習",
      "where": "第一節，輸入與輸出都用相同的電壓單位，儀器只調增益，零點固定。數值為示意，非實測。"
    },
    "mit": {
      "title": "Gilbert Strang／MIT 18.06SC，Projection matrices and least squares",
      "where": "Projections 與 Least squares 兩節。改用本課的兩筆數字與記號。",
      "url": "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/198bde3a6536b62989b6cc09495575c1_MIT18_06SCF11_Ses2.3sum.pdf"
    },
    "vmls": {
      "title": "Boyd 與 Vandenberghe，Introduction to Applied Linear Algebra",
      "where": "第 12 章，12.1 與 12.3。單一倍率為本課特例，配平方為自行推導。",
      "url": "https://web.stanford.edu/~boyd/vmls/vmls.pdf"
    },
    "nist": {
      "title": "NIST，Force Calibrations using Errors-in-Variables Regression",
      "where": "摘要，比較力計校正中兩側量測誤差與普通最小平方法。例中的倍率與誤差值為教學補充。",
      "url": "https://www.nist.gov/publications/force-calibrations-using-errors-variables-regression-and-monte-carlo-uncertainty"
    },
    "nano": {
      "title": "Measurement Error Models Enable Accurate Correlation of Nanoscale Properties and Structures，ACS Nano (2026)",
      "where": "摘要與結論。作者處理自變數帶量測誤差的問題，包括粒徑與光強的關聯。並非本課的兩點實驗。",
      "url": "https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956400"
    },
    "weight": {
      "title": "NIST 工程統計手冊，Weighted Least Squares Regression",
      "where": "§4.1.4.3，資料品質不一時的權重。以下數字與轉用情境為自編。",
      "url": "https://itl.nist.gov/div898/handbook/pmd/section1/pmd143.htm"
    }
  },
  "terms": {
    "g": "旋鈕的倍率，沒有單位。變大一格，第一次預測多一伏，第二次多兩伏。",
    "x": "兩個輸入組成的向量 (1, 2)，也是旋鈕多轉一格時在圖上走的方向。",
    "y": "兩個實測輸出組成的紅點 (4, 3)，座標單位都是伏特。",
    "e": "實測減預測，從藍點走到紅點的位移。這裡的正負次序要固定。",
    "·": "內積，同位置的數字相乘再相加。除以方向長度，得到沿該方向的帶號影長。",
    "√": "從平方還原長度，這一步是右一格上兩格的斜邊。",
    "²": "平方，把每一軸的差變成正方形面積。乘積單位是平方伏特。",
    "S": "兩筆輸出誤差的平方和。在圖上是紅線長度的平方，單位為平方伏特。",
    "÷": "同樣的單位相除，得到沒有單位的倍率。分母不能是零。"
  },
  "boards": {
    "dial": {
      "custom": true,
      "alt": "同一顆倍率旋鈕要把一伏變成四伏，兩伏變成三伏"
    },
    "track": {
      "custom": true,
      "alt": "兩次預測合成藍點，只能沿著右一、上二的直線移動"
    },
    "guess": {
      "custom": true,
      "alt": "從預測點到實測點畫一條紅線，試找更短的路"
    },
    "right": {
      "custom": true,
      "alt": "垂足位於預測直線上，從此處往實測走，誤差與直線成直角"
    },
    "detour": {
      "custom": true,
      "alt": "另找一個藍線上的點，它到紅點的距離是直角三角形的斜邊"
    },
    "split": {
      "custom": true,
      "alt": "把誤差分成兩個分量，一個向右，一個向下"
    },
    "cost": {
      "custom": true,
      "alt": "橫軸是倍率，縱軸是兩次誤差的平方和"
    },
    "compare": {
      "custom": true,
      "alt": "同一倍率給兩次讀數帶來不一樣的偏差"
    },
    "blank": {
      "custom": true,
      "alt": "白板只留下輸入和實測數字"
    },
    "mix": {
      "alt": "一個音量旋鈕影響兩個聲道",
      "lines": [
        "同一顆音量旋鈕",
        "每格多出（2，1）",
        "要靠近（1，3）"
      ]
    }
  },
  "chapters": [
    {
      "id": "conflict",
      "title": "一顆旋鈕的困境",
      "source": "lab",
      "steps": [
        {
          "board": "dial",
          "say": "看第一行。輸入一伏，量到四伏。旋鈕調四倍，剛剛好。",
          "clip": "3183610d22721a9581fa"
        },
        {
          "say": "可是第二次，輸入兩伏，只量到三伏。",
          "clip": "03694d5bc5b6f47d7da9"
        },
        {
          "think": "兩次都得用同一個倍率。你會先在紙上畫什麼？",
          "name": "第一步",
          "role": "first",
          "hints": [
            "先別找倍率。把兩次預測分別放到兩根軸上。",
            "倍率調成一，再調成二。標出這兩個點。"
          ],
          "clip": "5342d2acd8e6828bbc3e"
        },
        {
          "board": "track",
          "say": "把兩次預測併成一個點。橫著看第一次，直著看第二次。",
          "lens": "幾何，沿著能走的直線找垂足",
          "clip": "7b7e242f3e35afb9bbba"
        },
        {
          "say": "旋鈕多轉一格，藍點往右一格、往上兩格。它離不開這條線。",
          "clip": "17c2ccd1b510565cca8a"
        },
        {
          "say": "可是紅點根本不在線上。得先講清楚，差多少算遠。",
          "pause": 1,
          "clip": "1b051c97bf400ee0d5a3"
        },
        {
          "board": "guess",
          "say": "先讓兩筆讀數同等重要。就量這條紅線有多長。",
          "clip": "b827e6c9dc66d29ccc52"
        },
        {
          "say": "橫著差多少，直著又差多少，各自平方再相加，就是紅線的長度平方。",
          "clip": "aab197131f659438cfdc"
        },
        {
          "say": "長度不會是負的。最短的那條，平方也最小。",
          "clip": "7a9879693b7d5982060b"
        },
        {
          "think": "把手指放在藍點上。沿線移動，紅線在什麼時候最短？",
          "name": "最近的點",
          "hints": [
            "從紅點往藍線畫一條垂線。",
            "再找別的點。它到紅點，是直角三角形的哪一條邊？"
          ],
          "clip": "cbf8440880d86ab5ee6f"
        },
        {
          "board": "detour",
          "say": "沿著藍線挪開一點。從新位置到紅點，得走綠色虛線那條斜邊。",
          "clip": "fde457a3ca5eec873716"
        },
        {
          "say": "新距離的平方，等於原來那段的平方，再加上你挪的那段的平方。",
          "clip": "7ff4baffad884df6d74a"
        },
        {
          "insight": "剩下的誤差，剛好跟能走的路垂直。",
          "clip": "47ab0fcad37837d6185f"
        }
      ]
    },
    {
      "id": "shadow",
      "title": "怎麼把直角寫下來",
      "source": "mit",
      "steps": [
        {
          "board": "split",
          "say": "試試倍率二。藍點在二、四。回到紅點，要往右二，往下一。",
          "clip": "f920ccc822a9b5a7e7ac"
        },
        {
          "say": "把誤差投到路的方向。水平那段往前幫忙，垂直那段往後拉。",
          "clip": "120fd9ef27c65a578b1c"
        },
        {
          "derive": "1 × 2 + 2 × (−1) = 0",
          "why": "沿路的方向是右一、上二。兩個分量分別乘上去，剛好抵消。",
          "uses": [
            "·"
          ],
          "clip": "30e738e7bb6e359e04bf"
        },
        {
          "say": "這叫內積。為什麼相乘再加，就能看見影子？",
          "clip": "388ebb48548f9a5d050a"
        },
        {
          "derive": "√(1² + 2²) = √5",
          "why": "右一、上二。用畢氏定理，這一步長根號五。",
          "uses": [
            "²",
            "√",
            "x"
          ],
          "clip": "7c931e4a61cc13777497"
        },
        {
          "say": "想像沿藍線放一把尺。橫走一格，尺上的影子是一除以根號五。",
          "clip": "43c557e6c2fb94ea7894"
        },
        {
          "say": "往上走一格，影子是二除以根號五。分母就是藍線走一步的長度。",
          "clip": "27e8dae097f16f000efe"
        },
        {
          "say": "橫走兩格、直退一格。兩段影子分母相同，分子一加就是剛才的零。",
          "role": "bridge",
          "clip": "27a28d875d2d2a040f45"
        },
        {
          "board": "right",
          "derive": "e = y − g x",
          "why": "換成字母。實測是紅點，預測是倍率乘方向。相減才是誤差。",
          "uses": [
            "e",
            "y",
            "g",
            "x"
          ],
          "clip": "3d639765851c53f9fb91"
        },
        {
          "think": "用 x 和 e 寫出「沿路的影子消失」。",
          "read": "用方向和誤差，寫出，沿路的影子消失。",
          "name": "影子消失",
          "hints": [
            "把方向與誤差對應的分量相乘再加。",
            "沿路的長度不等於零。只要分子等於零就行。"
          ],
          "clip": "dbf6639e15f82142c51e"
        },
        {
          "derive": "x · e = 0",
          "why": "方向跟誤差的內積等於零。這就是紙上的直角。",
          "uses": [
            "x",
            "·",
            "e"
          ],
          "clip": "2c739e18e545a6c44875"
        }
      ]
    },
    {
      "id": "solve",
      "title": "不靠猜，也能找到倍率",
      "source": "vmls",
      "steps": [
        {
          "board": "right",
          "derive": "x · (y − g x) = 0",
          "why": "把剛才的誤差放回去。唯一不曉得的，就是倍率。",
          "uses": [
            "x",
            "·",
            "y",
            "g"
          ],
          "clip": "77f933eacf09910f2874"
        },
        {
          "derive": "x · y = g (x · x)",
          "why": "分開相乘，再移項。右邊只留下和倍率有關的部分。",
          "uses": [
            "x",
            "·",
            "y",
            "g"
          ],
          "clip": "52418161d0208965ff24"
        },
        {
          "think": "要讓倍率單獨留下，得先確定哪個量不為零？",
          "name": "分母的陷阱",
          "hints": [
            "想像兩次輸入都設成零。旋鈕還有用嗎？"
          ],
          "clip": "6b2969cc75a338cb4b93"
        },
        {
          "derive": "g = (x · y) ÷ (x · x)",
          "why": "方向的長度平方不能是零。兩次都不給輸入，就永遠測不出倍率。",
          "uses": [
            "g",
            "x",
            "·",
            "y",
            "÷"
          ],
          "clip": "b153463278c8e3bf826b"
        },
        {
          "say": "分子是一乘四，加二乘三，等於十。分母是一加四，等於五。",
          "clip": "2ba409e8c29bf771c4c7"
        },
        {
          "insight": "十除以五，找回圖上的二。",
          "clip": "c83ee20363a1df978ee9"
        }
      ]
    },
    {
      "id": "cost",
      "title": "換個角度，直接算代價",
      "source": "vmls",
      "steps": [
        {
          "board": "compare",
          "say": "先把圖收起來。第一筆要四倍，第二筆要一點五倍。",
          "lens": "代數，配平方找最低代價",
          "clip": "72db149c58691e79d6a3"
        },
        {
          "think": "各退一半，取平均二點七五倍。我們平均的是倍率，還是輸出偏差？",
          "name": "平均的是什麼",
          "hints": [
            "兩個倍率各差一點二五。把這個差乘上各自的輸入試試。"
          ],
          "role": "trap",
          "clip": "8b04acf5672731335128"
        },
        {
          "say": "倍率各讓了一點二五。第一筆少一點二五伏，第二筆卻多了兩點五伏。",
          "clip": "c149108ed8d017ed4500"
        },
        {
          "derive": "S = (4 − g)² + (3 − 2g)²",
          "why": "我們說好要比輸出差的平方和。把兩行各自的差寫進來。",
          "uses": [
            "S",
            "g",
            "²"
          ],
          "clip": "ea1b00ff68c2c84023a3"
        },
        {
          "derive": "S = 5g² − 20g + 25",
          "why": "展開後，平方項是一份加四份。一次項是負八份，再減十二份。",
          "uses": [
            "S",
            "g",
            "²"
          ],
          "clip": "5bf1cbce5263a007883f"
        },
        {
          "think": "先提出五。括號裡要湊出哪個完全平方，才看得見最低點？",
          "name": "配平方",
          "hints": [
            "倍率平方減四倍的倍率，要加幾才是完全平方？",
            "加四再減四，留意括號外還有個五。"
          ],
          "clip": "d735937cdecce0f89cec"
        },
        {
          "board": "cost",
          "derive": "S = 5(g − 2)² + 5",
          "why": "五倍的完全平方已經用掉常數二十，還剩五。倍率是二時最低。",
          "uses": [
            "S",
            "g",
            "²"
          ],
          "clip": "27155585af9be8506495"
        },
        {
          "say": "二點七五倍，代價約七點八一。轉到二倍，只剩五。",
          "clip": "650d7adc3ecd611e944a"
        },
        {
          "say": "再看看多出來的那一項。倍率離開二，每多一格，藍點就右移一、上移二。",
          "clip": "276ac9d3ea02375f3abc"
        },
        {
          "say": "這一格走的距離平方，正好是一加四。這就是括號前面那個五。",
          "clip": "ce9b2ae05106ff782eef"
        },
        {
          "insight": "圖上的垂足，就是代價曲線的谷底。",
          "clip": "dd2447ddf48ab5743a8b"
        }
      ]
    },
    {
      "id": "limits",
      "title": "哪把尺才公平",
      "source": "nist",
      "steps": [
        {
          "board": "compare",
          "say": "拿它校正放大器。倍率二，第二次會預測四伏，比讀數多一伏。",
          "role": "use",
          "clip": "8f89c1a19dd48fdcba02"
        },
        {
          "think": "如果規格要求每一筆都差不到半伏，這顆旋鈕救得回來嗎？",
          "name": "能否交貨",
          "hints": [
            "先只管第一筆，寫出倍率的下限。",
            "再把第二筆容許的最高輸出除以二。"
          ],
          "clip": "86e8e66cd704a1d86e52"
        },
        {
          "say": "第一筆要超過三點五倍。第二筆卻得低於一點七五倍。沒有交集。",
          "role": "limit",
          "clip": "20059ec112cfe588fe54"
        },
        {
          "say": "這次把輸入當成準的。要是連標準砝碼的力都帶著不確定性呢？",
          "clip": "65c7f37caba050c5fab5"
        },
        {
          "say": "美國標準與技術研究院在力計校正研究裡，就比較過兩側都有誤差的模型。",
          "clip": "b4c17493624b1007af2d"
        },
        {
          "say": "看一個新例子。研究團隊用奈米粒子的大小解釋光強，可是粒徑本身也量不準。",
          "role": "research",
          "source": "nano",
          "clip": "42cdf3cf9bd88b3f95d5"
        },
        {
          "say": "他們要修正的是，輸入稍微量偏，算出的關係也會跟著偏。",
          "source": "nano",
          "clip": "30ebd37126cdc8ce648a"
        },
        {
          "say": "模型換了，距離也得重新定義。先問哪個量會量錯，再拿尺。",
          "clip": "e12e9f57005c5e89ab89"
        }
      ]
    },
    {
      "id": "transfer",
      "title": "換個系統試一次",
      "source": "weight",
      "steps": [
        {
          "board": "mix",
          "think": "左右聲道每格增加二和一，目標是一和三。從零出發，轉幾格最近？",
          "name": "雙聲道",
          "role": "transfer",
          "hints": [
            "方向變了。這次是右二、上一。",
            "先算目標跟方向的內積，再除以方向的長度平方。"
          ],
          "back": "solve",
          "clip": "dee7b9e434c3679727bd"
        },
        {
          "derive": "g = (2 × 1 + 1 × 3) ÷ 5 = 1",
          "why": "轉一格。還差左邊負一，右邊正二。乘回方向，兩邊正好抵消。",
          "uses": [
            "g",
            "·",
            "÷"
          ],
          "clip": "f29df135201a380d0832"
        },
        {
          "say": "假如右聲道比較要緊，右邊的差就得算重些。那已經換了一把尺。",
          "clip": "a83920b2085b4c623897"
        }
      ]
    },
    {
      "id": "rebuild",
      "title": "只留兩筆數字",
      "source": "lab",
      "steps": [
        {
          "board": "blank",
          "think": "換張白紙。畫出能走的方向，從頭算出倍率。最後用另一條路查一次。",
          "role": "recall",
          "name": "重建倍率",
          "hints": [
            "橫軸和縱軸各放一次預測。",
            "誤差在能走的方向上，不該再有影子。"
          ],
          "back": "shadow",
          "clip": "790d5721255170fd9391"
        },
        {
          "board": "right",
          "say": "右一、上二，跟右二、下一垂直。倍率是二。再用配平方查最低點。",
          "clip": "932861a41e1dad3d7a3a"
        },
        {
          "board": "blank",
          "think": "大一同學說，誤差還在，怎麼就不調了？不用術語，講給他聽。",
          "role": "teach",
          "name": "講給新生",
          "hints": [
            "拿筆當成唯一能走的路。你的手指能往哪裡挪？"
          ],
          "back": "conflict",
          "clip": "8fbde7f103d1ccadcb9b"
        },
        {
          "board": "right",
          "say": "旋鈕只能讓我沿著這條路走。剩下的路正好橫著，再走只會更遠。",
          "pause": 2,
          "clip": "197d617819724fdcb00b"
        }
      ]
    }
  ],
  "next_day": {
    "prompt": "機械手臂每走一單位，向右三公分、向上一公分。從原點出發，要盡量接近右二、上四的目標。能倒退，也能走小數步。若控制器每次最多只走零點八單位，單次指令該下多少？請保留推理與檢查。",
    "change": "把無限制的量測校正換成有行程上限的控制決策，最佳點可能不在垂足。",
    "start": "從允許的路徑 (3g,g) 或距離平方 (2−3g)²+(4−g)² 開始，指出 g 的上限。",
    "reason": "展開成 10(g−1)²+10，或以投影得到無限制時 g=1。可行區間到 0.8 為止，最近的是 0.8。",
    "check": "終點 (2.4,0.8)，距離平方 10.4。往回退只會離理想的 1 更遠。受限時餘差未必垂直。"
  },
  "recorded": true
};
startLesson(LESSON);
