#!/usr/bin/env python3
"""把分鏡的旁白錄成音檔。只用 CPU，不連網，不送任何內容出去。

python3 tools/lecture_voice.py gate-line [--jobs 4]
模型放 models/vits-melo-tts-zh_en（或 SF_MODELS 指定的目錄），取得方式見 docs/lecture.md。
錄過的句子照內容存檔，改一句只重錄一句。"""
import argparse,hashlib,json,os,re,sys,wave
from pathlib import Path
import numpy as np
from opencc import OpenCC
from pypinyin import lazy_pinyin,pinyin,Style,load_phrases_dict,load_single_dict
ROOT=Path(__file__).resolve().parent.parent
M=Path(os.environ.get('SF_MODELS',ROOT/'models'))/'vits-melo-tts-zh_en'
SR=44100;SLOW=1.1;cc=OpenCC('tw2s')
TOK={};EN={};PY={}
def prepare():
    """讀字典。單字音節 → 音素的對照表從模型自己的字典反推。"""
    TOK.update({l.split()[0]:int(l.split()[1]) for l in open(M/'tokens.txt',encoding='utf8') if l.strip()});n={}
    for l in open(M/'lexicon.txt',encoding='utf8'):
        p=l.split();w=p[0];k=(len(p)-1)//2
        if re.fullmatch(r"[a-z'-]+",w):EN[w]=(p[1:1+k],[int(x) for x in p[1+k:]])
        elif len(w)==1 and '\u4e00'<=w<='\u9fff':
            for x in pinyin(w,style=Style.TONE3,heteronym=True,neutral_tone_with_five=True)[0]:
                m=re.match(r'([a-zü]+)(\d)',x)
                if m and m[2]==p[1+k]:d=n.setdefault(m[1].replace('ü','v'),{});q=' '.join(p[1:1+k]);d[q]=d.get(q,0)+1
    PY.update({k:max(v,key=v.get).split() for k,v in n.items()})
    for w,a,t in WORDS:EN[w]=(a.split(),t)
