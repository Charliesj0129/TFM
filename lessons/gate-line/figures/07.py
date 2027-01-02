random.seed(21)
sm=lambda u:3*u*u-2*u**3
# ===== m2 大氣 =====
b='';yb=226;H=46
def atm(x0,x1,base,top,col,n,r,shape):
    o=''
    for _ in range(n):
        for _t in range(60):
            x=random.uniform(x0,x1);y=base-random.expovariate(1/H)
            if y<top:continue
            if y<shape(x)-4:o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}"/>';break
    return o
mt=lambda x:yb-118*math.exp(-((x-178)/26)**2)
pm=[(x,mt(x)) for x in np.linspace(96,232,80)]
b+=T(120,22,'山邊的空氣',a='middle',w=700)+T(366,22,'山邊的電子',a='middle',w=700)
b+=atm(24,232,yb,40,'#7f8794',150,2.1,lambda x:mt(x) if x>96 else yb)+FL(pm,[(96,yb),(232,yb)],'#c9cdd6')+P(pm,INK,2.4)+L(20,yb,234,yb,INK,2.4)
b+=A(20,yb,20,44,GR)+T(26,50,'高度 $h$',GR,z=14)+L(30,yb-118,206,yb-118,RED,1.3,'5 4')+T(36,yb-126,'這一層剩多少？',RED,z=14)
hl=lambda x:yb-118*(sm(min(1,max(0,(x-330)/30))))
pe=[(x,hl(x)) for x in np.linspace(262,452,90)]
b+=atm(266,330,yb,40,BLUE,120,2.3,lambda x:yb)+atm(362,452,yb-118,40,BLUE,9,2.3,lambda x:yb-118)+P(pe,INK,2.8)+A(262,yb,262,44,GR)+T(268,50,'能量',GR,z=14)+L(268,yb-118,360,yb-118,RED,1.3,'5 4')+V2(312,yb,yb-118)+T(318,yb-52,'$qφ_B$',RED)+T(456,yb-112,'$E_c$',z=14)
b+=T(120,yb+26,'密度 $∝$ exp($-mgh/kT$)',a='middle')+T(366,yb+26,'密度 $∝$ exp($-qφ_B/kT$)',a='middle')
F['m2']=svg(yb+42,b,'左邊是山邊的空氣，越高越稀。右邊是能帶圖上的電子，越過山頂高度的越少。兩邊是同一條指數規律')
# ===== m1 兩個接點 =====
b=''
def two(oy,VA,t,note):
    y0=oy+138;s=78;h=.95;o=T(12,oy+20,t,w=700)
    pr=[(40,y0),(120,y0)]+[(120+34*u,y0-h*s*sm(u)) for u in np.linspace(0,1,16)]+[(300,y0-h*s)]+[(300+34*u,y0-h*s+(h+VA)*s*sm(u)) for u in np.linspace(0,1,20)]+[(440,y0+VA*s)]
    yd=y0+VA*s
    o+=R(40,y0+6,78,28,'#dfe9fb','none',0)+R(338,yd+6,102,28,'#dfe9fb','none',0)+P(pr,INK,2.8)+L(40,y0+6,118,y0+6,PU,2.4)+L(338,yd+6,440,yd+6,PU,2.4)+T(34,y0+12,'$μ_1$',PU,'end')+T(446,yd+12,'$μ_2$',PU)
    o+=T(78,y0+54,'B 接點：填滿到 $μ_1$',a='middle',z=14)+T(388,yd+54,'A 接點：填滿到 $μ_2$',a='middle',z=14)
    yt=y0-h*s-13;o+=A(150,yt,304,yt,BLUE,3.2,s=9)
    if VA==0:o+=A(304,yt-15,150,yt-15,BLUE,3.2,s=9)
    else:o+=A(304,yt-15,262,yt-15,BLUE,1.2,d='3 3')
    return o+T(320,yt-4,note,BLUE,z=14),y0
