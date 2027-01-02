# ===== g3 源極端與汲極端的垂直能帶 =====
b='';sc=66
def vb(y0,Vc,t,wl):
    xg,x0,xs,xe=46,92,140,440;Wu=150;vg=VT0+1.15
    Vs=a0+.03+Vc;n=400;wd=math.sqrt(Vs/a0)*Wu;xx=np.linspace(0,wd,n);v=Vs*(1-xx/wd)**2;Y=lambda e:y0-e*sc
    DE=CHI-CHO;o=T(8,y0-106,t,w=700,z=16)
    o+=P([(x0,Y(-vg)),(x0,Y(-vg+Ec+DE)),(xs,Y(Ec-Vs+DE)),(xs,Y(Ec-Vs))],INK,2.6)+L(xg,Y(-vg),x0,Y(-vg),PU,3)+T(xg-4,Y(-vg)+5,'$E_{Fm}$',PU,'end')
    for e,c,w,d in((Ec,INK,2.6,''),(Ei,GR,1.6,'3 5'),(Ev,INK,2.2,'')):o+=P([(xs+a,Y(e-q)) for a,q in zip(xx,v)]+[(xe,Y(e))],c,w,d)
    o+=L(xs if not Vc else xs+30,Y(0),xe,Y(0),PU,2.4)+T(xe+5,Y(Ec)+5,'$E_c$')+T(xe+5,Y(Ei)+5,'$E_i$',GR)+T(xe+5,Y(0)+5,'$E_{Fp}$',PU)+T(xe+5,Y(Ev)+15,'$E_v$')
    if Vc:o+=L(xs,Y(-Vc),xs+wd*.8,Y(-Vc),'#c0399f',2.4,'7 4')+T(xs+wd*.8+6,Y(-Vc)+5,'$E_{Fn}$','#c0399f')+V2(xs+wd+30,Y(0),Y(-Vc))+L(xs+wd*.8+30,Y(-Vc),xs+wd+40,Y(-Vc),G,1.1,'3 4')+T(xs+wd+37,Y(-Vc/2)+12,'$qV_c(x)$',RED)
    o+=L(xs,Y(Ec),xs+wd+24,Y(Ec),G,1.1,'3 4')+V2(xs+6,Y(Ec),Y(Ec-Vs))+T(xs+14,Y(Ec)-8,'$qV_s=2q|V_p|$' if not Vc else '$qV_s=q(2|V_p|+V_c)$',RED)
    for k in range(wl):o+=EL(xs+5+(k%4)*7,Y(Ec-Vs)-6-(7 if k>3 else 0),2.9)
    yb=Y(Ev-Vs)+12 if not Vc else Y(-vg)+14;yb=max(yb,Y(-vg)+14)
    o+=L(xs+wd,Y(Ec)-4,xs+wd,yb+6,OR,1.2,'4 4')+H2(xs,xs+wd,yb,OR)+T(xs+wd/2,yb+19,'$W_D(0)$' if not Vc else '$W_D(x)$',OR,'middle')
    xo=(x0+xs)/2;o+=T(xo,Y(-vg/2+ (Ec+DE-Vs)/2-.25),'$V_{ox}$',RED,'middle')+T(xo,Y(-vg/2+ (Ec+DE-Vs)/2-.25)+18,'大' if not Vc else '變小',RED,'middle',13)
    return o,yb
