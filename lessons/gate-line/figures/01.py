random.seed(3)
# ===== a1 n+pn+ =====
b='';yb=44
b+=R(60,yb,80,46,'#cfe0fb')+R(140,yb,200,46,DEPF)+R(340,yb,80,46,'#cfe0fb')
b+=T(100,yb+29,'n⁺',a='middle',z=17,halo=False)+T(240,yb+20,'p（摻雜 $N_A$）',a='middle',halo=False)+T(380,yb+29,'n⁺',a='middle',z=17,halo=False)
b+=L(40,yb+23,60,yb+23)+L(420,yb+23,440,yb+23)+T(34,yb+18,'B',a='end',w=700)+T(34,yb+37,'0 V',GR,'end',13)+T(446,yb+18,'A',w=700)+T(446,yb+37,'$V_A$',RED)
b+=L(164,yb,164,yb+46,OR,1.4,'4 4')+L(290,yb,290,yb+46,OR,1.4,'4 4')+H2(140,340,yb-12,INK)+T(240,yb-18,'$L$',a='middle')
b+=T(152,yb+41,'空乏區',OR,'middle',11)+T(315,yb+41,'空乏區變寬',OR,'middle',12)
# 能帶
Y0=262;sc=92;Ecn=-.02;Ecp=.86;VA=.62
def sg(x,x0,x1):
    t=np.clip((x-x0)/(x1-x0),0,1);return t*t*(3-2*t)
xsn=np.linspace(60,420,200)
e0=Ecn+(Ecp-Ecn)*(sg(xsn,132,168)-sg(xsn,312,348))
e1=Ecn+(Ecp-Ecn)*(sg(xsn,132,164))-(Ecp-Ecn+VA)*(sg(xsn,288,350))
Yc=lambda e:Y0-e*sc*1.0
Eg=1.12*.95
b+=P([(x,Yc(e)) for x,e in zip(xsn,e0)],G,2,'6 5')+P([(x,Yc(e)) for x,e in zip(xsn,e1)],INK,2.8)+P([(x,Yc(e-Eg)) for x,e in zip(xsn,e1)],INK,2)
yF=Yc(Ecn+.06);yFp=Yc(Ecp-Eg+.14)
b+=L(60,yF+14,420,yF+14,PU,0) # 佔位
b+=L(60,Yc(0)+4,290,Yc(0)+4,PU,1.8,'8 4')+L(350,Yc(-VA)+4,420,Yc(-VA)+4,PU,1.8,'8 4')
for _ in range(26):
    x=random.uniform(64,126);y=Yc(0)-4-random.expovariate(1/9);b+=EL(x,y,2.9)
for _ in range(26):
    x=random.uniform(364,418);y=Yc(-VA)-4-random.expovariate(1/7);b+=EL(x,y,2.9)
b+=EL(118,Yc(.5),2.9)+EL(104,Yc(.66),2.9)
b+=T(426,Yc(-VA-.02)-8,'$E_c$')+T(426,Yc(-VA)+14,'$E_{Fn}$',PU)+T(426,Yc(-VA-.02-Eg)+5,'$E_v$')+T(54,Yc(0)-4,'$E_c$',a='end')+T(54,Yc(0)+14,'$E_F$',PU,'end')+T(54,Yc(-Eg)+5,'$E_v$',a='end')
b+=L(140,Yc(0),196,Yc(0),G,1.2,'3 4')+V2(186,Yc(.02),Yc(Ecp)+2)+T(193,Yc(.44)+5,'$qV_{bi}$',RED)
b+=L(350,Yc(0),404,Yc(0),G,1.2,'3 4')+V2(356,Yc(0),Yc(-VA)-1)+T(363,Yc(-.2)+4,'$qV_A$',RED)
b+=T(238,Yc(Ecp)-10,'山頂：$V_A$ 動不到它',a='middle')+T(412,Yc(.1)-20,'沒加電壓時',GR,'end',13)
b+=A(20,Y0+60,20,Yc(Ecp)+8,GR)+T(8,Yc(Ecp)-4,'電子能量',GR,z=13)
b+=T(60,Yc(-VA-Eg)+34,'藍點：$E_c$ 裡的電子。灰虛線：熱平衡。黑線：A 加 $V_A$。',GR,z=13)
F['a1']=svg(int(Yc(-VA-Eg)+46),b,'n+ p n+ 矽棒和它的能帶圖。上面標出 L、摻雜和空乏區，下面標出 Ec、Ev、費米能階、內建電位 Vbi 和外加電壓 VA，A 端加電壓只把右邊拉低')
# ===== a2 波茲曼 =====
b='';x0=54;yb=268
Ya=lambda e:yb-e*190
b+=A(x0,yb,x0,40,INK)+T(x0-6,32,'能量 $E-E_c$',a='start')+A(x0,yb,212,yb,INK)+T(212,yb+20,'電子數 $n(E)$',a='end')
ee=np.linspace(0,1.15,80);b+=FL([(x0+140*np.exp(-e*2.3*1.0/.33),Ya(e)) for e in ee],[(x0,Ya(e)) for e in ee],BF)+P([(x0+140*np.exp(-e*2.3/.33),Ya(e)) for e in ee],BLUE,2.6)
for k in range(4):
    e=k*.33;b+=L(x0-5,Ya(e),x0+150,Ya(e),G,1.1,'3 4')+T(x0-9,Ya(e)+5,['0','60','120','180'][k],a='end',z=13)
