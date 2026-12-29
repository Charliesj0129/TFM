#!/usr/bin/env python3
"""python tools/pack.py <課程> <輸出資料夾>：把旁白和字型併進少數幾個檔案，方便上傳到檔案數有限的地方"""
import sys,re,base64,json,shutil
from common import *
s=ROOT/'site'/sys.argv[1];o=pathlib.Path(sys.argv[2]);(o/'katex').mkdir(parents=True,exist_ok=True)
b=lambda f:base64.b64encode(f.read_bytes()).decode()
for f in('style.css','engine.js','sound.js','scene.js','lesson.js','katex/katex.min.js'): shutil.copy2(s/f,o/f)
(o/'audio.js').write_text('const AUDIO_='+json.dumps({f.stem:b(f) for f in sorted((s/'audio').glob('*.mp3'))})+';window.AUDIO=AUDIO_;')
c=(s/'katex/katex.min.css').read_text();c=re.sub(r'src:url\(fonts/([\w-]+)\.woff2\)[^;}]*',lambda m:f"src:url(data:font/woff2;base64,{b(s/'katex/fonts'/(m[1]+'.woff2'))}) format('woff2')",c);(o/'katex/katex.min.css').write_text(c)
h=(s/'index.html').read_text('utf8');(o/'index.html').write_text(h.replace('<script src="sound.js">','<script src="audio.js"></script><script src="sound.js">'),'utf8')
print('完成',o,f'{sum(f.stat().st_size for f in o.rglob("*") if f.is_file())/1e6:.1f} MB')