o,yb=vb(128,0,'源極旁，$V_c(0)=0$',8);b+=o;y2=yb+36;b+=L(8,y2,472,y2,'#d5d8de',1);o,yb=vb(y2+132,.55,'往汲極走到 $x$，$V_c(x)>0$',3);b+=o
F['g3']=svg(int(yb+30),b,'同一顆電晶體在源極旁和通道中間的垂直能帶圖。通道中間電子的費米能階比電洞的低了 qVc，表面電位多了 Vc，空乏區更寬，氧化層壓降變小，電子變少')
# ===== g4 電荷堆 =====
b='';yb=238;S=150;w=50;tot_=1.25;io0=float(ion(a0));m=1+gam/2/math.sqrt(a0);vds=(tot_-io0)/m;cs=m-1
b+=A(30,yb,468,yb)+A(30,yb,30,24)+T(36,24,'每單位面積的負電 $÷C_{ox}$')+T(470,yb+40,'位置 $x$',a='end')
us_=[0,1/3,2/3,1]
for i,u in enumerate(us_):
    x=48+i*112;vc=vds*u;t=tot_-vc;q=io0+cs*vc
    b+=R(x,yb-q*S,w,q*S,OF,INK,1.3)+(R(x,yb-t*S,w,(t-q)*S,BF,INK,1.3) if t-q>.004 else '')
    if i in(0,1):b+=T(x+w/2,yb-(t+q)/2*S+5,'$|Q_n|$',BLUE,'middle',14,halo=False)
    if 1:b+=T(x+w/2,yb-q/2*S+5,'$|Q_{dep}|$',OR,'middle',14,halo=False)
    b+=T(x+w/2,yb+19,['源極，$V_c=0$','$V_c(x)$','','汲極，$V_{D(sat)}$'][i],a='middle',z=14)
b+=L(44,yb-tot_*S,432,yb-tot_*S,G,1.2,'4 4')+L(44,yb-io0*S,440,yb-io0*S,G,1.2,'4 4')
x=48+112+w+7;vc=vds/3;b+=V2(x,yb-tot_*S,yb-(tot_-vc)*S)+T(x+5,yb-(tot_-vc/2)*S+5,'$V_c$',RED)+V2(x,yb-io0*S,yb-(io0+cs*vc)*S)+T(x+5,yb-(io0+cs*vc/2)*S+4,'$C_sV_c/C_{ox}$',RED,z=12)
b+=T(48+3*112+w/2,yb-(tot_-vds)*S-12,'電子被擠光',BLUE,'middle',14)
b+=T(240,yb+66,'電子少掉的總量 $=V_c+(C_s/C_{ox})V_c=mV_c$',INK,'middle')
F['g4']=svg(yb+78,b,'從源極到汲極五個位置的負電荷堆。整堆因為氧化層壓降減少而矮了 Vc，底下離子又多了 Cs 除以 Cox 乘 Vc，電子被上下一起擠，到 VD(sat) 擠光')
# ===== g5 輸出曲線 =====
mm=m
def outp(h=300,clm=0):
    return None
b='';yb=286;X=lambda v:48+v*166;K=226;Y=lambda i:yb-i*K
us=[.5,.8,1.1,1.4];lo=[(X(u/mm),Y(u*u/2/mm)) for u in np.linspace(0,1.5,60)]
b+=FL([(48,Y(.93)),(X(1.5/mm)-0,Y(.93))]+[],[(48,Y(.93)),(48,Y(.93))],'none')
top=Y(1.5*1.5/2/mm);b+=FL([(48,top)]+[(X(1.5/mm),top)],[(48,yb)]+lo,'#eef4fd')+FL([(X(1.5/mm),top),(X(2.4),top)],lo[::-1]+[] if 0 else [(X(0),yb),(X(2.4),yb)],'#fdf6ee') if 0 else ''
b+=A(48,yb,466,yb)+A(48,yb,48,16)+T(54,24,'$I_D$')+T(468,yb+19,'$V_D$',a='end')+T(48,yb+18,'0',a='middle',z=13)
for k,u in enumerate(us):
    vs=u/mm;b+=P([(X(v),Y(u*v-mm*v*v/2 if v<vs else u*u/2/mm)) for v in np.linspace(0,2.36,120)],BLUE,2.7)+T(X(2.36),Y(u*u/2/mm)-7,f'$V_{{G{k+1}}}$',BLUE,'end')
