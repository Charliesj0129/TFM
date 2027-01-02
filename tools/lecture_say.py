"""把稿子的一句話（含 $數學$、{代號}）變成念得出來的中文。念不出來的記號會直接報錯，不會偷偷跳過。"""
import re
GREEK={r'\phi':'phi ',r'\mu':'mu ',r'\rho':'rho ',r'\chi':'chi ',r'\gamma':'gamma ',r'\lambda':'lambda ',r'\varepsilon':'epsilon ',r'\Delta':'delta '}
# 整條照意思念，不逐字念
WHOLE={
 r'V_T\ln10\approx60':'V T 乘以 L N 十，大約六十',r'V_T\ln10':'V T 乘以 L N 十',r'e^{-\phi_B/V_T}':'E 的負 phi B 除以 V T 次方',
 r'e^{-(\phi_B+V_A)/V_T}':'E 的負 phi B 加 V A，再除以 V T 次方',r'V(x)':'V X',r'V(0)=V_s':'V S',
 r'd^2V/dx^2=-\rho/\varepsilon_s':'電位的二次微分，等於負的電荷密度除以介電係數',r'dV/dx':'D V D X',r'\frac12(dV/dx)^2':'二分之一，D V D X 平方',
 r'\mathcal E_{ave}':'E average',r'dV_G':'D V G',r'1/m':'M 分之一',r'1/L':'L 分之一',r'-1/V_T':'負的 V T 分之一',
 r'|V_n|=V_T\ln(N_D/n_i)':'V N 等於 V T 乘以 L N，N D 除以 N I',r'\phi_s=\chi+E_g/2q+|V_p|':'phi S，是 chi 加上半個能隙，再加 V P',
 r'\phi_s=\chi+E_g/2q-|V_n|':'phi S，是 chi 加上半個能隙，再減 V N',r'V_{bi}-2|V_p|=V_T\ln(N_D/N_A)':'V B I 減掉兩倍的 V P，也就是 V T 乘以 L N，N D 除以 N A',
 r'n(0)=n_{p0}e^{V_s/V_T}':'源極這頭，是 N P 零乘上 E 的 V S 除以 V T 次方',r'n(L)=n(0)e^{-V_D/V_T}':'再乘上 E 的負 V D 除以 V T 次方',
 r'C_{it}=-dQ_{it}/dV_s':'C I T',r'V_c(x)':'V C',r'Q_s(V_s)':'Q S',r'v(0)':'V 零',r'Q_n(L)=0':'汲極端的 Q N 等於零',r'L^2':'L 平方',r"L'":'L 撇',
 r'C_{ox}(V_G-V_{th})':'C O X，乘上 V G 減 V T H',r'n_i^2/N_A':'N I 平方除以 N A',r'n_i^2':'N I 平方',r'n(x)':'N X',r'n(0)':'N 零',
 r'L_n\gg L':'擴散長度遠大於 L',r'\Delta L\ll L':'delta L 遠小於 L',r'C\le C_{ox}':'C 不超過 C O X',r'Q_n(x)':'Q N',
 r'Q_n(x)\approx-C_{ox}[V_G-V_{th}-mV_c(x)]':'簡化基體電荷近似的式子',r'mV_c(x)':'M 倍的 V C',
 r'V_{fb}=\phi_{ms}-(Q_{ox}/2+Q_{it})/C_{ox}':'V F B 等於 phi M S，減掉半個 Q O X 加上 Q I T，再除以 C O X',
 r'V_{th}=\phi_{ms}-(Q_{ox}+Q_{it})/C_{ox}+2|V_p|+|Q_{dep(max)}|/C_{ox}':'臨界電壓的三項來看',r'(Q_{ox}+Q_{it})/C_{ox}':'Q O X 加 Q I T，除以 C O X',
 r'\varepsilon_{ox}\mathcal E_{ox}=-Q_s':'高斯定律',r'V_s=2|V_p|':'V S 等於兩倍的 V P',r'|Q_s|':'Q S 的大小',r'SS=m\times60':'S S 等於 M 乘六十',
 r'dV_s=dV_G/m':'V S 的變化是 V G 的 M 分之一',r'V_G/m':'V G 除以 M',r'V_{D(sat)}=(V_G-V_{th})/m':'等於 V G 減 V T H，再除以 M',
 r'Q_m=Q_s+Q_{ox}+Q_{it}':'Q M 等於 Q S 加 Q O X 加 Q I T',r'I_{off}\times V_{DD}':'I off 乘 V D D',r'V_G-V_{fb}':'V G 減 V F B',
 r'\Delta V_s=\Delta V_G/m':'delta V S 等於 delta V G 除以 M',r'V_{D(sat)}/R_c':'V D sat 除以 R C',r'Q_s=-\varepsilon_s\mathcal E_s':'Q S 和表面電場的關係',
 r'V_s=V_G/m':'V S 等於 V G 除以 M',r'V_{th}/SS':'V T H 除以 S S',r'C_s=\varepsilon_s/W_D':'C S 就是 epsilon S 除以 W D',r'V_{ox}=Q_m/C_{ox}':'V O X 等於 Q M 除以 C O X',
 r'V_T/\mathcal E_s':'V T 除以表面電場',r'-Q_{ox}/C_{ox}':'負的 Q O X 除以 C O X',r'C_sV_c/C_{ox}':'C S V C 除以 C O X',r'm=1+C_s/C_{ox}':'M 等於一加 C S 除以 C O X',
 r'\mathcal E_{ox}d_{ox}':'電場乘厚度',r'qN_AV_s':'Q N A V S',r'-qN_AW_D':'負 Q N A W D',r'-qN_A':'負 Q N A',r'kTn_s':'K T N S',
}
SUB={'D(sat)':'D sat','D(max)':'D max','dep(max)':'dep max','ave':'average','on':'on','off':'off','share':'share','min':'min'}
def sub(s):
    """下標：常見的念字，其餘逐字母念"""
    if s in SUB:return SUB[s]
    return ' '.join({'0':'零'}.get(c,c.upper()) for c in s)
