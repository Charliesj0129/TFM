#!/usr/bin/env python3
"""python tools/build.py <課程> → site/<課程>/，可直接放上任何靜態網站空間"""
import sys,json,shutil,html
from common import *
from check import check
lid=sys.argv[1];pg=ROOT/'lessons'/lid/'index.html'
if pg.exists(): # 講義式頁面：引擎只提供版面與 KaTeX
    out=ROOT/'site'/lid;shutil.copytree(pg.parent,out,dirs_exist_ok=True);kind='film' if (pg.parent/'script.js').exists() else 'page';[shutil.copy2(f,out) for f in (ROOT/'engine'/kind).iterdir()];kind=='page' and shutil.copytree(ROOT/'engine/katex',out/'katex',dirs_exist_ok=True);print(f'完成 site/{lid}/');sys.exit()
d,lines=load(lid);E,_,_=check(d)
if E and '--draft' not in sys.argv: raise SystemExit('結構檢查沒過，先跑 tools/check.py。要看草稿請加 --draft')
src=ROOT/'lessons'/lid;out=ROOT/'site'/lid;shutil.copytree(ROOT/'engine',out,dirs_exist_ok=True,ignore=shutil.ignore_patterns('page','film'));(out/'audio').mkdir(exist_ok=True)
have={f.stem for f in (src/'audio').glob('*.mp3')};want={l['a'] for l in lines}
for f in (out/'audio').glob('*.mp3'):
    if f.stem not in want: f.unlink()
for a in want&have: shutil.copy2(src/'audio'/(a+'.mp3'),out/'audio')
def clean(o):
    if isinstance(o,dict): return {k:clean(v) for k,v in o.items() if k!='_voice' and not(k=='a' and v not in have)}
    return [clean(x) for x in o] if isinstance(o,list) else o
(out/'lesson.js').write_text('const LESSON='+json.dumps(clean(d),ensure_ascii=False,indent=1)+';\n','utf8')
shutil.copy2(src/'scene.js',out)
p=out/'index.html';p.write_text(p.read_text('utf8').replace('__TITLE__',html.escape(d['title'])).replace('__ABOUT__',html.escape(d['about'])),'utf8')
print(f'完成 site/{lid}/',f'，有 {len(want-have)} 句沒有錄音，會改用裝置語音' if want-have else '，旁白齊全')