b+=P(lo,OR,2,'6 5')+T(X(1.5/mm)+6,Y(1.5*1.5/2/mm)+2,'$V_{D(sat)}=(V_G-V_{th})/m$',OR)
u=1.4;b+=D(X(u/mm),Y(u*u/2/mm),OR)+L(X(u/mm),Y(u*u/2/mm),X(u/mm),yb,G,1.1,'3 4')+L(48,Y(u*u/2/mm),X(u/mm),Y(u*u/2/mm),G,1.1,'3 4')+T(44,Y(u*u/2/mm)+5,'$I_{D(sat)}$',a='end',z=14)
b+=L(48,yb,X(.52),Y(.52*1.4),RED,1.5,'5 4')+T(X(.5)-28,Y(.78),'線性區',RED,'end',14)+T(X(.07),Y(.86)-16,'$I_D≈k_n(V_G-V_{th})V_D$',RED,z=13).replace('$I_D','$I_D')
b+=T(X(1.02),46,'三極管區',INK,'end',15,700)+T(X(1.3),46,'飽和區，斜率 $g_d=0$',INK,z=15,w=700)+L(X(1.18),30,X(1.18),58,G,1.2)+T(X(1.8),yb-8,'截止區：$V_G<V_{th}$，貼在軸上',GR,'middle',13)
F['g5']=svg(yb+28,b,'n 通道 MOSFET 輸出特性曲線，四個閘極電壓。標出線性區、三極管區、飽和區、截止區、飽和電壓軌跡、飽和電流')
# ===== h1 夾止區 =====
b='';x0,xp,xd=70,318,400;ys=86;X=lambda u:x0+u*(xp-x0)
b+=R(20,ys,440,104,SIF)+FL([(20,ys+46),(70,ys+50)]+[(x,ys+44+30*((x-70)/248)**1.5) for x in np.linspace(80,318,16)]+[(360,ys+84),(460,ys+92)],[(20,ys),(460,ys)],DEPF)+P([(20,ys+46),(70,ys+50)]+[(x,ys+44+30*((x-70)/248)**1.5) for x in np.linspace(80,318,16)]+[(360,ys+84),(460,ys+92)],OR,1.4,'5 4')+R(20,ys,440,104)
b+=R(20,ys,50,38,'#cfe0fb')+R(400,ys,60,38,'#cfe0fb')+T(45,ys+25,'S',a='middle',halo=False)+T(430,ys+25,'D',a='middle',halo=False)+R(66,ys-12,338,12,OXF,BLUE)+R(66,ys-40,338,28,GAT)+T(235,ys-21,'閘極，$V_G$ 固定',a='middle',halo=False)
b+=FL([(X(u),ys+1+11*math.sqrt(1-u)) for u in np.linspace(0,1,30)],[(X(u),ys) for u in np.linspace(0,1,30)],BLUE)
b+=''.join(EL(x,ys+5,2.5) for x in(332,352,374))+A(322,ys+16,396,ys+16,BLUE,1.6)+T(359,ys+34,'夾止區（空乏）',OR,'middle',13)+T(190,ys+32,'通道',BLUE,'middle',14)+T(430,ys-18,'$V_D=V_{D(sat)}+ΔV_D$',RED,'middle',1).replace('font-size="1"','font-size="1"')
b+=T(472,20,'$V_D=V_{D(sat)}+ΔV_D$',RED,'end')+T(20,20,'$V_S=0$')
for x in(x0,xp,xd):b+=L(x,ys+40,x,540,G,1.1,'4 4')
# Qn
yq=262;b+=A(40,yq,464,yq)+T(8,212,'$|Q_n(x)|$')+P([(X(u),yq-44*math.sqrt(1-u)) for u in np.linspace(0,1,60)]+[(xd,yq-1.5)],BLUE,2.6)+T(X(.1),yq-52,'$C_{ox}(V_G-V_{th})$',BLUE,z=14)+T(359,yq-9,'$Q_n≈0$',BLUE,'middle',14)
# Vc
yv=412;sv=52;b+=A(40,yv,464,yv)+T(8,300,'$V_c(x)$');vsat=1.05;dv=1.1
b+=P([(X(u),yv-sv*vsat*(1-math.sqrt(1-u))) for u in np.linspace(0,1,60)],BLUE,2.6)+P([(xp+(xd-xp)*t,yv-sv*(vsat+dv*t*t*.75+dv*.25*t)) for t in np.linspace(0,1,20)]+[(464,yv-sv*(vsat+dv))],RED,2.6)
b+=L(x0,yv-sv*vsat,xp,yv-sv*vsat,G,1.1,'3 4')+V2(112,yv,yv-sv*vsat)+T(119,yv-sv*vsat/2+5,'$V_{D(sat)}$（不變）',RED)+L(xp,yv-sv*vsat,452,yv-sv*vsat,G,1.1,'3 4')+V2(440,yv-sv*vsat,yv-sv*(vsat+dv))+T(434,yv-sv*(vsat+dv/2)+5,'$ΔV_D$',RED,'end')
# E
ye=520;b+=A(40,ye,464,ye)+T(8,452,'$|ℰ_x(x)|$')+P([(X(u),ye-5/math.sqrt(1.02-u)*.75) for u in np.linspace(0,1,60)]+[(xd,ye-76),(xd,ye)],BLUE,2.6)+T(xp-8,ye-52,'高電場區',OR,'end',14)+T(xp-8,ye-34,'$ℰ_{ave}=ΔV_D/ΔL$',RED,'end',14)
b+=T(x0,ye+20,'$0$',a='middle')+T(xp,ye+20,'$L\'$',a='middle')+T(xd,ye+20,'$L$',a='middle')+H2(x0,xp,ye+34,BLUE)+T((x0+xp)/2,ye+52,'通道：壓降 $V_{D(sat)}$、電阻 $R_c$ 都不變',BLUE,'middle',14)+H2(xp,xd,ye+34,OR)+T((xp+xd)/2,ye+52,'$ΔL$',OR,'middle')
F['h1']=svg(ye+64,b,'夾止以後。由上到下是剖面、通道電荷、通道電位、橫向電場，共用同一個 x 軸。夾止點在 L 撇，通道壓降固定是 VD(sat)，多出的電壓落在 ΔL 的夾止區，那裡電場很強')
# ===== h2 放大 =====
b='';yb=250;X=lambda v:54+v*158;K=330;Y=lambda i:yb-i*K;us=[.72,.88,1.04]
b+=A(54,yb,466,yb)+A(54,yb,54,16)+T(60,24,'$I_D$')+T(468,yb+19,'$V_D$',a='end')
cur=lambda u,v:np.where(v<u/mm,u*v-mm*v*v/2,u*u/2/mm)
VDD=2.3;RL=.62/VDD
Ld=lambda v:(VDD-v)*RL
for k,u in enumerate(us):
    vv=np.linspace(0,2.45,140);b+=P(list(zip(X(vv),Y(cur(u,vv)))),BLUE,2.6)+T(X(2.45)+2,Y(u*u/2/mm)+(5),['$V_G-v_g$','$V_G$','$V_G+v_g$'][k],BLUE,'start' if 0 else 'end',14).replace('text-anchor="end"','text-anchor="end"')
