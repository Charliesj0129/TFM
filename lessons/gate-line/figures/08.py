# ===== n1 MOS(n) 四種狀態 =====
b='';sc=54;Ecn,Ein,Evn=.56-Vp,-Vp,-.56-Vp
def bn(ox,y0,VG,t,sub,mark):
    Y=lambda e:y0-e*sc;xg,x0,xs,xe=ox+28,ox+56,ox+84,ox+200;Vs=-Vs_of(-VG) if VG else 0.
    xx,v=prof(-Vs) if abs(Vs)>1e-3 else (np.array([0,3.]),np.array([0,0.]));pv=[(xs+a*78,-c) for a,c in zip(xx,v) if xs+a*78<xe]+[(xe,0.)]
    DE=CHI-CHO;o=T(ox+112,y0-178,t,a='middle',w=700)+T(ox+112,y0-161,sub,GR,'middle',13)
    o+=P([(x0,Y(-VG)),(x0,Y(-VG+Ecn+DE)),(xs,Y(Ecn-Vs+DE)),(xs,Y(Ecn-Vs))],INK,2.4)+L(xg,Y(-VG),x0,Y(-VG),PU,2.8)
    o+=P([(a,Y(Ecn-c)) for a,c in pv],INK,2.4)+P([(a,Y(Ein-c)) for a,c in pv],GR,1.5,'3 5')+P([(a,Y(Evn-c)) for a,c in pv],INK,2.2)+L(xs,Y(0),xe,Y(0),PU,2.2)
    o+=T(xe+3,Y(Ecn)+1,'$E_c$',z=13)+T(xe+3,Y(0)+10,'$E_{Fn}$',PU,z=13)+T(xe+3,Y(Ein)+8,'$E_i$',GR,z=13)+T(xe+3,Y(Evn)+7,'$E_v$',z=13)+T(xg-3,Y(-VG)+5,'$E_{Fm}$',PU,'end',13)
    if mark=='fb':o+=V2(xs+60,Y(Ein),Y(0))+T(xs+66,Y(Ein/2)+5,'$q|V_n|$',RED,z=13)
    if mark=='acc':
        for i in range(5):o+=EL(xs+6+i*6,Y(Ecn-Vs)-5+ -1*i*.3,3)
    if mark in('dep','inv'):
        for i in range(4):
            xq=xs+(8 if mark=='dep' else 34)+i*(14 if mark=='dep' else 19);yq=Y(Ecn-float(np.interp(xq,[a for a,_ in pv],[c for _,c in pv])))-10;o+=f'<circle cx="{xq}" cy="{yq:.1f}" r="5" fill="#fff" stroke="{OR}" stroke-width="1.4"/>'+PL(xq,yq,OR,2.8)
    if mark=='inv':
        for i in range(5):o+=HO(xs+6+i*6,Y(Evn-Vs)+7+i*1.6,3)
        o+=V2(xs+13,Y(Ecn),Y(Ecn-Vs),RED)+T(xs+28,Y(Ecn-Vs)-6,'$q|V_s|=2q|V_n|$',RED,z=12)
    return o
b+=bn(6,194,0,'平帶','$V_G=0$（$φ_{ms}=0$）','fb')+bn(246,194,.9,'堆積','$V_G>0$，表面聚電子','acc')
b+=bn(6,450,-.55,'空乏','$V_G<0$，施體離子露出來','dep')+bn(246,450,-1.55,'強反轉','$V_G<V_{th}<0$，表面聚電洞','inv')+L(16,514,464,514,'#d5d8de',1.2)
yb=674;X=lambda g:250-g*92;Y=lambda c:yb-c*112;gv=np.linspace(-1.9,2.2,240);eps=1e-3
def Cl(g):
    d=.004;s1,s2=Vs_of(g-d),Vs_of(g+d);return 1-(s2-s1)/(2*d)