# 模型字典裡沒有、或念法要固定的英文
WORDS=[('phi','f ay',[7,9]),('mu','m y uw',[7,7,9]),('rho','r ow',[7,9]),('chi','k ay',[7,9]),('sat','s ae t',[7,9,7]),('mos','m ao s',[7,9,7]),('mosfet','m ao s f eh t',[7,9,7,7,8,7]),('fet','f eh t',[7,9,7]),('cmos','s iy m ao s',[7,9,7,8,7]),('hemt','hh eh m t',[7,9,7,7]),('dep','d eh p',[7,9,7]),('inv','ih n v',[9,7,7]),('debye','d ah b ay',[7,7,7,9]),('poisson','p w ao s ao n',[7,7,8,7,9,7])]
SPLIT={'finfet':'fin fet','jfet':'j fet','mesfet':'mes fet','tfet':'t fet','mes':'m e s'}
def ph(d):load_phrases_dict({k:[[x] for x in v.split()] for k,v in d.items()})
# 半導體用詞和台灣讀音
ph({'电子':'diàn zǐ','离子':'lí zǐ','载子':'zài zǐ','热载子':'rè zài zǐ','多数载子':'duō shù zài zǐ','少数载子':'shǎo shù zài zǐ','因子':'yīn zǐ','原子':'yuán zǐ','量子':'liàng zǐ','分子':'fēn zǐ','施体':'shī tǐ','汲极':'jí jí','闸极':'zhá jí','源极':'yuán jí','基极':'jī jí','射极':'shè jí','集极':'jí jí','浮闸':'fú zhá','调变':'tiáo biàn','调整':'tiáo zhěng','调':'tiáo','掺杂':'chān zá','掺':'chān','掺质':'chān zhí','夹止':'jiá zhǐ','夹止区':'jiá zhǐ qū','夹止点':'jiá zhǐ diǎn','夹':'jiá','通道长度':'tōng dào cháng dù','长通道':'cháng tōng dào','很长':'hěn cháng','功函数差':'gōng hán shù chā','差':'chā','处处':'chù chù','处于':'chǔ yú','扩散':'kuò sàn','散射':'sàn shè','一重':'yì chóng','重新':'chóng xīn','重掺杂':'zhòng chān zá','复合':'fù hé','累积':'lěi jī','得到':'dé dào','多长':'duō cháng','长得':'zhǎng dé','记得':'jì de','觉得':'jué de','撑得住':'chēng de zhù','管得动':'guǎn de dòng','管得住':'guǎn de zhù','关得住':'guān de zhù','爬得上':'pá de shàng','翻得过':'fān de guò','推得动':'tuī de dòng','跟得上':'gēn de shàng','看得见':'kàn de jiàn','量得到':'liáng de dào','算得出来':'suàn de chū lái','答得出来':'dá de chū lái','答得出':'dá de chū','穿得过':'chuān de guò','量':'liàng','量电容':'liáng diàn róng','去量':'qù liáng','会量到':'huì liáng dào','量一条':'liáng yì tiáo','一阶':'yì jiē','几分之一':'jǐ fēn zhī yī','背对背':'bèi duì bèi','着':'zhe','接着':'jiē zhe','照着':'zhào zhe','贴着':'tiē zhe','还':'hái','还是':'hái shì','都':'dōu','曲线':'qū xiàn','弯曲':'wān qū','质量':'zhí liàng','好处':'hǎo chù','坏处':'huài chù','远处':'yuǎn chù','深处':'shēn chù','别处':'bié chù','每一处':'měi yí chù','到处':'dào chù','某一处':'mǒu yí chù','两处':'liǎng chù','处':'chù','空乏':'kōng fá','空乏区':'kōng fá qū','空穴':'kōng xuè','电洞':'diàn dòng','一点点':'yì diǎn diǎn','倒着':'dào zhe','倒过来':'dào guò lái','颠倒':'diān dǎo','为':'wéi','因为':'yīn wèi','为什么':'wèi shén me','称为':'chēng wéi','应该':'yīng gāi','反应':'fǎn yìng','效应':'xiào yìng','相应':'xiāng yìng','对应':'duì yìng','中':'zhōng','电中性':'diàn zhōng xìng','行得通':'xíng de tōng','一行':'yì háng','第一行':'dì yī háng','第二行':'dì èr háng','那一行':'nà yì háng','压降':'yā jiàng','氧化层':'yǎng huà céng','薄':'bó','做薄':'zuò bó','很薄':'hěn bó','薄膜':'bó mó','更薄':'gèng bó','变薄':'biàn bó','薄薄':'bó bó','太薄':'tài bó','相':'xiāng','似乎':'sì hū','佈植':'bù zhí','布植':'bù zhí','禁带':'jìn dài','只':'zhǐ','一只':'yì zhī','几只':'jǐ zhī','两只手':'liǎng zhī shǒu','第三只手':'dì sān zhī shǒu','只手':'zhī shǒu','撞击':'zhuàng jí','击穿':'jí chuān','发':'fā','率':'lǜ','强':'qiáng','勉强':'miǎn qiǎng','更':'gèng','更陡':'gèng dǒu','没':'méi','不了':'bù liǎo','了解':'liǎo jiě','地':'de','接地':'jiē dì','地方':'dì fāng','草地':'cǎo dì','地图':'dì tú','地上':'dì shàng','当成':'dàng chéng','相当于':'xiāng dāng yú','恰当':'qià dàng','便':'biàn','方便':'fāng biàn','模型':'mó xíng','铺':'pū','一路铺到':'yí lù pū dào','铺到':'pū dào','铺成':'pū chéng','数电子':'shǔ diàn zǐ','要数':'yào shǔ','数一数':'shǔ yì shǔ','那里数':'nà lǐ shǔ','假设':'jiǎ shè','卷':'juàn','考卷':'kǎo juàn','给':'gěi','供给':'gōng jǐ','横':'héng','尽量':'jìn liàng','尽头':'jìn tóu','看':'kàn','载':'zài','转移':'zhuǎn yí','反转':'fǎn zhuǎn','转':'zhuǎn','转成':'zhuǎn chéng','转折':'zhuǎn zhé','晕':'yùn','闷':'mèn','结果':'jié guǒ','结':'jié','还给':'huán gěi','切':'qiē','一切':'yí qiè','切片':'qiē piàn','直直':'zhí zhí','往下切':'wǎng xià qiē','弄':'nòng','倒':'dào','推倒':'tuī dǎo','吓':'xià','背闸极':'bèi zhá jí','分布':'fēn bù','拉扁':'lā biǎn','翻面':'fān miàn','少':'shǎo','多少':'duō shǎo','作用':'zuò yòng','散':'sàn'})
# 台灣讀音
load_single_dict({ord(k):v for k,v in {'微':'wéi','质':'zhí','期':'qí','击':'jí','究':'jiù','识':'shì','息':'xí','闸':'zhá','夹':'jiá','掺':'chān'}.items()})
ph({'微缩':'wéi suō','微分':'wéi fēn','微小':'wéi xiǎo','性质':'xìng zhí','介质':'jiè zhí','物质':'wù zhí','期末':'qí mò','撞击':'zhuàng jí','研究':'yán jiù','讯息':'xùn xí'})
PUNC={'，':',','、':',','。':'.','？':'?','！':'!','：':',','；':',','…':'…',',':',','.':'.','?':'?'}
# 詞典分詞會弄錯的多音字：在簡體句子上比對，第一組是要改的那個字
FIX=[(re.compile(a),b) for a,b in (
 (r'(得)','de5'),(r'(得)到','de2'),(r'(?<=[用看量推做])(得)到','de5'),(r'(?<=心)(得)','de2'),(r'(?:^|(?<=[，,就都也还矽SGCRM ]))(得)(?!到|出)','dei3'),
 (r'(长)','chang2'),(r'(长)(?:出|到|大)','zhang3'),(r'(?<=生)(长)','zhang3'),(r'(间)','jian1'),(r'(空)','kong1'),(r'(更)','geng4'),(r'(还)','hai2'),
 (r'(差)','cha1'),(r'(差)(?:一点|一成|多少|这么|很多|了|在)','cha4'),(r'(薄)','bo2'),(r'(累)积','lei3'))]
