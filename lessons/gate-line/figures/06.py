# ===== i1 轉移曲線 =====
def tr(Vth,SS):
    mt=SS/2.3026;n=mt/vt;return lambda g:2*n*vt*vt*np.log1p(np.exp((g-Vth)/(2*mt)))**2
SS0,Vt0=.085,.42;I0=tr(Vt0,SS0);gg=np.linspace(0,1,220);X=lambda g:72+g*360
b='';y1=196;Yl=lambda i:y1-i/I0(1)*146
b+=A(72,y1,464,y1)+A(72,y1,72,18)+T(78,26,'$I_D$（普通刻度）')+T(466,y1-9,'$V_G$',a='end')+P([(X(g),Yl(I0(g))) for g in gg],BLUE,3)
b+=L(X(Vt0)-20,y1+0,X(Vt0),y1,OR,0)+T(X(.2),y1-10,'看起來是零',GR,'middle',14)
b+=P([(X(Vt0),y1),(X(1),Yl(I0(1)*.98))],OR,0) + T(X(.41),Yl(I0(.86))+8,'$I_{D(sat)}=k_n(V_G-V_{th})^2/2m$',BLUE,'end',14)
b+=D(X(1),Yl(I0(1)),RED)+T(X(1)-4,Yl(I0(1))-9,'$I_{on}$',RED,'end')
y2=480;Ly=lambda i:y2-(np.log10(i)+8.25)*29
b+=R(72,246,X(Vt0)-72,y2-246,'#f3ecf9','none',0)+R(X(Vt0),246,X(1.04)-X(Vt0),y2-246,'#eef4fd','none',0)
b+=A(72,y2,464,y2)+A(72,y2,72,232)+T(78,236,'log $I_D$（每格十倍）')+T(466,y2-9,'$V_G$',a='end')
for k in range(-8,-1):
    if Ly(10.**k)>250:b+=L(68,Ly(10.**k),72,Ly(10.**k))