cl=np.array([Cl(g) for g in gv]);im=int(np.argmin(np.where(gv>0,cl,9)));ch=np.where(gv>gv[im],cl[im],cl)
b+=T(240,542,'理想 MOS(n) 的 C-V：把 MOS(p) 左右翻過來',a='middle',w=700,z=14)+A(40,yb,464,yb)+A(250,yb,250,552)+T(256,562,'$C$')+T(468,yb+18,'$V_G$',a='end')+L(60,Y(1),440,Y(1),G,1.1,'5 4')+T(444,Y(1)+5,'$C_{ox}$',z=14)
b+=P([(X(g),Y(c)) for g,c in zip(gv,cl) if g>=gv[im]],BLUE,2.6)+P([(X(g),Y(c)) for g,c in zip(gv,ch) if g>=gv[im]],OR,2.6)+P([(X(g),Y(c)) for g,c in zip(gv,cl) if g<=gv[im]],INK,2.8)+D(X(0),Y(Cl(0)),RED)+T(258,Y(Cl(0))+16,'$C_{fb}$',RED,z=14)
b+=L(X(VT0),Y(.2),X(VT0),yb,G,1.1,'3 4')+T(X(VT0),yb+18,'$V_{th}<0$',a='middle',z=14)+T(64,Y(.72),'低頻',BLUE,z=14)+T(64,Y(cl[im])+20,'高頻',OR,z=14)+T(66,yb+18,'強反轉',GR,z=13)+T(372,Y(.78),'堆積',GR,z=14)
F['n1']=svg(yb+28,b,'n 型基板的理想 MOS。平帶、堆積、空乏、強反轉四張能帶圖，以及和 p 型左右相反的電容電壓曲線')
# ===== n2 符號 =====
b=''
def fet(x,y,k,kind):
    s=1;o=L(x-26,y,x-12,y)+L(x-12,y-20,x-12,y+20,INK,2.4)
    if kind=='simple':
        o+=L(x-4,y-24,x-4,y+24,INK,2.8)+P([(x-4,y-17),(x+18,y-17),(x+18,y-42)],INK,1.8)+P([(x-4,y+17),(x+18,y+17),(x+18,y+42)],INK,1.8)
        yy=y+17 if k=='n' else y-17
        o+=A(x-2,yy,x+14,yy,INK,1.8,s=8) if k=='n' else A(x+18,yy,x+0,yy,INK,1.8,s=8)
    else:
        for d in(-17,0,17):o+=L(x-4,y+d-6,x-4,y+d+6,INK,2.8)
        o+=P([(x-4,y-17),(x+18,y-17),(x+18,y-42)],INK,1.8)+P([(x-4,y+17),(x+18,y+17),(x+18,y+42)],INK,1.8)
        e=x+40 if kind=='four' else x+18
        o+=(A(e,y,x,y,INK,1.8,s=8) if k=='n' else A(x-2,y,x+14,y,INK,1.8,s=8)+L(x+12,y,e,y))
        if kind=='short':o+=L(x+18,y,x+18,y+17 if k=='n' else y-17)
    return o
b+=T(66,20,'四個端點',a='middle',w=700,z=14)+T(196,20,'B 接到 S',a='middle',w=700,z=14)+T(316,20,'簡化',a='middle',w=700,z=14)
for r,(k,y,col) in enumerate((('n',92,BLUE),('p',214,RED))):
    b+=T(434,y+5,k+' 通道',col,'middle',15,700)
    up,dn=('D','S') if k=='n' else ('S','D')
    for x,kd in((66,'four'),(196,'short'),(316,'simple')):
        b+=fet(x,y,k,kd)+T(x-30,y+5,'G',a='end',z=14)+T(x+25,y-34,up,z=14)+T(x+25,y+44,dn,z=14)
        if kd=='four':b+=T(x+44,y+5,'B',z=14)
