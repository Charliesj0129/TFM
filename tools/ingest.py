#!/usr/bin/env python3
"""python tools/ingest.py <檔案.pdf|.pptx|.docx|.md|.txt> [頁碼範圍，例如 3-12]
輸出 work/<名稱>/pages.md 與逐頁圖片，標出一定要看圖的頁。"""
import sys,pathlib,re
f=pathlib.Path(sys.argv[1]);out=pathlib.Path(__file__).resolve().parent.parent/'work'/re.sub(r'[^\w-]+','_',f.stem)[:60];out.mkdir(parents=True,exist_ok=True);P=[];look=[]
ext=f.suffix.lower()
if ext=='.pdf':
    import pymupdf as fitz
    d=fitz.open(f);a,b=(int(x) for x in (sys.argv[2].split('-')*2)[:2]) if len(sys.argv)>2 else (1,len(d))
    for i in range(a-1,min(b,len(d))):
        p=d[i];t=p.get_text().strip();p.get_pixmap(dpi=110).save(out/f'p{i+1:03}.png')
        if len(t)<80 or p.get_images() or len(p.get_drawings())>15 or '\ufffd' in t: look.append(i+1)
        P.append((i+1,t))
elif ext=='.pptx':
    from pptx import Presentation
    for i,s in enumerate(Presentation(str(f)).slides,1):
        t='\n'.join(x.text_frame.text for x in s.shapes if x.has_text_frame)
        if s.has_notes_slide: t+='\n[備忘稿] '+s.notes_slide.notes_text_frame.text
        n=0
        for x in s.shapes:
            if x.shape_type==13: n+=1;(out/f'p{i:03}_{n}.{x.image.ext}').write_bytes(x.image.blob)
        if n or len(t)<40: look.append(i)
        P.append((i,t))
elif ext=='.docx':
    import docx
    D=docx.Document(str(f));P=[(1,'\n'.join(p.text for p in D.paragraphs)+''.join('\n'+' | '.join(c.text for c in r.cells) for t in D.tables for r in t.rows))]
elif ext in('.md','.txt'): P=[(1,f.read_text('utf8'))]
else: raise SystemExit('支援 pdf、pptx、docx、md、txt。其他格式請先轉成 PDF。')
(out/'pages.md').write_text('\n\n'.join(f'## 第 {i} 頁\n\n{t or "（沒有文字，請看圖）"}' for i,t in P),'utf8')
print(f'{len(P)} 頁 → {out}');print('一定要看圖的頁：',', '.join(map(str,look)) or '無')
