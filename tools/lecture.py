#!/usr/bin/env python3
"""講演模式：一份稿子，出講義，也出影片。

python3 tools/lecture.py page gate-line            講義 → site/gate-line/index.html
python3 tools/lecture.py check gate-line           只檢查寫法和圖
python3 tools/lecture.py film gate-line            影片的分鏡 → work/gate-line/film.json
--extra 檔案   接上不進 git 的內容（考題、作業、課本習題）
--out 檔案     成品寫到別的地方

稿子的寫法見 docs/lecture.md。"""
import argparse,glob,hashlib,html as H_,json,os,re,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
ENG=ROOT/'engine'/'lecture'
NAMES='費曼 施敏 胡正明 Lundstrom Datta 朗道 Feynman Landau'.split()
MARK=r'@\{([^}]*)\}'

def figures(lid):
    """跑圖檔，回傳 {代號: svg}"""
    g={};exec(compile((ENG/'figlib.py').read_text('utf8'),'figlib.py','exec'),g)
    for f in sorted(glob.glob(str(ROOT/'lessons'/lid/'figures'/'*.py'))):exec(compile(Path(f).read_text('utf8'),f,'exec'),g)
    return g['F']

def source(lid,extra=None):
    """公開的稿子照檔名接起來。extra 插在說明（99）前面。"""
    fs=sorted((ROOT/'lessons'/lid/'text').glob('*.txt'));a=[f.read_text('utf8') for f in fs if f.stem<'99'];z=[f.read_text('utf8') for f in fs if f.stem>='99']
    return '\n'.join(a+[Path(e).read_text('utf8') for e in extra or []]+z)

def numbers(t):
    figs=re.findall(r'\[\[(\w+)\|',t);eqs=re.findall(r'\$\$\[(\w+)\]',t)
    fno={k:i+1 for i,k in enumerate(figs)};eno={k:i+1 for i,k in enumerate(eqs)}
    return figs,eqs,fno,eno

def check(t,F):
    """寫法的規矩。回傳問題清單，空的才算過。"""
    bad=[];figs,eqs,fno,eno=numbers(t)
    if len(set(figs))<len(figs):bad.append('同一張圖放了兩次')
    if len(set(eqs))<len(eqs):bad.append('式子代號重複')
    if set(figs)&set(eqs):bad.append(f'圖和式子同名：{set(figs)&set(eqs)}')
    for k in figs:
        if k not in F:bad.append(f'沒有這張圖：{k}')
    for k in re.findall(r'(?<!@)\{(\w+)\}',re.sub(r'\$\$.+?\$\$|\$.+?\$',' ',t,flags=re.S)):
        if k not in fno and k not in eno:bad.append(f'指到不存在的圖或式子：{k}')
    for m in re.findall(MARK,t):
        k=m.split()[0]
        if k in('-','title'):continue
        if k.startswith('='):
            if k[1:] not in eno:bad.append(f'分鏡叫不到這一式：{k}')
        elif k not in F:bad.append(f'分鏡叫不到這張圖：{k}')
    main=re.sub(r'<div class="exam">.*?</div>','',t,flags=re.S)
    if re.search(r'<[uo]l|<li|<table',main):bad.append('正文不條列、不放表格')
    for n in NAMES:
        if n in t or any(n in v for v in F.values()):bad.append(f'正文或圖裡出現人名：{n}，看法要直接寫進句子')
    tx=re.sub(r'<[^>]+>','',t)
    if re.search('——|—|–',tx):bad.append('不用破折號')
    for s in re.findall(r'<section id="(s\d+)" class="sec">(.*?)</section>',t,re.S):
        if s[0]<='s9' and len(s[0])==2:
            last=re.sub(r'<[^>]+>|\$.*?\$','',re.findall(r'<p>(.*?)</p>',s[1],re.S)[-1])
            if not re.search('？|下一節|就輪到|可以把|會往下掉',last):bad.append(f'{s[0]} 的最後沒有留下一個問題')
    return bad

def mathsvg(ms):
    with tempfile.TemporaryDirectory() as d:
        a,b=d+'/i.json',d+'/o.json';json.dump(ms,open(a,'w'))
        r=subprocess.run(['node',str(ENG/'tex.js'),a,b],capture_output=True,text=True)
        if r.returncode:raise SystemExit('MathJax 跑不起來，先裝 mathjax-full：\n'+r.stderr[-600:])
        if r.stdout.strip()!='0':raise SystemExit(f'有 {r.stdout.strip()} 條數學式寫錯')
        return json.load(open(b))
