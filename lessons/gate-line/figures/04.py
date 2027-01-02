# ===== f1 φms<0：接觸前、熱平衡 =====
tl='#1a7f8c';pm=-.55;b='';sc=74
y0=252;Y=lambda e:y0-e*sc;tv=Ec+CHI
b+=T(8,22,'接觸以前',w=700,z=16)
b+=L(40,Y(tv),440,Y(tv),tl,2)+T(445,Y(tv)+5,'$E_{vac}$',tl)
b+=L(40,Y(-pm),112,Y(-pm),PU,3)+T(36,Y(-pm)+5,'$E_{Fm}$',PU,'end')+V2(64,Y(-pm),Y(tv))+T(71,Y(1.6),'$qφ_m$',RED)+T(76,Y(-pm)+22,'n⁺ 多晶矽閘極',a='middle',z=13)
b+=L(200,Y(Ec),440,Y(Ec),INK,2.6)+L(200,Y(Ei),440,Y(Ei),GR,1.6,'3 5')+L(200,Y(0),440,Y(0),PU,2.6)+L(200,Y(Ev),440,Y(Ev),INK,2.2)+T(445,Y(Ec)+5,'$E_c$')+T(445,Y(Ei)+5,'$E_i$',GR)+T(445,Y(0)+5,'$E_{Fp}$',PU)+T(445,Y(Ev)+15,'$E_v$')
b+=V2(390,Y(0),Y(tv))+T(397,Y(1.6),'$qφ_s$',RED)+V2(250,Y(Ec),Y(tv))+T(257,Y(1.75),'$qχ$',RED)
b+=L(112,Y(-pm),196,Y(-pm),G,1.1,'3 4')+L(150,Y(0),200,Y(0),G,1.1,'3 4')+V2(182,Y(0),Y(-pm))+T(176,Y(.18),'$|qφ_{ms}|$',RED,'end')
b+=T(300,Y(Ev)+30,'p 型矽',a='middle',z=14)+A(114,Y(-pm)-12,192,Y(-pm)-12,BLUE,2)+EL(106,Y(-pm)-12)+T(152,Y(-pm)-22,'電子往低處流',BLUE,'middle',13)
yy=306;b+=L(8,yy,472,yy,'#d5d8de',1)+T(8,yy+26,'接觸以後，熱平衡（$V_G=0$）',w=700,z=16)
y1=yy+44+(tv)*sc;bb,d=band(y1,sc,0,pm,vac=True,xg=40,x0=92,xs=152,xe=440,Wp=190);Y=d['Y'];b+=bb+T(445,Y(tv)+5,'$E_{vac}$',tl)
for k,yy_ in enumerate((38,62,86)):b+=''
b+=V2(62,Y(0),Y(tv+pm))+T(58,Y(1.1),'$qφ_m$',RED,'end')+V2(390,Y(0),Y(tv))+T(397,Y(1.65),'$qφ_s$',RED)
b+=L(92,Y(d['tm']),236,Y(d['tm']),G,1.1,'3 4')+L(152,Y(d['ts']),236,Y(d['ts']),G,1.1,'3 4')+V2(226,Y(d['tm']),Y(d['ts']))+T(233,(Y(d['tm'])+Y(d['ts']))/2+5,'$qV_{ox0}$',RED)
b+=L(152,Y(Ec),330,Y(Ec),G,1.1,'3 4')+V2(158,Y(Ec),Y(Ec-d['Vs']))+T(166,Y(Ec)-7,'$qV_{s0}$',RED)+H2(92,152,Y(Ev)+30,INK)+T(122,Y(Ev)+48,'$d_{ox}$',a='middle')
W0=math.sqrt(d['Vs']/a0)*190;b+=H2(152,152+W0,Y(Ev)+30,OR)+T(152+W0/2,Y(Ev)+48,'$W_D$',OR,'middle')+L(152+W0,Y(Ec)+4,152+W0,Y(Ev)+36,OR,1.2,'4 4')+T(300,Y(Ev)+52,'$qV_{ox0}+qV_{s0}=|qφ_{ms}|$',RED,z=15)
F['f1']=svg(int(Y(Ev)+64),b,'功函數差小於零。上圖是接觸前，真空能階對齊，金屬費米能階較高。下圖是接觸後熱平衡，費米能階對齊，氧化層和矽分掉這個差，標出 Vox0、Vs0、空乏區寬度')
# ===== f2 平帶、平帶有Qox、臨界 =====
b='';sc=70;y0=222;Vf=-.5
def small(ox,vx,t1,t2,names):
    bb,d=band(y0,sc,Vf+vx,Vf+vx,xg=ox,x0=ox+38,xs=ox+78,xe=ox+190,Wp=90,names=False,Vxfb=vx);Y=d['Y'];vg=Vf+vx
    o=T(ox+100,22,t1,a='middle',w=700,z=15)+T(ox+100,42,t2,a='middle',z=13)+bb+L(ox,Y(0),ox+78,Y(0),G,1.1,'3 4')+V2(ox+14,Y(0),Y(-vg))+T(ox+20,Y(-vg/2)+5,'$q|V_{fb}|$',RED,z=13)+T(ox+2,Y(-vg)-7,'$E_{Fm}$',PU,z=14)
    o+=V2(ox+38+48,Y(Ec)-1,Y(d['ts'])+1)+T(ox+93,Y(Ec+.55)+4,'$ΔE_c$',RED,z=14)+V2(ox+150,Y(0),Y(Ei))+T(ox+156,Y(Ei/2)+5,'$q|V_p|$',RED,z=13)
    if vx:
        o+=L(ox+38,Y(d['tm']),ox+120,Y(d['tm']),G,1.1,'3 4')+L(ox+78,Y(d['ts']),ox+120,Y(d['ts']),G,1.1,'3 4')+V2(ox+112,Y(d['tm']),Y(d['ts']))+T(ox+118,(Y(d['tm'])+Y(d['ts']))/2+5,'$qQ_{ox}/C_{ox}$',RED,z=13)
        for q in(70,90,110):o+=PL(ox+68,Y(d['ts'])+q*.5,RED,3.5)
    else:o+=H2(ox+38,ox+78,Y(Ev)+16,INK)+T(ox+58,Y(Ev)+34,'$d_{ox}$',a='middle',z=14)
    if names:o+=T(ox+194,Y(Ec)+5,'$E_c$')+T(ox+194,Y(Ei)+5,'$E_i$',GR)+T(ox+194,Y(0)+5,'$E_{Fp}$',PU)+T(ox+194,Y(Ev)+15,'$E_v$')
    return o