Ic=I0(Vt0)*1.25;dif=lambda g:(I0(g)**-1.6+Ic**-1.6)**(-1/1.6);dri=lambda g:I0(g)/(1+np.exp(-(g-Vt0)/.032))**1.1
b+=P([(X(g),Ly(dif(g))) for g in gg if g>Vt0-.06],PU,1.8,'6 4')+P([(X(g),Ly(dri(g))) for g in gg if 10**-7.6<dri(g) and g<Vt0+.16],'#2f8f4e',1.8,'6 4')+P([(X(g),Ly(I0(g))) for g in gg],BLUE,3.2)+T(X(.62),Ly(Ic)+20,'只有擴散',PU,z=13)+T(X(.4),Ly(10**-6.6),'只有漂移','#2f8f4e',z=13)
g1=np.array([Vt0-.02,.72]);f0=lambda g:I0(.2)*10**((g-.2)/SS0);b+=''
b+=L(X(Vt0),40,X(Vt0),y2,G,1.2,'4 4')+T(X(Vt0),y1+20,'$V_{th}$',a='middle',w=700)+T(X(Vt0),y2+20,'$V_{th}$',a='middle')+T(X(0),y2+20,'0',a='middle',z=14)+T(X(1),y2+20,'$V_{DD}$',a='middle')
b+=D(X(0),Ly(I0(0)),RED)+T(X(0)+9,Ly(I0(0))+6,'$I_{off}$（$V_G=0$，$V_D=V_{DD}$）',RED,z=14)+D(X(1),Ly(I0(1)),RED)+T(X(1)-2,Ly(I0(1))+22,'$I_{on}$',RED,'end')+D(X(Vt0),Ly(I0(Vt0)),RED)+T(X(Vt0)+9,Ly(I0(Vt0))+15,'$I_{th}$',RED)
ga,gb=.13,.13+SS0;b+=P([(X(ga),Ly(I0(ga))),(X(gb),Ly(I0(ga))),(X(gb),Ly(I0(gb)))],RED,1.6)+T(X((ga+gb)/2),Ly(I0(ga))+18,'$SS$',RED,'middle')+T(X(gb)+6,Ly(I0(ga))-9,'十倍',RED,z=13)
b+=T(X(.21),266,'次臨界區',PU,'middle',15,700)+T(X(.21),285,'擴散電流',PU,'middle',13)+T(X(.73),266+168,'超臨界區',BLUE,'middle',15,700)+T(X(.73),285+168,'漂移電流',BLUE,'middle',13)
F['i1']=svg(y2+30,b,'轉移特性曲線。上圖普通刻度，臨界電壓以下看起來是零。下圖半對數，臨界電壓以下是斜直線，標出 Ioff、SS、Ith、Vth、Ion、VDD、次臨界區和超臨界區')
# ===== i2 次臨界：山與濃度 =====
b='';Y0=150;sc=96;y=lambda e:Y0-e*sc;xx_,e=ec(.72,.5,0);b+=P([(a,y(v)) for a,v in zip(xx_,e)],INK,2.8)
random.seed(8)
for _ in range(34):b+=EL(random.uniform(44,106),y(0)-4-random.expovariate(1/8),2.8)
b+=L(106,y(0),170,y(0),G,1.1,'3 4')+V2(152,y(0),y(.72))+T(159,y(.34),'$qφ_B$，$V_G$ 越大越低',RED)+A(176,y(.72)-9,316,y(.72)-9,BLUE,1.8)+T(246,y(.72)-17,'擴散，山頂平，沒有電場推',BLUE,'middle',13)
b+=T(74,y(0)+20,'源極 S',a='middle',z=14)+T(404,y(-.5)+20,'汲極 D',a='middle',z=14)+T(36,y(0)+5,'$E_c$',a='end')+V2(420,y(0),y(-.5))+L(372,y(0),430,y(0),G,1,'3 4')+T(414,y(-.25)+5,'$qV_D$',RED,'end',14)
yb=340;b+=L(140,y(.72),140,yb+4,G,1.1,'4 4')+L(326,y(.72),326,yb+4,G,1.1,'4 4')+A(100,yb,464,yb)+A(100,yb,100,232)+T(8,240,'$n(x)$')+T(140,yb+20,'$x=0$',a='middle',z=14)+T(326,yb+20,'$x=L$',a='middle',z=14)
b+=FL([(140,256),(326,yb-3)],[(140,yb),(326,yb)],BF,.5)+L(140,256,326,yb-3,BLUE,2.8)+T(148,250,'$n(0)=(n_i^2/N_A)$ exp($V_s/V_T$)',BLUE,z=14)+T(334,yb-10,'$n(L)=n(0)$ exp($-V_D/V_T$)',BLUE,z=12)+T(150,yb-10,'斜率 $=[n(L)-n(0)]/L$',INK,'start',13)
F['i2']=svg(yb+30,b,'次臨界操作。上圖山頂平坦，位障高度還很高，少數電子翻過去後靠擴散前進。下圖電子濃度從源極端直線降到汲極端幾乎為零')
# ===== i3 改 SS、改 Vth =====
def steep(SS,Vth,ref=None):
    g0=tr(Vth,SS0)
    def f(g):
        a=g0(g);c=g0(Vth)*10**((g-Vth)/SS)*2.2;return (a**-2+c**-2)**-.5 if g<Vth+.12 else a
    return f
b=''
def pan(oy,f2,t,note,c2):
    global b
    yb=oy+196;X=lambda g:66+g*356;Ly=lambda i:yb-(np.log10(np.maximum(i,10**-8.9))+8.9)*21.5
    b+=T(8,oy+18,t,w=700,z=15)+A(66,yb,464,yb)+A(66,yb,66,oy+30)+T(60,oy+44,'log $I_D$',a='end',z=14)+T(470,yb-8,'$V_G$',a='end')+T(66,yb+19,'0',a='middle',z=13)+T(X(1),yb+19,'$V_{DD}$',a='middle')+L(X(1),oy+40,X(1),yb,G,1,'3 4')
    b+=P([(X(g),Ly(I0(g))) for g in gg],G,2.4)+P([(X(g),Ly(f2(g))) for g in gg if f2(g)>10**-8.88],c2,3)
    return X,Ly,yb