o,_=two(0,0,'$V_A=0$：兩邊主張相同','來回一樣多，淨電流是零');b+=o+L(20,210,460,210,'#d5d8de',1.2)
o,y0=two(212,.72,'$V_A>0$：$μ_2$ 比 $μ_1$ 低 $qV_A$','只剩往 A 的這一邊');b+=o
b+=V2(140,y0,y0-.95*78)+T(147,y0-30,'$qφ_B$',RED)+L(150,y0+6,330,y0+6,PU,1.1,'4 4')+V2(326,y0+6,y0+.72*78+6)+T(320,y0+42,'$qV_A$',RED,'end')
F['m1']=svg(468,b,'兩個接點的看法。沒有電壓時兩邊電化學位能一樣高，翻過山頂的電子來回相同；加電壓後另一邊的電子要爬更高的山，只剩單向')
# ===== m3 壓力平衡 =====
b=''
def pr3(ox,t,ion_,el,sub):
    w=142;o=T(ox+w/2,22,t,a='middle',w=700)+R(ox,40,16,150,GAT)+R(ox+16,40,16,150,OXF,BLUE)+R(ox+32,40,w-32,150,DEPF)
    xe=ox+32
    for i in range(ion_):
        for j in range(4):o+=IO(xe+27+i*17.5,62+j*36,5.2)+f'<path d="M{xe+21+i*17.5} {70+j*36}h12" stroke="{GR}" stroke-width="1.6"/>'
    for k in range(el):o+=EL(xe+random.uniform(5,9+4*(el>20)),random.uniform(46,184),3)
    return o+T(ox+w/2,210,sub,a='middle',z=14)
b+=pr3(8,'空乏',4,0,'離子撐住')+pr3(169,'剛到強反轉',5,9,'離子還是主力')+pr3(330,'再強一點',5,44,'電子撐住多出來的')
for ox,w1,w2 in((8,70,0),(169,104,6),(330,138,62)):pass
yb=336;b+=T(8,246,'拉力 $½ε_sℰ_s^2$ 由誰撐？',w=700)
for ox,a_,c_ in((26,42,0),(187,62,4),(348,64,44)):
    b+=A(ox+8,yb,ox+8,yb-a_-c_,RED,4,s=9)+R(ox+34,yb-a_,44,a_,OF,OR,1.4)+(R(ox+34,yb-a_-c_,44,c_,BF,BLUE,1.4) if c_ else '')+L(ox-8,yb,ox+108,yb,INK,1.8)
    b+=T(ox+84,yb-a_/2+5,'$qN_AV_s$',OR,z=13)
    if c_>10:b+=T(ox+84,yb-a_-c_/2+5,'$kTn_s$',BLUE,z=13)
b+=T(26,yb+22,'拉力',RED,z=14)+T(60,yb+22,'支撐',z=14)+T(240,yb+48,'離子有晶格抓著（灰色短線），電子沒有，只能擠在牆邊用氣壓頂回去。',GR,'middle',13)
F['m3']=svg(yb+62,b,'電場把矽裡的負電往閘極拉。空乏時由釘在晶格上的離子撐住，強反轉時多出來的拉力由表面電子的氣壓撐住')
# ===== m4 電容搶表面電位 =====
b='';x0=40
def cap(x,y,c,w=46,var=False):
    o=L(x-w/2,y-5,x+w/2,y-5,c,3.2)+L(x-w/2,y+5,x+w/2,y+5,c,3.2)
    return o+(A(x-w/2+4,y+17,x+w/2-2,y-19,c,1.4) if var else '')
