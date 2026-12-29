#!/usr/bin/env python3
"""錄旁白：python tools/voice.py <課程> [--all]
模型離線執行。第一次要先 tools/setup_voice.sh。新錄的句子會用語音辨識聽寫回來，列出可能唸錯的。--all 把舊的也重驗一次。"""
import sys,os,re,subprocess,difflib,json
from concurrent.futures import ThreadPoolExecutor
import numpy as np,opencc,sherpa_onnx as so
from common import *
lid=sys.argv[1];d,lines=load(lid);out=ROOT/'lessons'/lid/'audio';out.mkdir(exist_ok=True)
M=pathlib.Path(os.environ.get('SF_MODELS',ROOT/'models'));K=str(next(M.glob('kokoro-multi-lang-v1_1')))+'/'
todo={l['a']:l for l in lines if '--all' in sys.argv or not (out/(l['a']+'.mp3')).exists()}
cc=opencc.OpenCC('tw2s');W=max(1,(os.cpu_count() or 2)//2)
def tts():
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=K+'model.onnx',voices=K+'voices.bin',tokens=K+'tokens.txt',data_dir=K+'espeak-ng-data',dict_dir=K+'dict',lexicon=K+'lexicon-us-en.txt,'+K+'lexicon-zh.txt'),num_threads=2),rule_fsts=K+'number-zh.fst'))
def asr():
    A=str(next(M.glob('sherpa-onnx-sense-voice*')))+'/';return so.OfflineRecognizer.from_sense_voice(model=A+'model.int8.onnx',tokens=A+'tokens.txt',language='zh',use_itn=False,num_threads=2)
def pinyin(s):
    from pypinyin import lazy_pinyin;return lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',s))
def work(part):
    t=tts();r=asr();res=[]
    for l in part:
        f=out/(l['a']+'.mp3');x=cc.convert(l.get('v') or plain(l['t']))
        if not f.exists():
            a=t.generate(x,sid=l['_voice'],speed=SPEED);w=np.array(a.samples,dtype=np.float32);w=w/max(.05,np.abs(w).max())*.85
            subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(a.sample_rate),'-ac','1','-i','-','-af','loudnorm=I=-17:TP=-1.5','-ar','24000','-b:a','56k',str(f)],input=w.tobytes(),check=True)
        if r:
            w=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',str(f),'-f','f32le','-ar','16000','-ac','1','-'],capture_output=True,check=True).stdout,dtype=np.float32)
            s=r.create_stream();s.accept_waveform(16000,w);r.decode_stream(s);h=s.result.text
            res.append((difflib.SequenceMatcher(None,pinyin(x),pinyin(h)).ratio(),x,h,len(w)/16000))
    return res
L=list(todo.values())
with ThreadPoolExecutor(W) as p: R=sum(p.map(work,[L[i::W] for i in range(W)]),[])
keep={l['a'] for l in lines};old=[f for f in out.glob('*.mp3') if f.stem not in keep]
print(f'{len(L)} 句處理完，共 {len(keep)} 句。'+(f'有 {len(old)} 個舊檔沒用到。' if old else ''))
if R:
    print(f'總長 {sum(x[3] for x in R)/60:.1f} 分鐘，拼音相符平均 {sum(x[0] for x in R)/len(R):.3f}')
    for q,x,h,_ in sorted(R):
        if q<.93: print(f'  請聽聽看 {q:.2f}\n    應該是 {x}\n    聽起來 {h}')