b=b.replace(f'y="{Y(us[0]**2/2/mm)+5:.1f}"',f'y="{Y(us[0]**2/2/mm)-11:.1f}"').replace(f'y="{Y(us[1]**2/2/mm)+5:.1f}"',f'y="{Y(us[1]**2/2/mm)-11:.1f}"').replace(f'y="{Y(us[2]**2/2/mm)+5:.1f}"',f'y="{Y(us[2]**2/2/mm)-11:.1f}"')
b+=L(X(.12),Y(Ld(.12)),X(VDD),yb,INK,2.3)+T(X(VDD),yb+19,'$V_{DD}$',a='middle')+T(X(.2)+4,Y(Ld(.2))-8,'負載線，斜率 $-1/R_L$',z=14)
pt=[]
for u in us:
    vv=np.linspace(0,VDD,5000);i=np.argmin(abs(cur(u,vv)-Ld(vv)));pt.append((X(vv[i]),Y(Ld(vv[i]))))
b+=''.join(L(px,py,px,yb+30,G,1.1,'3 4')+D(px,py,OR,5) for px,py in pt)+H2(pt[2][0],pt[0][0],yb+34,RED)+T((pt[0][0]+pt[2][0])/2,yb+54,'輸出 $v_d$ 擺很大',RED,'middle')+T(pt[1][0]+8,pt[1][1]-7,'工作點 Q',OR)
F['h2']=svg(yb+64,b,'負載線。閘極電壓上下擺動一點，飽和電流的水平線上下移動，它和負載線的交點沿線滑動很遠，輸出電壓擺幅遠大於輸入')