gnd=lambda x,y:L(x-15,y,x+15,y)+L(x-9,y+6,x+9,y+6)+L(x-3,y+12,x+3,y+12)
b+=T(100,22,'結構',a='middle',w=700)+T(300,22,'同一件事畫成電路',a='middle',w=700)
b+=R(32,46,136,26,GAT)+R(32,72,136,30,OXF,BLUE)+R(32,102,136,74,DEPF)+R(32,176,136,44,SIF)+L(32,102,168,102,RED,2.6)+T(100,65,'閘極 $V_G$',a='middle',z=14,halo=False)+T(100,93,'氧化層',a='middle',z=14,halo=False)+T(100,145,'空乏區',OR,'middle',14,halo=False)+T(100,203,'中性區',a='middle',z=14,halo=False)
b+=V2(182,72,102,BLUE)+T(188,92,'$d_{ox}$',BLUE,z=14)+V2(182,102,176,OR)+T(188,144,'$W_D$',OR,z=14)
xc=296;b+=D(xc,46,INK,5)+T(xc+12,51,'$V_G$')+L(xc,46,xc,69)+cap(xc,74,BLUE)+L(xc,79,xc,102)+D(xc,108,RED,6)+T(xc+13,113,'$V_s$',RED,z=17)+L(xc,114,xc,139)+cap(xc,145,OR,46,True)+L(xc,150,xc,198)+gnd(xc,198)
b+=T(xc+34,79,'$C_{ox}=ε_{ox}/d_{ox}$',BLUE)+T(xc+36,150,'$C_s=ε_s/W_D$',OR)+L(168,102,xc-10,107,RED,1.1,'4 4')+T(xc+34,172,'會隨 $V_s$ 變，所以畫箭頭',GR,z=13)
b+=T(240,250,'$C_{ox}$ 往上拉，$C_s$ 往下拉，$V_s$ 只分到 $C_{ox}/(C_{ox}+C_s)=1/m$',a='middle')
F['m4']=svg(266,b,'表面電位夾在氧化層電容和半導體電容中間。氧化層電容接閘極，半導體電容接基板，兩個電容分壓決定表面電位')
# ===== m5 反轉層厚度 =====
b='';yb=226;X=lambda x:150+x*74;xx=np.linspace(0,4,200);cl=np.exp(-xx/.42)*1.;qu=(xx**2)*np.exp(-xx/.5);qu=qu/np.trapezoid(qu,xx)*np.trapezoid(cl,xx);Y=lambda n:yb-n*165
b+=R(96,36,X(0)-96,yb-36,OXF,'none',0)+R(50,36,46,yb-36,GAT,'none',0)+T(73,54,'閘極',a='middle',z=13,halo=False)+T(123,54,'氧化層',a='middle',z=13,halo=False)+L(X(0),30,X(0),yb,INK,2.2)+A(X(0),yb,464,yb)+T(466,yb+34,'離表面 $x$（nm）',a='end',z=14)+T(X(0)+8,28,'電子密度 $n(x)$')
for k in range(5):b+=L(X(k),yb,X(k),yb+5)+T(X(k),yb+19,str(k),a='middle',z=13)
b+=FL([(X(a),Y(v)) for a,v in zip(xx,qu)],[(X(0),yb),(X(4),yb)],BF,.55)+P([(X(a),Y(v)) for a,v in zip(xx,cl)],G,2.4,'6 4')+P([(X(a),Y(v)) for a,v in zip(xx,qu)],BLUE,3)
pk=Y(max(qu));b+=L(X(1),pk,X(1),yb,RED,1.2,'4 4')+T(X(.34),Y(.62),'當成粒子：貼在表面',GR,z=14)+T(X(1.45),Y(.33),'當成波：牆上是零，',BLUE,z=14)+T(X(1.45),Y(.33)+19,'最濃的地方在 1 nm 附近',BLUE,z=14)
b+=H2(X(0),X(1),yb-10,RED)+A(96,yb+44,X(1),yb+44,BLUE,1.6,True)+T((96+X(1))/2,yb+62,'等效厚度 $d_{ox}+0.3$ nm',BLUE,'middle',14)+L(96,yb,96,yb+48,G,1,'3 3')+L(X(1),yb+22,X(1),yb+48,G,1,'3 3')
F['m5']=svg(yb+74,b,'反轉層電子的分布。古典算法電子貼在表面，考慮波動性後表面密度為零，最濃處離表面約一奈米，等於氧化層多了零點三奈米')
# ===== m6 氧化層電荷的位置 + 浮閘 =====
b=''
def qo(ox,fx,t):
    w=190;x0=ox+34;x1=ox+134;yb=78;o=T(ox+w/2,20,t,a='middle',w=700,z=14)
    o+=R(ox+6,30,28,46,GAT)+R(x0,30,100,46,OXF,BLUE)+R(x1,30,50,46,DEPF);xq=x0+100*fx
    for j in range(3):o+=PL(xq,39+j*14,RED,4)
    for j in range(3):
        k=(j+.5)/3<fx
    nS=round(4*fx);nG=4-nS
    for j in range(4):
        y=36+j*11.5
        o+=(A(xq+6,y,x1-1,y,GR,1.2,s=5) if j<nS else A(xq-6,y,x0+1,y,GR,1.2,s=5))+(EL(x1+6,y,3.4) if j<nS else EL(x0-6,y,3.4))
    o+=T(ox+20,92,'閘極',a='middle',z=12)+T((x0+x1)/2,92,'氧化層',a='middle',z=12)+T(x1+26,92,'矽',a='middle',z=12)+H2(x0,xq,104,RED)+T((x0+xq)/2,121,'$x$',RED,'middle',14)+L(x0,98,x0,108,G,1)+L(xq,98,xq,108,G,1)
    return o