b+=small(8,0,'平帶，氧化層乾淨','$V_G=V_{fb}=φ_{ms}$',0)+small(246,-.32,'平帶，氧化層有 $Q_{ox}>0$','$V_G=V_{fb}=φ_{ms}-Q_{ox}/C_{ox}$',1)
ya=276;b+=L(8,ya,472,ya,'#d5d8de',1)+T(8,ya+26,'臨界：$V_G=V_{th}$（氧化層乾淨）',w=700,z=16)
vg=Vf+VT0;sc2=78;y1=ya+50+(Ec-a0+CHI-CHO)*sc2;bb,d=band(y1,sc2,vg,Vf,xg=46,x0=98,xs=158,xe=440,Wp=184);Y=d['Y'];b+=bb
b+=L(46,Y(0),158,Y(0),G,1.1,'3 4')+V2(52,Y(0),Y(-vg))+T(58,Y(-vg/2)+5,'$qV_{th}$',RED)
b+=L(158,Y(Ec),350,Y(Ec),G,1.1,'3 4')+V2(164,Y(Ec),Y(Ec-d['Vs']))+T(172,Y(Ec)-8,'$qV_s=2q|V_p|$',RED)+V2(400,Y(0),Y(Ei))+T(406,Y(Ei/2)+5,'$q|V_p|$',RED,z=13)
b+=V2(184,Y(0),Y(Ei-d['v'](184)))+T(191,Y(-.17)+5,'$≈q|V_p|$',RED,z=13)
xi=next(q for q in np.linspace(158,342,400) if d['v'](q)<=Ei);yb=Y(Ev-d['Vs'])+14
b+=D(xi,Y(0),PU,4)+L(xi,Y(0),xi,yb,GR,1,'2 3')+L(342,Y(Ec)-4,342,yb+8,OR,1.2,'4 4')+A(150,yb,456,yb,GR,1.3)+T(460,yb+5,'$x$')+T(98,yb+19,'$-d_{ox}$',a='middle',z=14)+T(158,yb+19,'0',a='middle',z=14)+T(xi,yb+19,'$x_i$',a='middle',z=14)+T(342,yb+19,'$W_{D(max)}$',OR,'middle',14)
b+=V2(104,Y(d['tm']-.02),Y(-vg)) .replace(V2(104,Y(d['tm']-.02),Y(-vg)),'')
F['f2']=svg(int(yb+30),b,'上左是氧化層乾淨時的平帶，能帶全部水平。上右是氧化層有正電荷時的平帶，矽是平的但氧化層是斜的。下面是臨界狀態，表面彎了兩倍 Vp，標出 Vth、xi、最大空乏區寬度')
# ===== f4 C-V 平移與扁平 =====
b='';X=lambda g:226+g*92;yb=216;Y=lambda c:yb-c*158
b+=T(8,22,'固定的量：$φ_{ms}$、$Q_{ox}$ → 整條平移',w=700,z=15)+A(X(-2.15),yb,X(2.5),yb)+A(X(0),yb,X(0),36)+T(X(0)+8,42,'$C$')+T(X(2.5),yb+20,'$V_G$',a='end')+T(X(0),yb+19,'0',a='middle',z=14)+L(X(-2.1),Y(1),X(2.4),Y(1),G,1.2,'6 4')+T(X(2.45),Y(1)-6,'$C_{ox}$',a='end')
for dx,c,w in((0,G,2.2),(-.45,BLUE,2.6),(-.85,RED,2.8)):
    b+=P(cvc(X,Y,CL,-1.3 if dx<-.5 else -1.6,2.45-0*dx,dx) if 0 else [q for q in cvc(X,Y,CL,-1.6,3,dx) if X(-2.1)<q[0]<X(2.4)],c,w)+D(X(dx),Y(cfb),c,4.5)