fa=steep(.063,Vt0);X,Ly,yb=pan(0,fa,'只降 $SS$（$V_{th}$ 不變）','',BLUE)
b+=D(66,Ly(I0(0)),G)+T(60,Ly(I0(0))+5,'$I_{off1}$',GR,'end',14)+D(66,Ly(fa(0)),BLUE)+T(60,Ly(fa(0))+2,'$I_{off2}$',BLUE,'end',14)+L(X(Vt0),60,X(Vt0),yb,G,1.1,'3 4')+T(X(Vt0),yb+19,'$V_{th}$',a='middle')+T(X(.3),Ly(fa(.3))+26,'斜率變陡，$I_{off}$ 下降',BLUE,z=14)+T(X(.8),Ly(I0(.8))+26,'$I_{on}$ 幾乎不變',INK,'middle',14)
oy=236;dV=.15;fb=tr(Vt0-dV,SS0);X,Ly,yb=pan(oy,fb,'只降 $V_{th}$（$SS$ 不變）','',RED)
b+=D(66,Ly(I0(0)),G)+T(60,Ly(I0(0))+5,'$I_{off1}$',GR,'end',14)+D(66,Ly(fb(0)),RED)+T(60,Ly(fb(0))+5,'$I_{off2}$',RED,'end',14)+V2(82,Ly(I0(0)),Ly(fb(0)),RED)+T(104,Ly(I0(.0))-2,'$×10^{ΔVth/SS}$',RED,z=14).replace('ΔV','ΔV')
b+=L(X(Vt0),Ly(I0(Vt0)),X(Vt0),yb,G,1.1,'3 4')+L(X(Vt0-dV),Ly(I0(Vt0)),X(Vt0-dV),yb,RED,1.1,'3 4')+H2(X(Vt0-dV),X(Vt0),Ly(I0(Vt0)),RED)+T(X(Vt0),yb+19,'$V_{th1}$',a='middle',z=14)+T(X(Vt0-dV),yb+19,'$V_{th2}$',RED,'middle',14)+T(X(Vt0)+8,Ly(I0(Vt0))+18,'平移 $ΔV_{th}$',RED,z=14)+T(X(.99),Ly(fb(1))-10,'$I_{on}$ 變大',RED,'end',14)
oy=472;fc=steep(.060,Vt0-.12);X,Ly,yb=pan(oy,fc,'兩個一起降','','#2f8f4e')
b+=D(66,Ly(I0(0)),G)+T(60,Ly(I0(0))+5,'$I_{off}$',GR,'end',14)+T(X(.36),Ly(fc(.2))+20,'$I_{off}$ 沒有變大','#2f8f4e',z=14)+T(X(.99),Ly(fc(1))-10,'$I_{on}$ 變大，可以降低 $V_{DD}$','#2f8f4e','end',14)
F['i3']=svg(oy+226,b,'三張半對數轉移曲線。只降 SS 時斜率變陡、漏電下降；只降 Vth 時整條左移、漏電指數增加；兩個一起降時導通電流增加而漏電不變大')
# ===== j1 短通道 出事地點 =====
b='';ys=104
pe=[(20,ys+70)]+[(x,ys+70+30/(1+math.exp(-(x-300)/16))-16*math.exp(-((x-232)/46)**2)) for x in np.linspace(40,440,60)]+[(460,ys+100)]
b+=R(20,ys,440,196,SIF)+FL(pe,[(20,ys),(460,ys)],DEPF)+P(pe,OR,1.5,'5 4')+R(20,ys,440,196)
b+=R(20,ys,136,52,'#cfe0fb')+R(310,ys,150,52,'#cfe0fb')+R(146,ys-14,176,14,OXF,BLUE)+R(146,ys-56,176,42,GAT)+T(70,ys+31,'n⁺ S',a='middle',halo=False)+T(400,ys+31,'n⁺ D',a='middle',halo=False)+T(234,ys-29,'閘極 G',a='middle',halo=False)
b+=H2(156,310,ys-66,INK)+T(234,ys-74,'$L$ 變短',a='middle')
for n,x,yy in((1,176,ys+50),(2,168,ys+14),(3,292,ys+16),(4,270,ys-7),(5,332,ys+2),(6,234,ys+126),(7,200,ys-7)):b+=N(x,yy,n)
b+=A(292,ys+30,262,ys+110,INK,1.3)+T(252,ys+92,'電洞 $I_B$',INK,'end',13)+A(150,ys+124,218,ys+126,RED,1.5)+A(250,ys+126,330,ys+120,RED,1.5)
b+=T(240,ys+176,'p 型基板',a='middle')
leg=[('1 電荷共用','2 DIBL'),('3 通道長度調變、撞擊游離','4 熱電子打進氧化層'),('5 GIDL：閘極和汲極重疊處','6 擊穿'),('7 閘極漏電','')]
for i,(p,q) in enumerate(leg):b+=T(24,ys+224+i*22,p,z=14)+T(276,ys+224+i*22,q,z=14)
F['j1']=svg(ys+304,b,'短通道 MOSFET 剖面，用號碼標出電荷共用、DIBL、通道長度調變、熱載子、GIDL、擊穿、閘極漏電發生的位置')
# ===== j2 電荷共用 =====
b=''
def trap(ox,w,t):
    y=66;D_=70;k=34;o=T(ox+w/2,22,t,a='middle',w=700)+R(ox,y-24,w,14,GAT)+R(ox,y-10,w,10,OXF,BLUE)
    o+=R(ox-44,y,44,44,'#cfe0fb')+R(ox+w,y,44,44,'#cfe0fb')
    o+=f'<path d="M{ox} {y}H{ox+w}L{ox+w-k} {y+D_}H{ox+k}Z" fill="{OF}"/><path d="M{ox} {y}L{ox+k} {y+D_}H{ox}Z" fill="#cfd3dc"/><path d="M{ox+w} {y}L{ox+w-k} {y+D_}H{ox+w}Z" fill="#cfd3dc"/>'+L(ox,y,ox+k,y+D_,INK,1.5)+L(ox+w,y,ox+w-k,y+D_,INK,1.5)+L(ox-44,y+D_,ox+w+44,y+D_,OR,1.5,'5 4')+L(ox,y,ox+w,y)
    return o+H2(ox,ox+w,y+D_+16,INK)
