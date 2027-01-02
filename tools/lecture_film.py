#!/usr/bin/env python3
"""把分鏡和旁白合成影片。

python3 tools/lecture_film.py gate-line --jobs 4          → work/gate-line/out/*.mp4
python3 tools/lecture_film.py gate-line --stills 30,120   只拍這幾句，用來檢查畫面"""
import argparse,functools,json,os,subprocess,sys,wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lecture_voice import CONFIG,code
SR=CONFIG['sample_rate']
ROOT=Path(__file__).resolve().parent.parent
@functools.lru_cache(None)
def read(f):
    """旁白 MP3 → 取樣"""
    return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',str(f),'-f','s16le','-ar',str(SR),'-ac','1','-'],capture_output=True,check=True).stdout,dtype='<i2')
def timeline(d,V,draft=False):
    """每一句的開始和長度。草稿模式用字數估。"""
    t=0.
    for b in d['beats']:
        pre=.55 if b['kind'] in('title','head') else .0;b['pre']=pre;s=b.get('say')
        if s:
            f=V/(code(s)+'.mp3');n=len(read(f))/SR if f.exists() else None
            if n is None:
                if not draft:raise SystemExit(f'還沒錄：{s}')
                n=len(s)/4.6
            if f.exists():b['aud']=f.name
        else:n=0
        b['t']=round(t,3);b['dur']=round(pre+n+b['gap'],3);t+=b['dur']
    d['total']=round(t,3);return d
def parts(d):
    c=[x for x in d['chapters'] if x[1]];return [(a[0],(c[i+1][0] if i+1<len(c) else len(d['beats'])),a[1],a[2]) for i,a in enumerate(c)]
def sound(d,V,a,z,out):
    B=d['beats'];t0=B[a]['t'];y=np.zeros(int((B[z-1]['t']+B[z-1]['dur']-t0)*SR)+SR//20,dtype=np.float32)
    for b in B[a:z]:
        if 'aud' in b:x=read(V/b['aud']).astype(np.float32);i=int((b['t']+b['pre']-t0)*SR);y[i:i+len(x)]+=x[:len(y)-i]
    w=wave.open(str(out),'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(np.clip(y,-32767,32767).astype('<i2').tobytes());w.close()
clock=lambda s:f'{int(s)//3600}:{int(s)//60%60:02d}:{int(s)%60:02d}' if s>=3600 else f'{int(s)//60}:{int(s)%60:02d}'
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('id');a.add_argument('--jobs',type=int,default=os.cpu_count());a.add_argument('--fps',type=int,default=20);a.add_argument('--stills');a.add_argument('--only',type=int,action='append',help='只拍第幾段，從 0 算');a.add_argument('--draft',action='store_true',help='還沒錄的句子先留白');a=a.parse_args()
    W=ROOT/'work'/a.id;V=W/'voice';O=W/'out';O.mkdir(parents=True,exist_ok=True)
    with ThreadPoolExecutor() as x:list(x.map(read,V.glob('*.mp3')))
    d=timeline(json.loads((W/'film.json').read_text('utf8')),V,bool(a.stills) or a.draft);d['subject']=json.loads((ROOT/'lessons'/a.id/'lesson.json').read_text('utf8')).get('subject','')
    T=W/'timed.json';T.write_text(json.dumps(d,ensure_ascii=False),'utf8');P=parts(d);sh=str(ROOT/'tools'/'shoot_lecture.js')
    if a.stills:
        S=[int(x) for x in a.stills.split(',')];(W/'stills').mkdir(exist_ok=True)
        def go(p):
            w=[x for x in S if p[0]<=x<p[1]]
            if w:subprocess.run(['node',sh,str(T),str(p[0]),str(max(w)+1),str(W/'stills')],env={**os.environ,'STILLS':','.join(map(str,w))},check=True)
        with ThreadPoolExecutor(a.jobs) as x:list(x.map(go,P))
        sys.exit()
    def go(j):
        p=P[j];w=O/f'{j:02d}.wav';sound(d,V,p[0],p[1],w);L=open(O/f'{j:02d}.log','w')
        subprocess.run(['node',sh,str(T),str(p[0]),str(p[1]),str(O/f'{j:02d}.part.mp4'),str(w),str(a.fps)],stdout=L,stderr=L,check=True);os.replace(O/f'{j:02d}.part.mp4',O/f'{j:02d}.mp4');print(j,p[2],p[3],flush=True)
    L=lambda j:d['beats'][P[j][1]-1]['t']-d['beats'][P[j][0]]['t'];todo=a.only or sorted(range(len(P)),key=L,reverse=True)
    with ThreadPoolExecutor(a.jobs) as x:list(x.map(go,todo))
    if not all((O/f'{j:02d}.mp4').exists() for j in range(len(P))):sys.exit()
    (O/'list.txt').write_text(''.join(f"file '{j:02d}.mp4'\n" for j in range(len(P))))
    m=';FFMETADATA1\n'+f"title={d['title']}\n";rows=[]
    for c,n in zip(d['chapters'],d['chapters'][1:]+[None]):
        s=d['beats'][c[0]]['t'];e=d['beats'][n[0]]['t'] if n else d['total'];t=(c[1]+'　' if c[1] else '')+c[2];m+=f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(s*1000)}\nEND={int(e*1000)}\ntitle={t}\n';rows.append([round(s,1),t])
    (O/'meta.txt').write_text(m,'utf8');(O/'chapters.json').write_text(json.dumps(rows,ensure_ascii=False),'utf8')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',str(O/'list.txt'),'-i',str(O/'meta.txt'),'-map_metadata','1','-map_chapters','1','-c','copy','-movflags','+faststart',str(O/'full.mp4')],check=True)
    print('全長',clock(d['total']),O/'full.mp4',f"{(O/'full.mp4').stat().st_size/1e6:.0f} MB")