b+=qo(20,.95,'$Q_{ox}$ 靠近矽：影響最大')+qo(262,.28,'$Q_{ox}$ 靠近閘極：影響小')+T(240,146,'正電的電場線兩邊分。分給矽的越多，平帶電壓移得越遠。',GR,'middle',13)+L(16,160,464,160,'#d5d8de',1.2)
y0=196;b+=T(112,184,'浮閘記憶體',a='middle',w=700)+R(20,y0+94,190,66,SIF)+R(20,y0+94,44,26,'#cfe0fb')+R(166,y0+94,44,26,'#cfe0fb')+R(54,y0+84,122,10,OXF,BLUE)+R(54,y0+52,122,32,'#e8e1f5',PU)+R(54,y0+40,122,12,OXF,BLUE)+R(54,y0+8,122,32,GAT)
b+=T(115,y0+29,'控制閘極',a='middle',z=13,halo=False)+T(115,y0+149,'p 型矽',a='middle',z=13,halo=False)+T(42,y0+112,'S',a='middle',z=13,halo=False)+T(188,y0+112,'D',a='middle',z=13,halo=False)+T(115,y0+80,'浮閘，四面絕緣',PU,'middle',12,halo=False)
for i in range(6):b+=EL(68+i*19,y0+60,3.8)
ax,ay=262,y0+146;b+=A(ax,ay,464,ay)+A(ax,ay,ax,y0-6)+T(ax+6,y0+4,'$I_D$')+T(466,ay-8,'$V_G$',a='end')
for dx,c,t in((34,G,'沒存'),(112,BLUE,'存了電子')):b+=P([(ax+dx+u,ay-.018*u*u) for u in np.linspace(0,76,30)],c,2.8)+T(ax+dx+(20 if dx<50 else 46),ay-112,t,c if c==BLUE else GR,'middle',14)+T(ax+dx,ay+18,'$V_{th}$' if dx<50 else "$V_{th}'$",c if c==BLUE else GR,'middle',14)
b+=H2(ax+34,ax+112,ay-26,RED)+L(ax+74,ay-76,ax+74,ay,OR,1.3,'4 4')+T(ax+78,ay+34,'在這裡讀：有電流或沒電流',OR,'middle',13)
F['m6']=svg(y0+190,b,'上排是氧化層電荷在不同位置時電場線怎麼分。下排是浮閘記憶體剖面和兩條轉移曲線，存了電子以後臨界電壓右移')
# ===== m7 操作區地圖 =====
b='';X=lambda g:58+g*330;Y=lambda d:266-d*230;vt0=.24;me=1.3;yt=Y(1)
b+=f'<path d="M{X(0)} {yt}H{X(vt0)}V{Y(0)}H{X(0)}Z" fill="#f3ecf9"/><path d="M{X(vt0)} {yt}H{X(1)}V{Y((1-vt0)/me)}L{X(vt0)} {Y(0)}Z" fill="#eef4fd"/><path d="M{X(vt0)} {Y(0)}L{X(1)} {Y((1-vt0)/me)}V{Y(0)}Z" fill="{DEPF}"/>'
b+=A(X(0),Y(0),452,Y(0))+A(X(0),Y(0),X(0),14)+T(X(0)+6,22,'$V_D$')+T(456,Y(0)+19,'$V_G$',a='end')+L(X(1),yt,X(1),Y(0),G,1.2,'4 4')+L(X(0),yt,X(1),yt,G,1.2,'4 4')+T(X(1),Y(0)+19,'$V_{DD}$',a='middle')+T(X(0)-6,yt+5,'$V_{DD}$',a='end')+T(X(vt0),Y(0)+19,'$V_{th}$',a='middle')+L(X(vt0),yt,X(vt0),Y(0),INK,1.6)
b+=L(X(vt0),Y(0),X(1),Y(1-vt0),G,1.8,'6 4')+L(X(vt0),Y(0),X(1),Y((1-vt0)/me),OR,3)+T(X(1)+6,Y(1-vt0)+5,'$m=1$',GR,z=14)+T(X(1)+6,Y((1-vt0)/me)+5,'$m>1$',OR,z=14)
b+=T(X(vt0/2),Y(.52),'次臨',PU,'middle',14,700)+T(X(vt0/2),Y(.52)+18,'界區',PU,'middle',14,700)+T(X(.44),Y(.69),'飽和區',BLUE,'middle',16,700)+T(X(.44),Y(.69)+20,'電流源',BLUE,'middle',13)+T(X(.79),Y(.17),'三極管區',OR,'middle',16,700)+T(X(.79),Y(.17)+20,'可調電阻',OR,'middle',13)
b+=T(X(.64),Y(.47),'$V_{D(sat)}=(V_G-V_{th})/m$',OR,'middle',14,r=-28)
b+=A(X(.02),Y(.93),X(.96),Y(.93),RED,1.8)+T(X(.62),Y(.93)+17,'轉移曲線，$V_D$ 大：次臨界→飽和',RED,'middle',13)+A(X(.02),Y(.045),X(.96),Y(.045),RED,1.8)
b+=T(X(.48),Y(0)+40,'$V_D$ 很小時走最下面那條箭頭：次臨界→線性區',RED,'middle',13)
F['m7']=svg(316,b,'以閘極電壓為橫軸、汲極電壓為縱軸的操作區地圖。次臨界、飽和、三極管三區由臨界電壓和飽和電壓線分開，m 大於一時飽和區變大')
# ===== m8 山頂數電子 =====
b='';Y0=96;s=70;x0,x1=96,344;y=lambda e:Y0-e*s
def prf(VD):
    xs=np.linspace(44,440,260);o=[];vs=.55
    for x in xs:
        if x<x0-26:e=0
        elif x<x0:e=.2*sm((x-x0+26)/26)
        else:
            u=(x-x0)/(x1-x0);V=min(VD,vs)
            if u<.9:
                v=u/.9 if VD>=vs else u/.9;k=1-math.sqrt(max(0,1-v*(1-(1-V/vs)**2))) ;e=.2-vs*k
            elif VD>vs:
                w=min(1,(u-.9)/.14);e=.2-vs-(VD-vs+.2)*sm(w)
            else:e=.2-V-.2*sm(min(1,(u-.9)/.14))
        o.append((x,y(e)))
    return o
