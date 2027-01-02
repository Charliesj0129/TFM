# ===== c1 ln|Qs|-Vs =====
b='';X=lambda p:66+(p+.26)*292;yb=318
qq=lambda p:gam*Fr(p);lo=-1.62;Yq=lambda c:yb-(np.log10(np.maximum(c,1e-9))-lo)*92
b+=R(X(-.26),40,X(0)-X(-.26),yb-40,'#eceef2','none',0)+R(X(0),40,X(Vp)-X(0),yb-40,DEPF,'none',0)+R(X(Vp),40,X(a0)-X(Vp),yb-40,'#f3ecf9','none',0)+R(X(a0),40,X(1.1)-X(a0),yb-40,OXF,'none',0)
for p,t in((0,'0'),(Vp,'$|V_p|$'),(a0,'$2|V_p|$')):b+=L(X(p),40,X(p),yb,G,1.2,'4 4')+T(X(p),yb+20,t,a='middle')
b+=A(X(-.26),yb,X(1.13),yb)+A(X(-.26),yb,X(-.26),30)+T(X(1.13),yb+44,'表面電位 $V_s$',a='end')+T(8,20,'ln $|Q_s|$')
for p,t,c in((-.13,'堆積',INK),(Vp/2,'空乏',OR),((Vp+a0)/2,'弱反轉',PU),((a0+1.1)/2,'強反轉',BLUE)):b+=T(X(p),58,t,c,'middle',15,700)
b+=T(X(0),yb+38,'平帶',GR,'middle',13)+T(X(Vp),yb+38,'表面 $n=p$',GR,'middle',13)+T(X(a0),yb+38,'',GR)
p1=np.linspace(-.25,-.002,200);p2=np.linspace(.002,1.02,600)
c=lambda p,f:[(X(a),Yq(v)) for a,v in zip(p,f(p)) if Yq(v)<yb and Yq(v)>70]
inv=lambda p:gam*np.sqrt(vt*ub*np.exp(p/vt))
b+=P(c(p2,inv),BLUE,1.7,'6 5')+P(c(p2,lambda p:gam*np.sqrt(p)),OR,1.7,'6 5')+P(c(p1,qq),INK,3)+P(c(p2,qq),INK,3)
b+=T(X(.035),Yq(gam*.6)-30,'$|Q_{dep}|=\\sqrt{}$'.replace('\\sqrt{}','(2qε_sN_AV_s)^{1/2}'),OR,z=14)
b+=T(X(a0)+48,Yq(.05)+14,'$|Q_{inv}|$',BLUE)+T(X(a0)-4,150,'$∝$ exp($V_s/2V_T$)',BLUE,'end')+A(X(a0)-2,145,X(.93),145,BLUE,1.2,s=5)+T(X(0)+30,100,'$∝$ exp($|V_s|/2V_T$)',INK)+A(X(0)+27,95,X(-.16),95,INK,1.2,s=5)
for p,t,cc in((-.13,'電洞撐',GR),(Vp/2,'離子撐',GR),((Vp+a0)/2,'離子撐',GR),((a0+1.1)/2,'電子撐',GR)):b+=T(X(p),76,t,cc,'middle',13)
b+=A(X(-.26),yb+66,X(1.13),yb+66,RED,1.4)+L(X(0),yb+61,X(0),yb+71,RED)+L(X(a0),yb+61,X(a0),yb+71,RED)+T(X(0),yb+86,'$V_{fb}$',RED,'middle')+T(X(a0),yb+86,'$V_{th}$',RED,'middle')+T(X(1.13),yb+86,'$V_G$',RED,'end')+T(X(-.25),yb+86,'閘極電壓',RED,z=13)
F['c1']=svg(yb+94,b,'半導體電荷取對數對表面電位的曲線。四個區：堆積、空乏、弱反轉、強反轉，分界是 0、Vp、2Vp。堆積和強反轉隨表面電位指數上升，空乏和弱反轉只隨平方根上升')
# ===== d1 VG 怎麼分、電荷怎麼長 =====
b='';gg=np.linspace(0,2.35,300);ss=np.array([Vs_of(g) if g>0 else 0 for g in gg]);X=lambda g:52+g*168;y1=226;Yv=lambda v:y1-v*82
b+=FL([(X(g),Yv(s)) for g,s in zip(gg,ss)],[(X(g),y1) for g in gg],DEPF)+FL([(X(g),Yv(g)) for g in gg],[(X(g),Yv(s)) for g,s in zip(gg,ss)],OXF)
b+=A(52,y1,462,y1)+A(52,y1,52,18)+T(58,24,'電壓')+T(464,y1+18,'$V_G$',a='end')
b+=P([(X(g),Yv(g)) for g in gg],INK,2.4)+P([(X(g),Yv(s)) for g,s in zip(gg,ss)],OR,2.8)+T(X(1.92),Yv(2.02)-4,'$V_G$',a='end')
b+=L(X(VT0),14,X(VT0),452,G,1.2,'4 4')+L(52,Yv(a0),X(VT0),Yv(a0),G,1.2,'4 4')+T(46,Yv(a0)+5,'$2|V_p|$',OR,'end',13)
b+=V2(X(.9),Yv(.9),Yv(Vs_of(.9)))+T(X(.9)+6,Yv(.78),'$V_{ox}$',RED,z=14)+V2(X(.9),Yv(Vs_of(.9)),y1)+T(X(.9)+6,Yv(.22),'$V_s$',RED)
b+=V2(X(2.1),Yv(2.1),Yv(Vs_of(2.1)))+T(X(2.1)-7,Yv(1.45),'$V_{ox}$',RED,'end')+V2(X(2.1),Yv(Vs_of(2.1)),y1)+T(X(2.1)-7,Yv(.42),'$V_s≈2|V_p|$',RED,'end')
b+=T(X(.3),Yv(.06),'斜率 $1/m$',OR,z=14)+T(X(1.3),Yv(.93)-7,'斜率 ≈ 0',OR,z=14)
y2=440;gi=np.array([max(0,gam*Fr(s)-float(ion(s))) for s in ss]);gd=np.array([float(ion(s)) for s in ss]);Yc=lambda c:y2-c*118
b+=A(52,y2,462,y2)+A(52,y2,52,262)+T(58,268,'電荷大小')+T(464,y2+19,'$V_G$',a='end')+T(X(VT0),y2+20,'$V_{th}$',a='middle',w=700)+T(52,y2+19,'0',a='middle',z=13)
b+=P([(X(g),Yc(q)) for g,q in zip(gg,gd)],OR,2.8)+P([(X(g),Yc(q)) for g,q in zip(gg,gi)],BLUE,3)
b+=T(X(2.33),Yc(.38)+20,'$|Q_{dep(max)}|$',OR,'end')+T(X(.35),Yc(.34)-4,'$|Q_{dep}|$',OR,'middle')+T(X(1.98),Yc(.98),'$|Q_{inv}|=C_{ox}(V_G-V_{th})$',BLUE,'end')
b+=P([(X(1.75),Yc(float(np.interp(1.75,gg,gi)))),(X(2.0),Yc(float(np.interp(1.75,gg,gi)))),(X(2.0),Yc(float(np.interp(2.,gg,gi))))],BLUE,1.3)+T(X(2.0)+5,Yc(.56)+12,'斜率 $C_{ox}$',BLUE,z=13)
F['d1']=svg(470,b,'上圖是閘極電壓怎麼分給氧化層和矽，臨界電壓前表面電位以斜率 1/m 上升，之後停在 2Vp。下圖是電荷，臨界電壓前只有空乏電荷，之後空乏電荷到頂，反轉電荷以斜率 Cox 直線增加')
# ===== d2 屏蔽 =====
b=''
def shp(ox,extra,t):
    w=212;yg=66;yo=100;ys=122;yw=250;b=T(ox+w/2,30,t,a='middle',w=700,z=16)
    b+=R(ox,yg,w,34,GAT)+R(ox,yo,w,22,OXF)+R(ox,ys,w,180,SIF)+R(ox,ys,w,yw-ys,DEPF,'none',0)+L(ox,yw,ox+w,yw,OR,1.5,'5 4')+R(ox,ys,w,180)
    xs_=[ox+16+i*36 for i in range(6)];dy=[24,76,46,104,34,90]
    for x,d_ in zip(xs_,dy):b+=PL(x,yo-7,INK)+A(x,yo,x,ys+d_-6,G,1.3,s=5)+IO(x,ys+d_)
    if extra:
        for x in [ox+34+i*36 for i in range(5)]:b+=PL(x,yo-7,RED,4.4)+A(x,yo,x,ys+2,BLUE,1.9,s=5)+EL(x,ys+7,4.6)
    return b+T(ox+w/2,286,'中性區（有電洞）',GR,'middle',14,halo=False)