b+=trap(62,196,'長通道')+trap(366,64,'短通道')+T(160,100,'閘極負責的 $Q_{dep}$',OR,'middle',14,halo=False)+T(160,170,'$L$ 長，$V_{th}$ 不變',a='middle',z=14)+T(398,170,'$L$ 短，$V_{th}$ 下降',a='middle',z=14)
b+=V2(10,66,110,INK)+T(6,126,'$x_j$',z=14)+V2(282,66,136,OR)+T(276,124,'$W_{Dm}$',OR,'end',13)
b+=T(8,206,'灰色三角：S、D 接面已經分擔的離子 $ΔQ_{share}$，閘極不用出正電去配。',GR,z=13)
F['j2']=svg(218,b,'電荷共用。長通道兩端灰色三角形只占一小部分，短通道占了一大半，閘極需要負責的空乏電荷變少')
# ===== j3 DIBL =====
b='';Y0=150;sc=84;y=lambda e:Y0-e*sc
def hillp(x0,x1,ph,VD,l):
    x=np.linspace(x0-40,x1+44,300);w=x1-x0;s=np.zeros_like(x);o=[]
    for a in x:
        if a<=x0:o.append(0)
        elif a>=x1:o.append(-VD)
        else:
            u=a-x0;v=w-u;o.append(ph-(ph*math.exp(-(u/l)**1.15))-((ph+VD)*math.exp(-(v/l)**1.15))*min(1,u/9))
    return x,np.array(o)
b+=T(124,22,'長通道',a='middle',w=700)+T(372,22,'短通道',a='middle',w=700)
for VD,c,d in((.1,INK,''),(1.05,BLUE,'7 5')):
    x,e=hillp(54,204,1.,VD,15);b+=P([(a,y(v)) for a,v in zip(x,e)],c,2.7,d)
    x,e=hillp(338,410,1.,VD,26);b+=P([(a,y(v)) for a,v in zip(x,e)],c,2.7,d)
    if VD<.5:t1=max(e);xm=x[int(np.argmax(e))]
    else:t2=max(e);xm2=x[int(np.argmax(e))]