yc=Y(cfb);b+=A(X(0)-5,yc,X(-.45)+6,yc,BLUE,1.8)+A(X(-.45)-5,yc,X(-.85)+6,yc,RED,1.8)
b+=T(X(1.05),yb-13,'灰線：理想，$V_{fb}=0$',GR,z=14)+T(X(.5),Y(.06),'',BLUE)
b+=L(X(-.45),yc,X(-.45),yb+6,BLUE,1,'3 3')+L(X(-.85),yc,X(-.85),yb+6,RED,1,'3 3')+H2(X(-.45),X(0),yb-10,BLUE)+T(X(-.22),yb-17,'$|φ_{ms}|$',BLUE,'middle',13)+H2(X(-.85),X(-.45),yb-10,RED)+T(X(-.88),yb-14,'$Q_{ox}/C_{ox}$',RED,'end',13)+T(X(-.85),yb+20,'$V_{fb}$',RED,'middle')
y2=262;b+=L(8,y2-10,472,y2-10,'#d5d8de',1)+T(8,y2+14,'隨 $V_s$ 變的量：$Q_{it}(V_s)$ → 曲線被拉扁',w=700,z=15)
yb=y2+208;Y=lambda c:yb-c*158
b+=A(X(-2.15),yb,X(2.5),yb)+A(X(0),yb,X(0),y2+28)+T(X(0)+8,y2+36,'$C$')+T(X(2.5),yb+20,'$V_G$',a='end')+L(X(-2.1),Y(1),X(2.4),Y(1),G,1.2,'6 4')+T(X(2.45),Y(1)-6,'$C_{ox}$',a='end')
b+=P([q for q in cvc(X,Y,CH,-1.9,2.3)],G,2.4)
qit=.9*(pp-Vp);o=[(X(v+q),Y(c)) for v,q,c in zip(Vv,qit,CH)];o=[q for q in o if X(-2.1)<q[0]<X(2.3)][::5];b+=P(o+[(X(2.3),o[-1][1])],RED,2.8)
b+=T(X(.34),Y(.55),'沒有 $Q_{it}$',GR,z=14)+T(X(-.55),Y(.47),'有 $Q_{it}$',RED,'end',14)+T(X(1.2),yb-13,'同樣的 $C$，$V_G$ 要多走一段',RED,'middle',13).replace('同樣的','同樣的')
F['f4']=svg(int(yb+32),b,'實際 C-V 曲線。上圖：功函數差和氧化層固定電荷使整條曲線往左平移，標出兩段平移量和平帶電壓。下圖：界面電荷隨表面電位變化，使曲線變扁')
# ===== g1 MOSFET 剖面 =====
b='';ys=150
b+=R(20,ys,420,190,SIF)
xS,xD=112,348
p_=[(20,ys+72),(78,ys+72),(104,ys+64),(128,ys+54)]+[(x,ys+50+44*((x-128)/200)**1.3) for x in np.linspace(128,328,20)]+[(352,ys+102),(440,ys+108)]
b+=FL(p_,[(20,ys),(440,ys)],DEPF)+P(p_,OR,1.5,'5 4')+R(20,ys,420,190)
b+=R(20,ys,92,46,'#cfe0fb')+R(348,ys,92,46,'#cfe0fb')+T(66,ys+30,'n⁺ 源極 S',a='middle',halo=False)+T(394,ys+30,'n⁺ 汲極 D',a='middle',halo=False)
b+=R(104,ys-14,252,14,OXF,BLUE)+R(104,ys-50,252,36,GAT)+T(230,ys-27,'閘極 G',a='middle',halo=False)
ch=[(112,ys+1),(348,ys+1)];b+=FL([(112,ys+9),(348,ys+2)],ch,BLUE)
b+=L(66,ys,66,ys-40)+T(66,ys-46,'$V_S=0$',a='middle')+L(230,ys-50,230,ys-74)+T(230,ys-80,'$V_G$',RED,'middle')+L(394,ys,394,ys-40)+T(394,ys-46,'$V_D$',RED,'middle')+L(230,ys+190,230,ys+206)+T(230,ys+222,'基板 B，$V_B=0$',a='middle')
b+=H2(112,348,ys+19,INK)+T(262,ys+36,'通道長度 $L$',a='middle',z=14)+T(178,ys+36,'通道',BLUE,'middle',14)
b+=V2(362,ys-14,ys,INK)+T(368,ys-3,'$d_{ox}$',z=14)+V2(14,ys,ys+46,INK)+T(8,ys+62,'$x_j$')
b+=V2(132,ys+10,ys+50,OR)+T(137,ys+68,'$W_D(0)$',OR,z=14)+V2(324,ys+6,ys+89,OR)+T(318,ys+62,'$W_D(L)$',OR,'end',14)
b+=T(230,ys+122,'空乏區邊界',OR,'middle',13)+T(230,ys+160,'p 型基板，摻雜 $N_A$',a='middle')+L(112,ys+46,112,ys+172,G,1,'2 4')+L(348,ys+46,348,ys+172,G,1,'2 4')+T(112,ys+185,'$x=0$',a='middle',z=14)+T(348,ys+185,'$x=L$',a='middle',z=14)
b+=A(34,ys+140,80,ys+140,GR,1.4)+T(84,ys+145,'$x$',GR)+A(34,ys+140,34,ys+176,GR,1.4)+T(40,ys+180,'$y$',GR)+T(230,24,'寬度 $W$ 垂直紙面；$V_D>0$，通道往汲極變薄',GR,'middle',13)
F['g1']=svg(ys+234,b,'n 通道 MOSFET 剖面。標出源極、閘極、汲極、基板、通道長度 L、氧化層厚度、接面深度 xj、源極端和汲極端的空乏區寬度、座標軸')
# ===== g2 沿通道 Ec =====
b='';xS,xD=120,352;Y0=158;sc=96
def ec(phb,VD,tilt):
    x=np.linspace(40,436,400);l=.5-.0
    up=sg(x,xS-14,xS+20);e=np.where(x<xS+20,phb*up,0.)
    m=(x>=xS+20)&(x<=xD-26);u=(x-xS-20)/(xD-26-xS-20)
    top=phb-tilt*(1-np.sqrt(np.clip(1-u,0,1)));e=np.where(m,top,e);te=phb-tilt
    t=np.clip((x-xD+26)/44,0,1);e=np.where(x>xD-26,te-(te+VD)*(sg(x,xD-26,xD+18) if not tilt else 1-(1-t)**2.2),e);return x,e