def clean(s):return re.sub(r' data-[\w-]+="[^"]*"','',s)

def parts(b):
    """把一條長式子在箭頭和逗號處拆開，窄螢幕可以換行"""
    if 'aligned' in b or 'cases' in b:return [b]
    pr=re.split(r'(,\\q?quad|\\quad(?=\\Rightarrow))',b);ps=[pr[0]]
    for i in range(1,len(pr),2):
        if pr[i].startswith(','):ps[-1]+=','
        ps.append(pr[i+1])
    return ps

def page(lid,extra,out):
    F=figures(lid);t=source(lid,extra);bad=check(t,F)
    if bad:raise SystemExit('\n'.join(bad))
    figs,eqs,fno,eno=numbers(t)
    t=re.sub(MARK,'',t);t=re.sub(r'^%%.*\n?','',t,flags=re.M)
    t=re.sub(r'\$\$.+?\$\$|\$[^$]+\$',lambda m:m.group(0).replace('<','&lt;').replace('>','&gt;'),t,flags=re.S)
    long=[]
    def cnt(m):
        s=re.sub(r'\$.*?\$','',m.group(1));s=re.sub('<.*?>|（圖.*?）','',s);n=len(re.findall('[一-鿿]',s))
        if n>100:long.append((n,s[:20]))
        return f'<p class="a">{m.group(1)}<span class="cnt">（{n} 字）</span></p>'
    t=re.sub(r'<p class="a">(.*?)</p>',cnt,t,flags=re.S)
    if long:raise SystemExit(f'答案超過 100 字：{long}')
    ms=[]
    def q(s,d):ms.append((H_.unescape(s).strip(),d));return f'\x00{len(ms)-1}\x01'
    def disp(m):
        k,b=m.group(1),m.group(2);ps=parts(b);e=q(b,True) if len(ps)==1 and('aligned' in b or 'cases' in b) else ''.join('<span class="pt">'+q(x,True)+'</span>' for x in ps)
        return '<div class="eqd"'+(f' id="e-{k}"' if k else '')+f'><div>{e}</div>'+(f'<span class="no">({eno[k]})</span>' if k else '')+'</div>'
    t=re.sub(r'\$\$(?:\[(\w+)\])?(.+?)\$\$',disp,t,flags=re.S);t=re.sub(r'\$(.+?)\$',lambda m:q(m.group(1),False),t,flags=re.S)
    t=re.sub(r'\{(\w+)\}',lambda m:f'<a class="rf" href="#e-{m[1]}">式 ({eno[m[1]]})</a>' if m[1] in eno else f'<a class="rf" href="#f-{m[1]}">圖 {fno[m[1]]}</a>',t)
    t=re.sub(r'\[\[(\w+)\|(.*?)\]\]',lambda m:f'<figure id="f-{m[1]}">{F[m[1]]}<figcaption><b>圖 {fno[m[1]]}</b>　{m[2]}</figcaption></figure>',t,flags=re.S)
    t=re.sub(r'([\u4e00-\u9fff])(<a class="rf")',r'\1 \2',t);t=re.sub(r'(</a>)([\u4e00-\u9fff])',r'\1 \2',t)
    O=mathsvg(ms)
    def put(m):
        i=int(m[1]);s=clean(O[i].replace('role="img" focusable="false"',f'role="img" aria-label="{H_.escape(ms[i][0],quote=True)}"',1))
        s=re.sub(r'<svg style="([^"]*)"([^>]*?) width="([\d.]+ex)" height="([\d.]+ex)"',lambda z:f'<svg style="{z[1]}width:{z[3]};'+('' if ms[i][1] else f'height:{z[4]};')+f'"{z[2]}',s,count=1)
        return s if ms[i][1] else f'<span class="im">{s}</span>'
    t=re.sub('\x00(\\d+)\x01',put,t);t=re.sub(r'(<span class="im">(?:(?!</span>).)*</span>)([，。、；：）])',r'<span class="nb">\1\2</span>',t,flags=re.S)
    info=json.loads((ROOT/'lessons'/lid/'lesson.json').read_text('utf8'))
    h=f'''<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{info['title']}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;700&family=STIX+Two+Text:ital@0;1&display=swap">
<style>{(ENG/'page.css').read_text('utf8')}</style></head><body><article>{t}</article></body></html>'''
    out=Path(out or ROOT/'site'/lid/'index.html');out.parent.mkdir(parents=True,exist_ok=True);out.write_text(h,'utf8')
    print(f'{out}　{len(figs)} 張圖　{len(eqs)} 條式子　{len(h)//1024} KB')