for VD,c,w_,d in((.22,GR,2,''),(.55,INK,2.6,''),(1.0,BLUE,2.4,'7 4'),(1.5,BLUE,2.4,'2 5')):b+=P(prf(VD),c,w_,d)
for _ in range(30):b+=EL(random.uniform(46,74),Y0-4-random.expovariate(1/7),2.8)
b+=R(x0-9,y(.2)-22,22,34,'none',RED,2)+T(x0+4,y(.2)-32,'只在這裡數電子',RED,'middle',15,700)+T(58,Y0+21,'源極 S',a='middle',z=14)+T(36,Y0+5,'$E_c$',a='end')
b+=T(394,y(-.22)-6,'$V_D$ 小',GR,z=14)+T(394,y(-.55)-6,'$V_{D(sat)}$',z=14)+T(394,y(-1.)-6,'更大',BLUE,z=14)+T(394,y(-1.5)-6,'再更大',BLUE,z=14)
b+=T(206,y(.2)-4,'這一段的坡，到 $V_{D(sat)}$ 以後不再變',INK,'start',13).replace('x="206.0"','x="182.0"')+T(196,y(-1.06),'多出來的 $V_D$ 全掉在瀑布，',BLUE,'middle',14)+T(196,y(-1.06)+19,'上游不知道',BLUE,'middle',14)
ybb=256;b+=T(24,ybb+10,'數量 $|Q_n(0)|=C_{ox}(V_G-V_{th})$，只聽閘極的',RED,z=14)+T(24,ybb+32,'速度 $v(0)$，只看旁邊那段坡',RED,z=14)
F['m8']=svg(ybb+44,b,'沿通道的導帶，四種汲極電壓。源極旁的山頂高度都相同，超過飽和電壓以後山頂旁的坡不再改變，多的電壓全落在汲極端的陡降')
# ===== m9 山頂接四個電容 =====
b='';xh,yh=236,150
hp=[(40,214)]+[(40+u*104,214) for u in (0,1)]+[(144+92*u,214-64*sm(u)) for u in np.linspace(0,1,20)]+[(236+120*u,150+140*sm(u)) for u in np.linspace(0,1,24)]+[(440,290)]
b+=P(hp,INK,2.8)+D(xh,yh,RED,7)+T(90,234,'源極 S',a='middle',z=14)+T(404,310,'汲極 D',a='middle',z=14)+T(xh-12,yh-12,'山頂 $V_s$',RED,'end')
b+=L(xh,20,xh,66)+cap(xh,72,BLUE,52)+L(xh,77,xh,yh-7)+T(xh+34,78,'$C_{ox}$',BLUE,z=17)+T(xh+12,30,'閘極 $V_G$')
hc=lambda x,y,c:L(x-5,y-22,x-5,y+22,c,3.2)+L(x+5,y-22,x+5,y+22,c,3.2)
b+=L(xh+7,yh,330,yh)+hc(336,yh,RED)+L(341,yh,420,yh)+D(422,yh,INK,5)+T(336,yh-30,'$C_d$：通道越短越大',RED,'middle',15)+T(430,yh+24,'$V_D$',a='middle')
b+=L(xh,yh+7,xh,250)+cap(xh,256,OR,46)+L(xh,261,xh,284)+gnd(xh,284)+T(xh+30,263,'$C_s$',OR,'start',17)+T(xh-26,300,'基板',a='end',z=14)
b+=L(xh,232,172,232,GR,1.4)+L(172,232,172,250,GR,1.4)+cap(172,256,GR,30)+L(172,261,172,284,GR,1.4)+L(158,284,186,284,GR,1.4)+T(152,262,'$C_{it}$',GR,'end')
F['m9']=svg(322,b,'沿通道的山頂接著四個電容：往上是接閘極的 Cox，往右是接汲極的 Cd，往下是接基板的 Cs 和界面缺陷的 Cit')
# ===== m10 離閘極最遠的路 =====
b=''
def xsec(ox,thin,t):
    w=218;y=70;o=T(ox+w/2,20,t,a='middle',w=700)+R(ox+64,32,90,26,GAT)+R(ox+64,58,90,12,OXF,BLUE)
    dp=124 if not thin else 26
    o+=R(ox,y,w,150 if not thin else 26,SIF)+(R(ox,y+26,w,58,OXF,BLUE)+R(ox,y+84,w,66,SIF) if thin else '')
    o+=R(ox,y,64,72 if not thin else 26,'#cfe0fb')+R(ox+154,y,64,72 if not thin else 26,'#cfe0fb')
    o+=T(ox+30,y+(40 if not thin else 18),'S',a='middle',z=14,halo=False)+T(ox+188,y+(40 if not thin else 18),'D',a='middle',z=14,halo=False)+T(ox+109,50,'閘極',a='middle',z=13,halo=False)
    o+=A(ox+66,y+7,ox+152,y+7,BLUE,2.2)
    return o