b+=T(316,272,'箭頭在 S 那一腳',GR,'middle',13)+T(316,290,'指向電流方向',GR,'middle',13)+T(104,272,'箭頭在 B，永遠由 p 指向 n',GR,'middle',13)+L(16,304,464,304,'#d5d8de',1.2)
# CMOS
b+=T(118,326,'CMOS 反相器',a='middle',w=700,z=14)
xx0=128;b+=fet(xx0,384,'p','simple')+fet(xx0,468,'n','simple')+L(xx0-10,342,xx0+46,342,INK,2.2)+T(xx0+50,347,'$V_{DD}$',z=14)+L(xx0-10,510,xx0+46,510,INK,2.2)+T(xx0+50,515,'地',z=14)+L(xx0-26,384,xx0-26,468)+L(xx0-50,426,xx0-26,426)+T(xx0-54,431,'$V_i$',a='end')+L(xx0+18,426,xx0+46,426)+T(xx0+50,431,'$V_o$')+T(xx0+26,389,'pMOS',RED,z=13)+T(xx0+26,473,'nMOS',BLUE,z=13)
# 增強型 空乏型
b+=T(360,326,'增強型和空乏型',a='middle',w=700,z=14)+A(256,490,466,490)+A(352,490,352,344)+T(358,354,'$I_D$')+T(468,508,'$V_G$',a='end',z=14)
for v0,c,t,tx,an in((-46,OR,'空乏型',290,'middle'),(34,BLUE,'增強型',440,'middle')):b+=P([(352+v0+u,490-.030*u*u) for u in np.linspace(0,62,30)],c,2.8)
b+=T(296,392,'空乏型',OR,'middle',14)+T(296,410,'常開',OR,'middle',13)+T(398,392,'增強型',BLUE,'middle',14)+T(398,410,'常關',BLUE,'middle',13)+T(306,508,'$V_{th}<0$',OR,'middle',13)+T(392,508,'$V_{th}>0$',BLUE,'middle',13)
F['n2']=svg(530,b,'n 通道和 p 通道 MOSFET 的三種電路符號、CMOS 反相器，以及增強型和空乏型的轉移曲線')
# ===== n3 m 對輸出曲線 =====
b='';yb=214;X=lambda v:60+v*118;Y=lambda i:yb-i*170*2
b+=A(60,yb,464,yb)+A(60,yb,60,20)+T(66,28,'$I_D$')+T(466,yb+18,'$V_D$',a='end')
for k,(mq,c) in enumerate(((1.,INK),(1.2,RED),(1.4,BLUE),(1.6,'#2f8f4e'))):
    vs=1/mq;vv=np.linspace(0,2.9,160);b+=P([(X(v),Y(v-mq*v*v/2 if v<vs else 1/(2*mq))) for v in vv],c,2.5)+T(X(2.95),Y(1/(2*mq))+5,f'$m={mq:.1f}$',c,z=14)+D(X(vs),Y(1/(2*mq)),OR,4)
b+=T(X(1.5),Y(.5)-10,'$m$ 越靠近 1，電流越大',INK,'middle',14)+T(X(1.3),yb-22,'橘點：$V_{D(sat)}$，$m$ 越大越早飽和',OR,'start',14)
F['n3']=svg(yb+28,b,'相同閘極電壓、不同基體效應係數的輸出曲線。m 越接近一，飽和電流越大，飽和電壓也越大')
# ===== n4 年表 =====
b='';ev_=[('1926','有人申請專利：用電場控制電流','界面太髒，做不出來',OR),('1952','接面場效電晶體','用 pn 接面避開氧化層',INK),('1950 年代末','用熱氧化長出好的 SiO₂','界面缺陷大減',BLUE),('1960','第一顆能用的 MOSFET','晚了三十多年',RED),('1970 起','閘極從鋁換成多晶矽','之後照比例縮小，每代長度乘 0.7',INK),('65 nm','應變矽：把晶格拉緊','電子跑得更快',INK),('45／32 nm','高介電係數材料配金屬閘極','氧化層不能再薄',INK),('22 nm','FinFET','閘極包三面',BLUE),('3 nm 以後','GAA，再下去是上下疊的 CFET','四面全包',BLUE)]
for i,(yr,t,s,c) in enumerate(ev_):
    y=28+i*48;b+=D(132,y,c,6)+T(118,y+5,yr,c,'end',14,700)+T(150,y+1,t,z=14)+T(150,y+20,s,GR,z=13)
b=L(132,28,132,28+48*8,G,2.4)+b
F['n4']=svg(440,b,'場效電晶體年表，從 1926 年的專利、1960 年第一顆 MOSFET，到 FinFET 和 GAA')