y=lambda e:Y0-e*sc
xx_,e=ec(1.,0,0);b+=P([(a,y(v)) for a,v in zip(xx_,e)],G,2,'6 5')
xx_,e=ec(1.,.72,0);b+=P([(a,y(v)) for a,v in zip(xx_,e)],INK,2.8)
xx_,e=ec(.17,.72,.5);b+=P([(a,y(v)) for a,v in zip(xx_,e)],RED,2.8)
for _ in range(30):b+=EL(random.uniform(44,106),y(0)-4-random.expovariate(1/8),2.8)
b+=V2(150,y(0),y(1))+T(157,y(.55),'$qφ_B$',RED)+L(xS-14,y(0),214,y(0),G,1.1,'3 4')+V2(216,y(1)+2,y(.13))+T(223,y(.55),'$V_G$ 壓低 $ΔV_s$',RED)
b+=L(xD+18,y(0),432,y(0),G,1,'3 4')+V2(414,y(0),y(-.72))+T(408,y(-.34),'$qV_D$',RED,'end')
b+=T(238,y(1)-10,'關著：$V_G=0$，加 $V_D$',a='middle')+T(436,y(0)-10,'熱平衡',GR,'end',13)+T(256,y(-.18)+32,'開著：$V_G>V_{th}$',RED,'middle')+T(36,y(0)+5,'$E_c$',a='end')+T(441,y(-.72)+5,'$E_c$')+A(20,y(-.1),20,y(.9),GR)+T(8,y(1),'電子能量',GR,z=13)
b+=T(74,y(0)+22,'源極 S',a='middle')+T(398,y(-.72)+22,'汲極 D',a='middle')+L(xS,y(1.18),xS,y(-.9),G,1,'2 4')+L(xD,y(1.18),xD,y(-.9),G,1,'2 4')+T(xS,y(-.9)+16,'$x=0$',a='middle',z=14)+T(xD,y(-.9)+16,'$x=L$',a='middle',z=14)
F['g2']=svg(int(y(-.9)+26),b,'沿通道的導帶 Ec。灰虛線熱平衡，黑線是關著時加汲極電壓，山頂不動；紅線是開著，閘極把山壓低，通道往汲極下斜')