b+=shp(8,0,'$V_G=V_{th}$')+shp(260,1,'$V_G=V_{th}+ΔV_G$')
b+=T(240,246,'$W_{D}$',OR,'middle',14)+T(227,271,'不變',OR,z=12).replace('不變','')+T(366,58,'多出 $ΔQ_m$',RED,'middle')+T(114,58,'$Q_m$',a='middle')+T(366,324,'新電場線全停在電子上：$ΔQ_{inv}≈-ΔQ_m$',BLUE,'middle',13)+T(114,324,'電場線都停在離子上',OR,'middle',13)+T(240,350,'兩邊的 $W_{D(max)}$ 一樣深，$ΔV_s≈0$，$ΔV_{ox}≈ΔV_G$',INK,'middle',15)
F['d2']=svg(362,b,'電場屏蔽。左邊剛到臨界，電場線停在離子。右邊多加閘極電壓，新增的電場線全部停在表面電子，空乏區深度不變')
# ===== e1 C-V =====
pp=np.concatenate([np.linspace(-.235,-1e-3,400),np.linspace(1e-3,a0+.16,3000)]);Q_=gam*np.sign(pp)*Fr(pp);Vv=pp+Q_
Cs=np.gradient(Q_,pp);CL=Cs/(1+Cs)
Csi=np.where(pp<.02,Cs,gam*(1-np.exp(-np.maximum(pp,.02)/vt))/2/np.sqrt(vt*np.exp(-np.maximum(pp,.02)/vt)+np.maximum(pp,.02)-vt));CD=Csi/(1+Csi);m_=np.where(pp>.12,1,0)
CH=np.where(pp<a0,CD,(gam/2/np.sqrt(a0-vt))/(1+gam/2/np.sqrt(a0-vt)))
gD=np.linspace(VT0,2.6,60);sD=(-gam/2+np.sqrt(gam*gam/4+gD))**2;cD=(gam/2/np.sqrt(sD));cD=cD/(1+cD)
Cmin=float(CH[-1])
def cvc(X,Y,arr,a,b_,dx=0):
    k=(Vv>=a)&(Vv<=b_);o=[(X(v+dx),Y(c)) for v,c in zip(Vv[k],arr[k])];return o[::5]+o[-1:]
