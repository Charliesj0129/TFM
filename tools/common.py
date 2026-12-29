import yaml,hashlib,pathlib,re
ROOT=pathlib.Path(__file__).resolve().parent.parent
KINDS=['say','predict','reveal','do','mate','call','feel','listen','eq','open','again']
VOICE={'teacher':75}          # Kokoro v1.1-zh 的聲線編號；同學的在 lesson.yaml 的 mates 設定
SPEED=1.0
def clip(o,voice):
    """旁白檔名由聲線和唸法決定，所以改一句只會重錄那一句。"""
    o['a']=hashlib.sha1(f"{voice}|{SPEED}|{o.get('v') or plain(o['t'])}".encode()).hexdigest()[:10]
    o['_voice']=voice;return o
def plain(t): return re.sub(r'\$[^$]*\$','',t)
def load(lid):
    """讀 lesson.yaml，整理成引擎用的格式；回傳 (課程, 所有要錄的句子)。"""
    d=yaml.safe_load((ROOT/'lessons'/lid/'lesson.yaml').read_text('utf8'));lines=[];T=VOICE['teacher']
    mates={m['name']:m['voice'] for m in d.get('mates',[])}
    def reg(o,v=T): lines.append(clip(o,v));return o
    def norm(s):
        k=next((k for k in KINDS if k in s and not(k=='say' and 'eq' in s)),None)
        if not k: raise SystemExit(f'不認得的步驟：{s}')
        s['kind']=k
        s['t']=s.pop('say') if k=='eq' else s.pop(k) if k!='say' else s.pop('say')
        if k!='feel': reg(s,mates.get(s.get('who'),T))
        for f in('done','after','none','model'):
            if f in s: s[f]=reg({'t':s[f]})
        if k=='feel': s['lines']=[norm(x) for x in s['lines']]
        for o in s.get('opts',[]) if k in('call','listen') else []:
            o['t']=str(o['t']);x=clip({'t':o['re']},T);o['a']=x['a'];lines.append(x)
        if k=='predict': s['opts']=[{'t':str(o)} for o in s['opts']]
        return s
    for b in d['beats']: b['steps']=[norm(s) for s in b['steps']]
    d['seats']={}
    for n in range(1,13): d['seats'][n]=reg({'t':f'{n}號','v':'一二三四五六七八九十'[n-1:n]+'號同學。' if n<11 else '十'+'一二'[n-11]+'號同學。'})['a']
    return d,lines
