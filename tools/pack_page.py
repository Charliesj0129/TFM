#!/usr/bin/env python3
"""python3 tools/pack_page.py <課程> <輸出資料夾>：把字型併進 CSS，方便上傳到檔案數有限的地方"""
import sys,re,base64,pathlib,shutil
s=pathlib.Path(__file__).resolve().parent.parent/'site'/sys.argv[1];o=pathlib.Path(sys.argv[2]);(o/'katex').mkdir(parents=True,exist_ok=True)
for f in('index.html','page.css','lib.js','page.js','katex/katex.min.js'):shutil.copy2(s/f,o/f)
c=(s/'katex/katex.min.css').read_text();(o/'katex/katex.min.css').write_text(re.sub(r'src:url\(fonts/([\w-]+)\.woff2\)[^;}]*',lambda m:"src:url(data:font/woff2;base64,"+base64.b64encode((s/'katex/fonts'/(m[1]+'.woff2')).read_bytes()).decode()+") format('woff2')",c))