b+=T(x0-9,Ya(1.12)+5,'meV',GR,'end',12)
b+=T(x0+76,Ya(.33)-9,'高 60 以上：1/10',BLUE,z=14)+T(x0+36,Ya(.66)-9,'高 120 以上：1/100',BLUE,z=14)+T(x0+18,Ya(.99)-9,'高 180 以上：1/1000',BLUE,z=14)
# 右：對數
x1=290;b+=A(x1,yb,x1,40)+T(x1-6,32,'ln（翻得過的比例）') +A(x1,yb,458,yb)+T(462,yb+20,'山高 $φ_B$',a='end')
b+=L(x1,70,440,250,BLUE,2.8)
b+=P([(x1+50,70+50*180/150),(x1+50,70+92*180/150),(x1+92,70+92*180/150)],RED,1.5)+T(x1+44,150,'1',RED,'end',14)
b=b.replace(T(x1+44,150,'1',RED,'end',14),'')
b+=T(x1+44,70+74*180/150,'÷10',RED,'end',14)+T(x1+71,70+92*180/150+18,'$V_T$ ln10',RED,'middle',14)+T(x1+71,70+92*180/150+35,'= 60 mV',RED,'middle',13)
b+=T(x1+66,84,'斜率 $-1/V_T$',BLUE,z=14)
F['a2']=svg(300,b,'左邊是電子數對能量，每高 60 meV 剩十分之一。右邊是翻得過的比例取對數，對山高是一條直線，斜率是負的一除以 VT')
# ===== a3 I-V =====
b='';cx,cy=232,132
b+=A(24,cy,450,cy)+A(cx,244,cx,20)+T(456,cy+5,'$V_A$')+T(cx+8,24,'$I$')+T(cx-7,cy+17,'0',a='end',z=13)
f=lambda v:3+3*(1-math.exp(-v/8))+.01*math.exp(max(0,v-120)/5.2)
for s in(1,-1):b+=P([(cx+s*v,cy-s*f(v)) for v in np.linspace(.5,169,160) if f(v)<96],BLUE,2.8)
b+=L(cx,cy-6,cx+150,cy-6,G,1,'3 4')
b+=T(cx+66,cy-16,'反偏漏電 $≈I_0$',a='middle',z=14)+T(cx-72,cy+26,'$≈-I_0$',a='middle',z=14)+T(cx+66,cy+20,'A 側接面反偏',GR,'middle',13)+T(cx-72,cy-12,'B 側接面反偏',GR,'middle',13)
b+=L(cx+150,cy,cx+150,cy-90,G,1.1,'3 4')+T(cx+150,cy+19,'$V_{BR}$',a='middle')+L(cx-150,cy,cx-150,cy+90,G,1.1,'3 4')+T(cx-150,cy-9,'$-V_{BR}$',a='middle')
b+=T(cx+140,48,'接面崩潰，',OR,'end',14)+T(cx+140,66,'或空乏區頂到 B',OR,'end',14)+T(cx+140,84,'（擊穿）',OR,'end',14)
F['a3']=svg(256,b,'n+pn+ 矽棒的電流對電壓。原點附近兩個方向都只有很小的反偏漏電 I0，超過 VBR 才因為崩潰或擊穿急升，圖形對原點對稱')
# ===== a4 兩種改法 =====
def half(ox,kind):
    y=96;b=R(ox,y,46,54,'#cfe0fb')+R(ox+46,y,112,54,DEPF)+R(ox+158,y,46,54,'#cfe0fb')+T(ox+23,y+33,'n⁺',a='middle',halo=False)+T(ox+181,y+33,'n⁺',a='middle',halo=False)+T(ox+102,y+38,'p',a='middle',halo=False)
    if kind=='b':
        b+=R(ox+84,y-10,36,10,GAT)+L(ox+102,y-10,ox+102,y-34)+T(ox+102,y-42,'基極 $V_B$',RED,'middle')+T(ox+23,y+74,'射極',a='middle',z=14)+T(ox+181,y+74,'集極',a='middle',z=14)+T(ox+102,y+74,'歐姆接觸',GR,'middle',13)
        b+=H2(ox+46,ox+158,y+88,INK)+T(ox+102,y+106,'$L\\ll L_n$'.replace('\\ll','≪'),a='middle')+T(ox+102,y+130,'電位效應：$ΔV_s=V_B$',a='middle',z=14)+T(ox+102,y+150,'npn 雙載子電晶體',a='middle',w=700)
        b+=EL(ox+60,y+18)+A(ox+68,y+18,ox+150,y+18,BLUE)
    else:
        b+=R(ox+40,y-9,124,9,OXF,BLUE)+R(ox+40,y-28,124,19,GAT)+L(ox+102,y-28,ox+102,y-38)+T(ox+102,y-44,'閘極 $V_G$',RED,'middle')+T(ox+23,y+74,'源極 S',a='middle',z=14)+T(ox+181,y+74,'汲極 D',a='middle',z=14)+T(ox+102,y+74,'絕緣層，沒有電流',GR,'middle',13)
        b+=H2(ox+46,ox+158,y+88,INK)+T(ox+102,y+106,'$L$ 不受 $L_n$ 限制',a='middle',z=14)+T(ox+102,y+130,'電場效應：$ΔV_s<V_G$',a='middle',z=14)+T(ox+102,y+150,'n 通道 MOSFET',a='middle',w=700)
        for k in range(9):b+=EL(ox+52+k*12.5,y+6,3)
        b+=A(ox+54,y+20,ox+150,y+20,BLUE)
    return b
b=T(112,28,'直接碰矽',a='middle',z=16,w=700)+half(10,'b')+T(360,28,'隔一層絕緣',a='middle',z=16,w=700)+half(258,'m')
F['a4']=svg(262,b,'兩種把矽棒改成開關的方法。左邊在 p 區接基極成為 npn，L 要遠小於 Ln。右邊隔一層氧化層放閘極成為 MOSFET')
