#!/usr/bin/env python3
"""python3 tools/goals.py <課程>：量 GOALS.md 裡可以自動量的項目（講義式頁面）"""
import sys,re,pathlib
d=pathlib.Path(__file__).resolve().parent.parent/'lessons'/sys.argv[1];h=(d/'index.html').read_text('utf8');j=(d/'page.js').read_text('utf8')
eq=re.findall(r'<div class="eq"([^>]*)>',h);core=re.search(r'data-core="(\w+)"',h)[1];hit=len(re.findall(f'data-from="{core}"',h));src=[(re.search(r'data-from="(\w+)"',e) or [0,None])[1] for e in eq]
fig=re.findall(r'<figure([^>]*)>(.*?)</figure>',h,re.S);act=[a for a,b in fig if re.search(r'id="k\d',b)];out=[a for a in act if re.search(r'data-out="[^"]{8,}"',a)]
body=re.sub(r'<head>.*?</head>|<[^>]+>','',h,flags=re.S);n=len(re.findall(r'[\u4e00-\u9fff]',body))
sec=re.findall(r'<section([^>]*)>',h);qs=len(re.findall(r'^\[\'',j[j.index('const Q=['):],re.M))
R=[('核心圖推出的結果',hit,hit>=5),('沒有標明來源的公式',src.count(None),src.count(None)==0),('互動圖有登記要淘汰的想法',f'{len(out)}/{len(act)}',len(out)==len(act)),('互動圖張數',len(act),len(act)<=4),('要動筆的題數',qs,qs>=4),('聲音元件',len(re.findall('<audio|AudioContext|speechSynthesis',h+j)),not re.search('<audio|AudioContext|speechSynthesis',h+j)),('主文中文字數',n,n<=4000),('沒有註明頁碼的段落',sum('data-src' not in s for s in sec),all('data-src' in s for s in sec))]
for t,v,ok in R: print('達標  ' if ok else '未達標',t,v)
sys.exit(not all(r[2] for r in R))