KNOWN={w for w,_,_ in WORDS}
def sandhi(syl):
    """syl: [(拼音,聲調,字)]，處理 一、不、三聲連讀（兩兩一組，由左往右）"""
    n=len(syl);t=[s[1] for s in syl];w=[s[2] for s in syl]
    for i in range(n-1):
        if w[i]=='不' and t[i+1]==4:t[i]=2
    i=0
    while i<n:
        j=i
        while j<n and t[j]==3:j+=1
        k=j-i
        if k==2:t[i]=2
        elif k==3:t[i]=t[i+1]=2
        elif k>3:
            for z in range(i,j-1):
                if (j-1-z)%2==1:t[z]=2
        i=max(j,i+1)
    return [(s[0],a) for s,a in zip(syl,t)]
read=[]
def g2p(s):
    """一句話 → 音素、聲調、念不出來的字。read 留下最後一句的拼音，給 --list 用"""
    s=cc.convert(s);P=['_'];O=[0];miss=[];at=0;read.clear()
    for seg in re.findall(r'[\u4e00-\u9fff]+|[A-Za-z]+|[^\u4e00-\u9fffA-Za-z\s]',s):
        if re.match('[\u4e00-\u9fff]',seg):
            r=lazy_pinyin(seg,style=Style.TONE3,neutral_tone_with_five=True,v_to_u=False,tone_sandhi=False)
            at=s.index(seg,at)
            for q,v in FIX:
                for z in q.finditer(s):
                    if at<=z.start(1)<at+len(seg):r[z.start(1)-at]=v
            at+=len(seg)
            syl=[]
            for c,x in zip(seg,r):
                m=re.match(r'([a-zü]+)(\d)?',x);syl.append((m.group(1).replace('ü','v'),int(m.group(2) or 5),c))
            # 一 的變調：後面四聲讀二聲，其餘讀四聲；數字和序數維持一聲
            for i,(a,t,c) in enumerate(syl):
                if c=='一' and i+1<len(syl) and syl[i+1][2] not in'二三四五六七八九十百一' and (i==0 or syl[i-1][2] not in'第十百二三四五六七八九零'):
                    syl[i]=(a,2 if syl[i+1][1]==4 else 4,c)
            read.extend(a+str(t) for a,t,c in syl)
            for p,t in sandhi(syl):
                if p not in PY:miss.append(p);continue
                q=PY[p];P+=q;O+=[t]*len(q)
        elif seg[0].isalpha():
            w=seg.lower()
            for w in SPLIT.get(w,w).split():
                word=w in EN and (not seg.isupper() or w in KNOWN)
                for z in([w] if word and len(w)>1 else w):P+=EN[z][0];O+=EN[z][1]
        elif seg in PUNC:P.append(PUNC[seg]);O.append(0)
        else:miss.append(seg)
    return P+['_'],O+[0],miss