b+=L(54,y(0),150,y(0),G,1.1,'3 4')+V2(120,y(0),y(1))+T(127,y(.5),'$qφ_B$ 不變',RED)+T(50,y(0)+19,'S',a='middle')+T(222,y(-1.05)+20,'D',a='middle')+T(320,y(0)+19,'S',a='middle')+T(430,y(-1.05)+20,'D',a='middle')
b+=L(xm,y(t1),470,y(t1),G,1.1,'3 4')+L(xm2,y(t2),470,y(t2),G,1.1,'3 4')+V2(446,y(t2),y(t1))+T(440,y(t1)-8,'$qΔφ_B$',RED,'middle')
b+=T(36,y(-1.05)+8,'黑線：$V_D$ 小',z=14)+T(36,y(-1.05)+28,'藍虛線：$V_D$ 大',BLUE,z=14)
F['j3']=svg(int(y(-1.05)+40),b,'長通道和短通道的導帶。加大汲極電壓時，長通道只有汲極那側下降，山頂不變；短通道連山頂一起降低')
# ===== j4 roll-off =====
b='';yb=220;L_=np.linspace(.75,9,200);X=lambda l:60+l*43;Y=lambda v:yb-v*150;V1=lambda VD:1-(VD+.4)*.8*np.exp(-L_/1.3)-.12*(.9/L_)
b+=A(60,yb,464,yb)+A(60,yb,60,20)+T(66,26,'$V_{th}$')+T(466,yb+20,'通道長度 $L$',a='end')+L(60,Y(1),452,Y(1),G,1.2,'5 4')+T(54,Y(1)+5,'$V_{th0}$',a='end')
for VD,c in((.05,INK),(1.,BLUE)):b+=P([(X(l),Y(v)) for l,v in zip(L_,V1(VD)) if v>.05],c,2.8)
i=int(np.argmin(abs(L_-1.5)));va,vb_=V1(.05)[i],V1(1.)[i];b+=V2(X(1.5),Y(1),Y(va),OR)+T(X(.75),Y(1)-9,'電荷共用，還有少許 DIBL',OR,z=13)+V2(X(1.5),Y(va)+1,Y(vb_),RED)+L(X(1.5)+3,Y((va+vb_)/2),X(2.5),Y(.4),RED,1,'3 3')+T(X(2.55),Y(.36),'DIBL，跟 $V_D$ 成正比',RED,z=13)
b+=T(X(7.1),Y(1)-9,'長通道：$V_{th}$ 和 $L$ 無關',GR,'middle',14)+T(X(4.4),Y(.66),'$V_D$ 小',INK,z=14)+T(X(4.4),Y(.53),'$V_D$ 大',BLUE,z=14)+L(X(3.6),Y(.68),X(4.25),Y(.68),INK,2.6)+L(X(3.6),Y(.55),X(4.25),Y(.55),BLUE,2.6)
F['j4']=svg(yb+30,b,'臨界電壓對通道長度的 roll-off 曲線。長通道是平的，變短時因電荷共用和 DIBL 下降，汲極電壓大時降得更多')
# ===== j5 CLM 與速度飽和 =====
b='';yb=222;X=lambda v:118+v*136;Y=lambda i:yb-i*215;lam=.16
b+=A(112,yb,466,yb)+A(118,yb,118,18)+T(124,26,'$I_D$')+T(468,yb+19,'$V_D$',a='end')
xi=X(-1/lam*.105) if 0 else 30
for u in(.9,1.25):
    vs=u/mm;vv=np.linspace(0,2.45,150);i0=u*u/2/mm
    b+=P([(X(v),Y(float(cur(u,v)))) for v in vv],INK,2.5);i2=i0*1.22
    b+=P([(X(v),Y(i0+(i0*.2)*(v-vs)/(2.45-vs))) for v in vv if v>=vs],BLUE,2.7,'7 5')