b='';X=lambda g:196+g*100;yb=276;Y=lambda c:yb-c*206
b+=R(X(-1.45),40,X(1.02)-X(-1.45),yb-40,'#f4f5f8','none',0)+R(X(1.02),40,X(2.6)-X(1.02),yb-40,'#eef4fd','none',0)+L(X(1.02),36,X(1.02),yb,'#2f8f4e',1.4,'5 4')
b+=T(X(-.56),54,'多數載子（電洞）因應',GR,'middle',12,halo=False)+T(X(1.8),54,'少數載子（電子）因應',BLUE,'middle',13,halo=False)
b+=A(X(-1.5),yb,X(2.68),yb)+A(X(0),yb,X(0),26)+T(X(0)+8,30,'$C$')+T(X(2.68),yb+20,'$V_G$',a='end')+T(X(0),yb+19,'0',a='middle',z=14)
b+=L(X(-1.45),Y(1),X(2.6),Y(1),G,1.3,'6 4')+T(X(-1.5)+2,Y(1)-6,'$C_{ox}$')+T(X(.5),Y(1)-6,'平行板電容永遠在這條線上',GR,'middle',12,halo=False).replace('平行板電容永遠在這條線上','')
b+=P(cvc(X,Y,CL,-1.45,1.02),INK,3)+P(cvc(X,Y,CL,1.0,2.6),BLUE,3)+P(cvc(X,Y,CH,1.0,2.6),OR,3)+P([(X(g),Y(c)) for g,c in zip(gD,cD)],GR,2,'3 5')
cfb=float(np.interp(0,Vv,CL));b+=D(X(0),Y(cfb),RED,5)+T(X(0)+9,Y(cfb)-3,'$C_{fb}$')+L(X(0),Y(Cmin),X(VT0),Y(Cmin),G,1.2,'4 4')+T(X(0)-7,Y(Cmin)+5,'$C_{min}$',a='end')+L(X(VT0),Y(Cmin),X(VT0),yb,G,1.2,'4 4')+T(X(VT0),yb+20,'$V_{th}$',a='middle')
b+=T(X(2.6),Y(.86),'低頻 LF',BLUE,'end')+T(X(2.6),Y(Cmin)-9,'高頻 HF',OR,'end')+T(X(2.6),Y(cD[-1])+19,'深度空乏 DD',GR,'end',13)
b+=A(X(.3),Y(.56),X(.58),Y(.37),RED,1.5)+N(X(.66),Y(.55),1)+A(X(1.34),Y(.4),X(1.42),Y(.68),RED,1.5)+N(X(1.66),Y(.5),2)
b+=T(X(-1.1),Y(.74),'堆積',INK,'middle',14)+T(X(-1.1),Y(.74)+18,'$C≈C_{ox}$',INK,'middle',14)+T(X(.45),yb-10,'空乏',INK,'middle',14)
F['e1']=svg(304,b,'理想 MOS(p) 的 C-V 曲線。標出 Cox、平帶電容 Cfb、最小電容 Cmin、臨界電壓 Vth。臨界附近左邊由電洞因應，右邊由電子因應。低頻回到 Cox，高頻停在 Cmin，深度空乏繼續往下')
# ===== e2 新電荷落在哪 =====
b='';cols=[('堆積','','$C≈C_{ox}$',0),('空乏','','$C=C_{ox}$ 串 $C_s$',1),('強反轉','低頻','$C≈C_{ox}$',2),('強反轉','高頻','$C=C_{min}$',3)]
for i,(t,t2,f,k) in enumerate(cols):
    ox=40+i*111;w=96;yg=54;yo=80;ys=104;yb_=262;yw=[None,186,226,226][k]
    b+=T(ox+w/2,22,t,a='middle',w=700)+T(ox+w/2,41,t2,GR,'middle',13)
    b+=R(ox,yg,w,26,GAT)+R(ox,yo,w,24,OXF)+R(ox,ys,w,yb_-ys,SIF)
    if yw:b+=R(ox,ys,w,yw-ys,DEPF,'none',0)+L(ox,yw,ox+w,yw,OR,1.5,'5 4')+R(ox,ys,w,yb_-ys)
    c_=ox+w/2;yt=[ys+7,yw,ys+7,yw][k]
    if k>1:
        for q in (14,30,66,82):b+=EL(ox+q,ys+7,4)
    if k:
        for q,r_ in((20,30),(74,44),(24,64),(78,80),(40,98),(66,106))[:4 if k==1 else 6]:
            if ys+r_<yw-8:b+=IO(ox+q,ys+r_,4.3,'#d9a884')
    b+=L(c_,yg+18,c_,yt,RED,2.2)+PL(c_,yg+13,RED,5.5)
    if k==0:
        for q in (14,30,66,82):b+=HO(ox+q,ys+7,4)
        b+=f'<circle cx="{c_}" cy="{yt}" r="5.5" fill="#fff" stroke="{RED}" stroke-width="1.8" stroke-dasharray="3 2"/>'
    elif k==2:b+=EL(c_,yt,6)
    else:b+=IO(c_,yt,6.5,RED)
    b+=T(ox+w/2,yb_+22,['少一個電洞','多一個離子','多一個電子','多一個離子'][k],RED,'middle',14)+T(ox+w/2,yb_+44,f,a='middle',z=14)
b+=T(34,71,'閘極',a='end',z=13)+T(34,96,'$d_{ox}$',a='end',z=13)+T(34,150,'$W_D$',OR,'end',13)+T(34,250,'中性',GR,'end',13)+T(240,yb_+70,'紅色一對：閘極多的 $ΔQ_m$，和矽裡跟著多的 $ΔQ_s$',RED,'middle',14)
F['e2']=svg(344,b,'量電容時新加的一對電荷在哪裡。堆積在表面，空乏在空乏區底部，強反轉低頻在表面電子，強反轉高頻在空乏區底部')