def model():
    """量化過的模型在 CPU 上反而慢。第一次用的時候把權重還原成浮點數，另存一份。"""
    f=M/'float.onnx'
    if f.exists():return f
    import onnx
    from onnx import numpy_helper as nh,helper as h
    m=onnx.load(M/'model.onnx');g=m.graph
    if not any(n.op_type=='ConvInteger' for n in g.node):return M/'model.onnx'
    I={i.name:i for i in g.initializer};made={o:n for n in g.node for o in n.output};use={}
    for n in g.node:
        for i in n.input:use.setdefault(i,[]).append(n)
    new={};drop=set();seen=set()
    for n in g.node:
        if n.op_type not in('ConvInteger','MatMulInteger'):continue
        b=n.input[1][:-len('_quantized')];w=((nh.to_array(I[n.input[1]]).astype(np.float32)-nh.to_array(I[n.input[3]]).astype(np.float32))*nh.to_array(I[b+'_scale'])).astype(np.float32)
        if b not in seen:g.initializer.append(nh.from_array(w,b+'_f'));seen.add(b)
        cast=use[n.output[0]][0];mul=use[cast.output[0]][0]
        q=h.make_node('Conv' if n.op_type=='ConvInteger' else 'MatMul',[made[n.input[0]].input[0],b+'_f'],[mul.output[0]],name=n.name+'_f');q.attribute.extend(n.attribute)
        new[id(mul)]=q;drop|={id(n),id(cast)}
    need={o.name for o in g.output};keep=[]
    for n in reversed([new.get(id(n),n) for n in g.node if id(n) not in drop]):
        if any(o in need for o in n.output):keep.append(n);need|=set(n.input)
    ini=[i for i in g.initializer if i.name in need];del g.node[:];g.node.extend(reversed(keep));del g.initializer[:];g.initializer.extend(ini)
    onnx.save(m,f);return f
SE=None
def start():
    global SE
    import onnxruntime as ort
    prepare();o=ort.SessionOptions();o.intra_op_num_threads=1;o.inter_op_num_threads=1
    SE=ort.InferenceSession(str(model()),o,providers=['CPUExecutionProvider'])
def synth(s):
    P,O,miss=g2p(s)
    if miss:raise SystemExit(f'念不出來：{miss}，句子：{s}')
    x=[0];t=[0]
    for a,b in zip(P,O):x+=[TOK[a],0];t+=[b,0]
    f=lambda v:np.array([v],dtype=np.float32);i=lambda v:np.array(v,dtype=np.int64)
    y=SE.run(None,{'x':i([x]),'x_lengths':i([len(x)]),'tones':i([t]),'sid':i([1]),'noise_scale':f(.5),'length_scale':f(SLOW),'noise_scale_w':f(.5)})[0].reshape(-1)
    k=np.flatnonzero(np.abs(y)>.008);y=y[max(0,k[0]-int(.03*SR)):k[-1]+int(.06*SR)] if len(k) else y
    n=int(.012*SR);y=y.copy();y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n)
    r=np.sqrt(np.mean(y[np.abs(y)>.02]**2));return np.clip(y*min(.11/r,.92/np.abs(y).max()),-1,1)
def name(s):return hashlib.sha256(f'melo2|{SLOW}|{s}'.encode()).hexdigest()[:16]
def one(a):
    s,f=a;y=synth(s);w=wave.open(str(f)+'.part','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close();os.replace(str(f)+'.part',f);return len(y)/SR
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('id');a.add_argument('--jobs',type=int,default=os.cpu_count());a.add_argument('--film');a.add_argument('--list',action='store_true',help='只列出每句的拼音，不錄');a=a.parse_args()
    W=ROOT/'work'/a.id;d=json.loads(Path(a.film or W/'film.json').read_text('utf8'));V=W/'voice';V.mkdir(parents=True,exist_ok=True)
    S=list(dict.fromkeys(b['say'] for b in d['beats'] if b.get('say')))
    if a.list:
        prepare()
        for s in S:
            _,_,m=g2p(s);print(s+'　'+' '.join(read),m or '')
        sys.exit()
    todo=[(s,V/(name(s)+'.wav')) for s in S if not (V/(name(s)+'.wav')).exists()];print(f'{len(S)} 句，要錄 {len(todo)} 句',flush=True)
    if todo:
        M_=model();from multiprocessing import get_context
        with get_context('spawn').Pool(a.jobs,start) as p:
            T=0
            for i,x in enumerate(p.imap_unordered(one,todo,chunksize=4)):
                T+=x
                if i%50==49:print(i+1,f'{T/60:.1f} 分鐘',flush=True)
    print('錄好了',flush=True)