b+=T(X(1.5),Y(1.25**2/2/mm)-34,'短通道：$I_D≈I_{D(sat)}(1+λV_D)$',BLUE,'middle',14)+T(X(2.4),Y(1.25**2/2/mm)+19,'長通道：$I_D=I_{D(sat)}$',INK,'end',14)+T(466,Y(.9**2/2/mm)+24,'斜率 $g_d=1/r_o>0$，放大能力變差',RED,'end',14)
F['j5']=svg(yb+28,b,'通道長度調變。長通道飽和後是水平線，短通道飽和後隨汲極電壓往上翹，輸出電阻變小')
# ===== j6 結構 =====
b='';bl=lambda x,y,w,h,c='#fff':R(x,y,w,h,c,BLUE,3)
b+=T(64,22,'平面',a='middle',w=700)+R(14,44,100,30,GAT)+R(14,76,100,104,SIF)+L(14,76,114,76,BLUE,4)+T(64,63,'閘極',a='middle',z=13,halo=False)+T(64,98,'通道',BLUE,'middle',13)+T(64,148,'管不到的矽',OR,'middle',13)+T(64,202,'閘極一面',a='middle',z=14)
b+=T(184,22,'UTB-SOI',a='middle',w=700)+R(134,44,100,30,GAT)+bl(134,77,100,14)+R(134,93,100,42,OXF)+R(134,135,100,45,SIF)+T(184,63,'閘極',a='middle',z=13,halo=False)+T(184,119,'埋入氧化層',a='middle',z=12,halo=False)+T(184,162,'基板',a='middle',z=13,halo=False)+T(184,202,'矽做到很薄',a='middle',z=14)
b+=T(300,22,'FinFET',a='middle',w=700)+R(254,44,92,86,GAT)+R(254,130,92,20,OXF)+R(254,150,92,30,SIF)+bl(290,62,20,68)+R(290,131,20,19,SIF,INK,1.2)+T(270,90,'閘極',a='middle',z=12,halo=False)+T(300,202,'包三面',a='middle',z=14)+H2(290,310,98,INK)+T(314,103,'$W_{fin}$',z=12,halo=False)
b+=T(416,22,'GAA',a='middle',w=700)+R(366,44,100,136,GAT)+''.join(bl(386,y_,60,16) for y_ in(66,104,142))+T(416,59,'閘極',a='middle',z=13,halo=False)+T(416,202,'四面全包',a='middle',z=14)
b+=T(240,232,'切面垂直電流方向，電流朝你流出來。藍框是通道，外面都有一層閘極氧化層。',GR,'middle',13)
F['j6']=svg(244,b,'四種結構切面：平面只有一面閘極，UTB-SOI 把矽做薄並墊氧化層，FinFET 閘極包三面，GAA 奈米片閘極四面全包')
# ===== k1 2026 第 1 題 =====
b='';sc=62
def q1(ox,y0,mode,t,nm=1):
    xg,x0,xs,xe=ox,ox+36,ox+84,ox+190;Vf=-.5
    if mode=='ok':bb,d=band(y0,sc,0,Vf,xg,x0,xs,xe,80,names=False,ev=False,ei=False)
    elif mode=='flat':bb,d=band(y0,sc,0,0,xg,x0,xs,xe,80,names=False,ev=False,ei=False)
    else:
        Vs=Vs_of(.5);xx,v=prof(Vs);Y=lambda e:y0-e*sc;tp=Ec+CHI-CHO
        bb=P([(x0,Y(0)),(x0,Y(tp-.15)),(xs,Y(tp-.15)),(xs,Y(Ec-Vs))],INK,2.6)+P([(xs+a*80,Y(Ec-q)) for a,q in zip(xx,v) if xs+a*80<xe]+[(xe,Y(Ec))],INK,2.6)+L(xg,Y(0),x0,Y(0),PU,3)+L(xs,Y(0),xe,Y(0),PU,2.4);d=dict(Y=Y)
    Y=d['Y'];return bb+T(ox+106,y0+32,t,a='middle',z=14)+T(xe+3,Y(Ec)+5,'$E_c$',z=14)+T(xe+3,Y(0)+5,'$E_{Fp}$',PU,z=14)+(T(xg-3,Y(0)+5,'$E_{Fm}$',PU,'end',13) if nm else ''),d
o,d=q1(140,160,'bad','題目的圖');b+=o+T(200,d['Y'](Ec+CHI-CHO-.15)-9,'平：沒有電場',RED,'middle',14)+T(234,d['Y'](Ec)-12,'彎：有電場',RED,z=14)
o,_=q1(34,372,'flat','$φ_{ms}=0$：兩邊都平');b+=o;o,_=q1(262,372,'ok','$φ_{ms}<0$：兩邊都斜',0);b+=o
F['k1']=svg(418,b,'2026 第 1 題。上面是題目的錯誤能帶圖，氧化層平但矽彎。下面是兩種修正：功函數差為零時都平，小於零時氧化層和矽都斜')