# ---------- 影片 ----------
sys.path.insert(0,str(ROOT/'tools'))
def chunks(p):
    """一段拆成一句一句。太長的在逗號切開。保留句首的分鏡記號。p 是還沒轉換的 HTML。"""
    hold=[]
    def keep(m):hold.append(m.group(0));return chr(0xE000+len(hold)-1)
    s=re.sub(MARK+r'|\$.+?\$|\{\w+\}|<[^>]+>',keep,p,flags=re.S).replace('\n','')
    back=lambda x:re.sub('[\ue000-\uf8ff]',lambda m:hold[ord(m.group(0))-0xE000],x)
    size=lambda x:len(re.sub('[\ue000-\uf8ff]',lambda m:'字字字' if hold[ord(m.group(0))-0xE000][0] in'${' else '',x))
    out=[]
    for a in re.findall(r'(?:「[^」]*」|[^。？！；])+[。？！；]?',s):
        c=[]
        for z in re.findall(r'[^，：]+[，：]?',a):
            if c and size(c[-1]+z)<=30:c[-1]+=z
            else:c.append(z)
        if len(c)>1 and size(c[-1])<7:
            l=c.pop();c[-1]+=l
        out+=[back(x) for x in c]
    # 粗體跨句時各自補齊
    op=False;res=[]
    for x in out:
        y=('<b>' if op else '')+x
        op=y.count('<b>')>y.count('</b>')
        res.append(y+('</b>' if op else ''))
    return [x for x in res if re.sub(MARK+'|<[^>]+>','',x).strip()]