b+=xsec(8,0,'厚的矽')+xsec(254,1,'薄的矽')
b+=A(74,130,160,130,RED,3)+T(117,162,'這條路離閘極最遠，',RED,'middle',13)+T(117,180,'最關不住',RED,'middle',13)+V2(117,72,126,GR,1.3)
b+=T(363,128,'底下換成絕緣體',a='middle',z=13,halo=False)+T(363,190,'基板',a='middle',z=13,halo=False)+T(363,244,'那條路不見了',RED,'middle',14)+T(117,244,'表面關了，底下還在漏',RED,'middle',14)
F['m10']=svg(260,b,'厚矽和薄矽的短通道剖面。厚矽中離閘極最遠的深處有漏電路徑，把矽做薄、底下換成絕緣體後那條路就消失')
# ===== m11 結構對策、IB、GIDL =====
b=T(240,20,'源極和汲極怎麼改',a='middle',w=700);ys=104
b+=R(24,ys,432,108,SIF)
b+=f'<path d="M24 {ys}H176V{ys+18}H132V{ys+56}H24Z" fill="#cfe0fb" stroke="{INK}" stroke-width="1.6"/><path d="M456 {ys}H304V{ys+18}H348V{ys+56}H456Z" fill="#cfe0fb" stroke="{INK}" stroke-width="1.6"/>'
b+=f'<path d="M176 {ys}q16 14 4 32q-20 14 -44 8V{ys+18}H176Z" fill="{OF}" stroke="{OR}" stroke-width="1.4"/><path d="M304 {ys}q-16 14 -4 32q20 14 44 8V{ys+18}H304Z" fill="{OF}" stroke="{OR}" stroke-width="1.4"/>'
b+=R(166,ys-10,148,10,OXF,BLUE)+R(166,ys-58,148,48,GAT)+f'<path d="M166 {ys}V{ys-58}q-30 14 -34 58Z" fill="#e9ebf0" stroke="{INK}" stroke-width="1.4"/><path d="M314 {ys}V{ys-58}q30 14 34 58Z" fill="#e9ebf0" stroke="{INK}" stroke-width="1.4"/>'
b+=T(240,ys-29,'閘極',a='middle',halo=False)+T(72,ys+34,'n⁺ S',a='middle',halo=False)+T(408,ys+34,'n⁺ D',a='middle',halo=False)+T(240,ys+84,'p 型基板，淡摻雜',a='middle',z=14,halo=False)
b+=L(140,ys-30,96,ys-50,INK,1.1)+T(92,ys-50,'側壁 spacer',a='end',z=13)+L(330,ys+8,392,ys-22,INK,1.1)+T(394,ys-24,'LDD：淡而淺',z=13)+L(300,ys+30,268,ys+50,OR,1.1)+T(240,ys+62,'halo：這裡加摻',OR,'middle',13)
yb=424;b+=T(118,250,'熱載子的基體電流',a='middle',w=700,z=14)+A(40,yb,220,yb)+A(40,yb,40,266)+T(46,276,'log $I$',z=14)+T(222,yb+18,'$V_G$',a='end',z=14)
g=np.linspace(0,1,80);b+=P([(40+168*v,yb-20-118*(1-math.exp(-v*6))) for v in g],BLUE,2.6)+T(206,yb-142,'$I_D$',BLUE,'end')
for A_,dd in((88,''),(62,'6 4')):b+=P([(40+168*v,yb-6-A_*(math.sin(math.pi*min(1,(v*1.02)**.72))**.9 if v<.98 else 0)) for v in g if v<.97],RED,2.4,dd)
b+=T(128,yb-104,'$I_B$，$V_D$ 大',RED,'middle',13)+T(124,yb-44,'$V_D$ 小',RED,'middle',13)
xo=330;b+=T(366,250,'GIDL 讓左端翹起來',a='middle',w=700,z=14)+A(262,yb,464,yb)+A(xo,yb,xo,266)+T(xo+6,276,'log $I_D$',z=14)+T(466,yb+18,'$V_G$',a='end',z=14)+T(xo,yb+18,'0',a='middle',z=13)
f=lambda v:np.log10(10**(-5.2+v*9.)*1/(1+10**(-5.2+v*9.)/10**(-.4))+10**(-4.7-v*7.5));vv=np.linspace(-.28,.62,90);b+=P([(xo+v*196,yb-22-(f(v)+5.2)*26) for v in vv],BLUE,2.8);b+=P([(xo+v*196,yb-22-(-5.2+v*9.+5.2)*26) for v in np.linspace(-.05,.02,5)],G,1.4,'4 3')
b+=D(xo,yb-22-(f(0)+5.2)*26,RED)+T(xo+10,yb-14-(f(0)+5.2)*26,'$I_{off}$',RED,z=14)+T(266,yb-100,'GIDL',OR,z=14)+T(xo+66,yb-64,'次臨界',PU,z=14)
F['m11']=svg(yb+32,b,'上圖是 LDD、halo 佈植和側壁的結構。左下是基體電流隨閘極電壓先升後降。右下是閘極引發汲極漏電讓轉移曲線左端上翹')
# ===== m12 多短才算短 =====
b='';yb=184
def ax3(ox,t,xl,yl):return T(ox+66,20,t,a='middle',w=700,z=14)+A(ox,yb,ox+142,yb)+A(ox,yb,ox,40)+T(ox+6,50,yl,z=14)+T(ox+142,yb+19,xl,a='end',z=14)
o=ax3(18,'看電流','$1/L$','$I_D/W$');xc=18+78
b+=o+L(18,yb,18+124,yb-118,G,1.5,'5 4')+P([(18+124*u,yb-118*u*(1-(.26*max(0,(u-.5)/.5)**1.5))) for u in np.linspace(0,1,40)],BLUE,2.8)+L(18+88,yb-90,18+88,yb,RED,1.2,'4 4')+T(18+84,yb-104,'差 10%',RED,'end',13)
o=ax3(170,'看臨界電壓','$L$','$V_{th}$');l=np.linspace(.12,1,60);b+=o+L(170,yb-96,306,yb-96,G,1.3,'5 4')
for k,c in((.22,INK),(.5,BLUE)):b+=P([(170+130*v,yb-96*(1-k*2.2*math.exp(-v/.16))) for v in l],c,2.6)
b+=L(170+62,yb-106,170+62,yb,RED,1.2,'4 4')+T(170+66,yb-14,'開始掉',RED,z=13)+T(214,yb-44,'$V_D$ 大',BLUE,z=13)
o=ax3(326,'經驗式的線','$γ$','$L_{min}$');b+=o+f'<path d="M326 {yb}L326 {yb-22}L454 {yb-112}V{yb}Z" fill="{DEPF}"/>'+L(326,yb-22,454,yb-112,OR,2.8)+T(360,yb-94,'長通道',BLUE,'middle',14)+T(410,yb-24,'短通道',OR,'middle',14,halo=False)+T(420,yb-120,'$0.9γ^{1/3}$',OR,'middle',14)+A(326,yb,468,yb)
F['m12']=svg(yb+32,b,'判斷短通道的三種方法：電流對一除以 L 偏離直線百分之十、臨界電壓開始下降、以及最短長度等於零點九乘 gamma 的三分之一次方')