def tex(s):
    """$…$ 裡面 → 中文"""
    s=s.strip()
    if s in WHOLE:return WHOLE[s]
    o=s
    o=re.sub(r'\\mathcal ?E_\{?s\}?','表面電場',o);o=re.sub(r'\\mathcal ?E_\{ox\}','氧化層電場',o)
    o=re.sub(r'(\d)\|',r'\1倍的|',o).replace('|','')
    for k,v in GREEK.items():
        o=re.sub(re.escape(k)+r'_\{([^}]*)\}',lambda m:f' {v}{sub(m[1])} ',o);o=re.sub(re.escape(k)+r'_(\w)',lambda m:f' {v}{sub(m[1])} ',o);o=re.sub(re.escape(k)+r'(?![A-Za-z])',' '+v,o)
    o=re.sub(r'([A-Za-z])_\{([^}]*)\}',lambda m:f' {m[1].upper()} {sub(m[2])} ',o);o=re.sub(r'([A-Za-z])_(\w)',lambda m:f' {m[1].upper()} {sub(m[2])} ',o)
    for k,v in ((r'\approx','約等於'),(r'\gg','遠大於'),(r'\ll','遠小於'),(r'\le','不大於'),('\\&lt;','小於'),('&lt;','小於'),('&gt;','大於'),('<','小於'),('>','大於'),('=','等於'),('+','加'),('/','除以'),(r'\times','乘以')):o=o.replace(k,v)
    o=re.sub(r'^\s*-','負',o);o=re.sub(r'(等於|於)\s*-',r'\1負',o);o=o.replace('-','減')
    o=re.sub(r'(?<![A-Za-z])([a-z]{1,2})(?![a-z])',lambda m:' '.join(m[1].upper()),o)
    o=re.sub('2倍的','兩倍的',o)
    o=re.sub(r'(?<![\d兩.])2(?= +[A-Za-z])','兩倍的',o)
    if re.search(r'[\\{}^_]',o):raise SystemExit(f'不知道怎麼念：${s}$ → {o}，請在 tools/lecture_say.py 的 WHOLE 加一條')
    return re.sub(r'\s+',' ',o)
DG='零一二三四五六七八九'
def num(s):
    """整數與小數 → 中文數字"""
    if '.' in s:a,b=s.split('.');return num(a)+'點'+''.join(DG[int(c)] for c in b)
    n=int(s)
    if n<10:return DG[n]
    if n>=1000 and len(s)==4:return ''.join(DG[int(c)] for c in s)
    o='';u=['','十','百','千'];z=False
    for i,c in enumerate(s):
        p=len(s)-1-i;c=int(c)
        if c:o+=('零' if z else '')+('' if c==1 and p==1 and i==0 else DG[c])+u[p];z=False
        else:z=bool(o)
    return o
UNIT=(('mV/dec','毫伏，每十倍'),('mV','毫伏'),('eV','電子伏特'),('nm','奈米'),('μm','微米'))
TERM=(('n⁺-p-n⁺','N P N'),('n⁺-n-n⁺','N N N'),('n⁺','N plus'),('SiO₂','二氧化矽'),('HfO₂','二氧化鉿'),('C-V','C V'),('I-V','I V'),('pn','P N'),('npn','N P N'),('MOS(p)','p 型 MOS'),('MOS(n)','n 型 MOS'),('roll-off','roll off'),('NAND','nand'),('NOR','nor'),('Early','early'),('Debye','debye'),('Poisson','poisson'))
def say(x,eno,fno):
    x=re.sub(r'\{(\w+)\}',lambda m:'第'+num(str(eno[m[1]]))+'式' if m[1] in eno else '第'+num(str(fno[m[1]]))+'張圖',re.sub(r'\$(.+?)\$',lambda m:'\x02'+tex(m[1]).replace('{','').replace('}','')+'\x03',x))
    x=re.sub(r'<[^>]+>','',x).replace('\x02',' ').replace('\x03',' ').replace('&lt;','小於').replace('&gt;','大於')
    for a,b in sorted(TERM,key=lambda z:-len(z[0])):x=x.replace(a,f' {b} ')
    for a,b in UNIT:x=re.sub(r'(?<=\d) ?'+re.escape(a),b,x);x=x.replace(a,b)
    x=re.sub(r'(\d{4})(?= ?年| ?第)',lambda m:''.join(DG[int(c)] for c in m[1]),x)
    x=re.sub(r'(\d+)-(\d+)',r'\1 之 \2',x)
    x=re.sub(r'\d+(?:\.\d+)?',lambda m:num(m[0]),x)
    x=x.replace(' - ',' 對 ').replace('I O N','I on').replace('-','')
    x=x.replace('「','').replace('」','').replace('：','，').replace('（','，').replace('）','，').replace('(a)','小題 A').replace('(b)','小題 B').replace('　','，')
    x=re.sub(r'\s+',' ',x);x=re.sub(r' ?([，。？！；、]) ?',r'\1',x);x=re.sub('，+','，',x);x=re.sub('，([。？！])',r'\1',x)
    return x.strip(' ，') if x.strip(' ，') else ''