# 留白照 docs/voice.md：一句 0.6 秒，換一步 1 秒，問句 1.25 秒。影片不能停著等，考題後面留 2.5 秒，和試聽檔一樣。
PAUSE=dict(breath=.2,say=.6,turn=1.,ask=1.25,think=2.5)
def film(lid,extra,out):
    from lecture_say import load,say
    rd=load(ROOT/'lessons'/lid/'read.json');rd['hit']=set()
    for e in extra or []:
        p=Path(e).with_suffix('.read.json')
        if p.exists():
            for k,v in load(p).items():rd[k].update(v)
    F=figures(lid);t=source(lid,extra);bad=check(t,F)
    if bad:raise SystemExit('\n'.join(bad))
    figs,eqs,fno,eno=numbers(t);ms=[];idx={};intro=json.loads((ROOT/'lessons'/lid/'lesson.json').read_text('utf8'))
    def q(s,d):
        s=H_.unescape(s).strip()
        if (s,d) not in idx:idx[s,d]=len(ms);ms.append((s,d))
        return f'\x00{idx[s,d]}\x01'
    names=intro.get('names',{})
    def plain(x):
        """影片裡沒有圖號。指到圖的時候改念圖的名字。"""
        def f(m):
            if m[1] in eno:return m[0]
            if m[1] not in names:raise SystemExit(f'影片指到圖 {m[1]}，請在 lesson.json 的 names 給它一個念得出來的名字')
            return names[m[1]]
        return re.sub(r'(?<!@)\{(\w+)\}',lambda m:m[0] if m[0] not in y_ else f(m),x) if (y_:=re.findall(r'(?<!@)\{\w+\}',re.sub(r'\$.+?\$','',x,flags=re.S))) else x
    def show(x):
        x=re.sub(r'\$(.+?)\$',lambda m:q(m[1],False),x,flags=re.S)
        return re.sub(r'\{(\w+)\}',lambda m:(f'式 ({eno[m[1]]})' if m[1] in eno else f'圖 {fno[m[1]]}'),x)
    beats=[];eq={};chap=[];sec=None
    def cue(x):
        """抽出分鏡記號 → (乾淨的字, [記號])"""
        c=[]
        for m in re.findall(MARK,x):
            p=m.split();d=dict(k=p[0])
            for z in p[1:]:
                if z[0]=='o':d['ring']=[float(v) for v in z[1:].split(',')]
                else:d['box']=[float(v) for v in z.split(',')]
            c.append(d)
        return re.sub(MARK,'',x),c
    def add(kind,x='',gap=.3,**k):
        y,c=cue(x);y=plain(y);b=dict(kind=kind,sec=sec,cue=c,gap=gap,**k)
        if y:
            b['cap']=show(y);b['say']=say(y,eno,fno,rd)
            b['ref']=[r for r in re.findall(r'(?<!@)\{(\w+)\}',re.sub(r'\$.+?\$','',y)) if r in eno]
        beats.append(b)
    def para(x,kind='say',end=PAUSE['turn']):
        cs=chunks(x)
        for i,c in enumerate(cs):
            ask=re.search('？(</b>)?$',c);stop=re.search('[。！；](</b>)?$',c)
            add(kind,c,PAUSE['ask'] if ask else end if i==len(cs)-1 else PAUSE['say'] if stop else PAUSE['breath'])
    tok=re.compile(r'<h1>.*?</h1>|<h2><span>(?P<h>.*?)</span>(?P<hh>.*?)</h2>|<h3>(?P<h3>.*?)</h3>|<p class="lead">.*?</p>|<p class="n">.*?</p>|<p class="q">(?P<q>.*?)</p>|<p class="a">(?P<a>.*?)</p>|<p>(?P<p>.*?)</p>|^(?P<pre>(?:@\{[^}]*\})*)%% ?(?P<x>[^\n]*)$|\$\$(?:\[(?P<k>\w+)\])?(?P<e>.+?)\$\$|\[\[.*?\]\]',re.S|re.M)
    t=t.split('<footer>')[0]
    sec='開場';chap.append([0,'開場',intro['title']]);add('title',intro['title']+'。',1.2)
    for m in tok.finditer(t):
        g=m.groupdict()
        if g['h']:
            sec=g['h'];chap.append([len(beats),sec,g['hh']]);add('head',(sec+'，' if sec!='考卷' else '')+g['hh']+('' if g['hh'][-1] in'。？' else '。'),.9,title=g['hh'])
        elif g['h3']:chap.append([len(beats),'',g['h3']]);add('head',g['h3']+'。',.7,title=g['h3'])
        elif g['q']:add('q',g['q'],PAUSE['think'])
        elif g['a']:
            y=g['a'];k=len(beats);cs=chunks(re.sub(r'（圖[^）]*）','',y))
            for i,c in enumerate(cs):add('a',c,PAUSE['turn'] if i==len(cs)-1 else PAUSE['say'],part=i)
            for b in beats[k:]:b['full']=[show(plain(re.sub(MARK,'',c))) for c in cs]
        elif g['p']:para(g['p'])
        elif g['x']:para((g['pre'] or'')+g['x'])
        elif g['e']:
            k=g['k'] or f'x{len(eq)}';eq[k]=dict(no=eno.get(k),s=[q(x,True) for x in parts(g['e'])],n=len(g['e']));beats.append(dict(kind='eq',sec=sec,cue=[],eq=k,gap=min(3.6,1.5+len(g['e'])*.012)))
    O=[clean(x) for x in mathsvg(ms)]
    inl=lambda s:re.sub('\x00(\\d+)\x01',lambda m:O[int(m[1])],s)
    for b in beats:
        if 'cap' in b:b['cap']=inl(b['cap'])
        if 'full' in b:b['full']=[inl(x) for x in b['full']]
    for e in eq.values():e['s']=[inl(x) for x in e['s']]
    used={c['k'] for b in beats for c in b['cue']}
    d=dict(id=lid,title=intro['title'],chapters=chap,beats=beats,eq=eq,figs={k:v for k,v in F.items() if k in used})
    out=Path(out or ROOT/'work'/lid/'film.json');out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(d,ensure_ascii=False),'utf8')
    n=sum(len(re.findall('[一-鿿A-Za-z]',b.get('say',''))) for b in beats);un=[k for k in rd['lines'] if k not in rd['hit']]
    if un:raise SystemExit('read.json 有對不上的整句改寫：\n'+'\n'.join(un))
    print(f'{out}　{len(beats)} 格　旁白 {n} 字　沒用到的圖 {sorted(set(figs)-used)}')

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('do',choices=['page','check','film']);a.add_argument('id');a.add_argument('--extra',action='append');a.add_argument('--out');a=a.parse_args()
    if a.do=='check':
        r=check(source(a.id,a.extra),figures(a.id));print('\n'.join(r) or '寫法沒有問題');sys.exit(bool(r))
    (page if a.do=='page' else film)(a.id,a.extra,a.out)
