# ===== b1 理想 MOS 熱平衡（含真空能階） =====
y0=312;sc=92
b,d=band(y0,sc,0,0,vac=True);Y=d['Y'];x0,xs=92,152;tl='#1a7f8c'
b=R(40,24,52,30,GAT)+R(92,24,60,30,OXF)+R(152,24,288,30,SIF)+T(66,44,'閘極',a='middle',z=14,halo=False)+T(122,44,'SiO₂',a='middle',z=14,halo=False)+T(296,44,'p 型矽（$N_A$）',a='middle',z=14,halo=False)+L(92,54,92,Y(Ec+CHI-CHO),G,1,'2 4')+L(152,54,152,Y(Ec+CHI-CHO),G,1,'2 4')+b
DE=CHI-CHO
# 氧化層價帶
b+=P([(92,Y(0)),(92,Y(-1.0)),(152,Y(-1.0)),(152,Y(Ev))],INK,2.2)
b+=T(xs+293,Y(Ec+CHI)+5,'$E_{vac}$',tl)
b+=V2(62,Y(0),Y(Ec+CHI))+T(58,Y(1.45),'$qφ_m$',RED,'end')
b+=V2(216,Y(Ec),Y(Ec+CHI))+T(223,Y(Ec+.95),'$qχ$',RED)
b+=V2(388,Y(0),Y(Ec+CHI))+T(395,Y(Ec+.95),'$qφ_s$',RED)
b+=V2(254,Y(Ev),Y(Ec))+T(261,Y(.62),'$E_g$ = 1.12 eV',RED)
b+=V2(186,Y(0),Y(Ei))+T(193,Y(.16),'$q|V_p|$',RED)
b+=V2(162,Y(Ec),Y(Ec+DE))+T(168,Y(Ec+.62),'$ΔE_c$',RED)
b+=V2(122,Y(-1.0),Y(Ec+DE))+T(122,Y(.72),'$E_g$',RED,'middle')+T(122,Y(.72)+19,'≈ 9 eV',RED,'middle',13)
b+=H2(92,152,Y(-1.0)+14,INK)+T(122,Y(-1.0)+32,'$d_{ox}$',a='middle')
b+=A(150,Y(-1.0)+46,452,Y(-1.0)+46,GR)+T(458,Y(-1.0)+51,'$x$')+T(152,Y(-1.0)+64,'0',a='middle',z=13)+T(92,Y(-1.0)+64,'$-d_{ox}$',a='middle',z=13)
F['b1']=svg(int(Y(-1.0)+74),b,'理想 MOS 結構熱平衡的能帶圖。上方是結構，下方標出真空能階、金屬和矽的功函數、電子親和力、Ec、Ei、費米能階、Ev、矽和氧化層的能隙、費米電位、氧化層厚度，全部水平')
# ===== stack =====
def stack(VG,Vfb,mode,title,struct=True):
    Vt=VG-Vfb;Vs=Vs_of(Vt);Vox=Vt-Vs;xg,x0,xs,xe,Wp=46,98,158,440,184;xx,V=prof(Vs);X=lambda u:xs+u*Wp
    b=T(8,22,title,z=17,w=700);y=40;sgn=1 if Vt>0 else -1
    Wd=float(np.interp(-.0,[0],[0])) if Vs<=0 else min(1.,math.sqrt(min(Vs,a0)/a0));xW=X(Wd)
    E_=np.sign(Vs)*Fr(V);Eo=3*E_[0]
    if struct:
        b+=R(xg,y,52,66,GAT)+R(x0,y,60,66,OXF)+R(xs,y,xe-xs,66,SIF)
        if Vs>0:b+=R(xs,y,xW-xs,66,DEPF,'none',0)+L(xW,y,xW,y+66,OR,1.5,'5 4')
        b+=R(xs,y,xe-xs,66,'none')
        n=5;ys=[y+9+i*12 for i in range(n)]
        if mode in('acc','pos'):
            for i,yy in enumerate(ys):
                b+=IO(x0-7,yy,4.4,INK)+A(xs+4,yy,x0+2,yy,BLUE,1.3,s=5)+HO(xs+8,yy,4)
                if mode=='acc':b+=HO(xs+18,yy+(3 if i%2 else -3),3.4) if i<4 else ''
            b+=T(300,y+30,'中性：電洞抵消離子',GR,'middle',14,halo=False)+T(122,y+63,'',z=1)
        else:
            ends=[xs+20,xs+58,xs+96,xs+34,xs+76]
            if mode=='inv':
                ends=[xs+6,xs+62,xs+6,xs+118,xs+6]
            for yy,e in zip(ys,ends):
                b+=PL(x0-7,yy)+A(x0,yy,e-(4 if e<xs+10 else 7),yy,BLUE,1.2,s=5)+(EL(e,yy,4) if e<xs+10 else IO(e,yy,5))
            b+=T((xW+xe)/2,y+28,'中性區',GR,'middle',14,halo=False)
            if xe-xW>70:b+=T((xW+xe)/2,y+47,'（有電洞）',GR,'middle',13,halo=False)
        if mode=='dep':b+=R(x0+22,y-5,xW+12-x0-22,76,'none',GR,1.3,'3 3')+T(xe,y-6,'虛線框：高斯面 $S_1$',GR,'end',13)
        b+=T(xg+18,y+38,'閘極',a='middle',z=13,halo=False);y+=84
    bot=[]
    def ax(yb,t,yt):
        return A(30,yb,xe+14,yb,INK,1.5)+T(xe+18,yb+5,'$x$')+T(8,yt,t)
    # rho
    yb=y+52;b+=ax(yb,'$ρ(x)$',y+12);hm=40*(.45+.55*min(1,abs(Vox)/.75))
    if sgn>0:
        b+=R(x0-7,yb-hm,7,hm,RED,'none',0)+T(x0-11,yb-hm+12,'$Q_m$',RED,'end')
        b+=R(xs,yb,xW-xs,15,OF,'none',0)+T(xW-8 if mode=='dep' else xs+110,yb+32,'$Q_{dep}=-qN_AW_D$',OR,'end' if 0 else 'middle',14)+T(xe-4,yb+20,'$-qN_A$',OR,'end',13)+L(xW,yb+15,xe-46,yb+15,OR,1,'3 3')
        if mode=='inv':b+=R(xs,yb,6,42,BLUE,'none',0)+T(xs+10,yb+48,'$Q_{inv}$',BLUE)
    else:
        b+=R(x0-7,yb,7,hm,INK,'none',0)+T(x0-11,yb+hm-2,'$Q_m$',INK,'end')+P([(xs,yb),(xs,yb-hm-4),(xs+4,yb-hm*.38),(xs+10,yb-hm*.14),(xs+22,yb)],INK,1.4,f='#d9dce3')+T(xs+22,yb-hm*.55,'$Q_s$（電洞）',INK)
    y=yb+(64 if sgn>0 else 58)
    # E
    sE=(.3 if mode=='inv' else .3)*100
    he=abs(Eo)*sE;k=72/he if he>72 or mode=='dep' else 1.;sE*=k;he=abs(Eo)*sE
    yb=y+(max(he,30)+8 if sgn>0 else 22);b+=ax(yb,'$ℰ(x)$',y+12 if sgn>0 else yb-10)
    ps=[(X(a),yb-e*sE) for a,e in zip(xx,E_) if X(a)<xe]+[(xe,yb)]
    if sgn>0:ps=[q for q in ps if q[0]<=xW+1]+[(xW,yb),(xe,yb)]
    b+=FL([(x0,yb-Eo*sE),(xs,yb-Eo*sE)],[(x0,yb),(xs,yb)],OXF)+FL(ps,[(ps[-1][0],yb),(xs,yb)][::-1],DEPF if sgn>0 else '#eceef2')
    b+=P([(30,yb),(x0,yb),(x0,yb-Eo*sE),(xs,yb-Eo*sE)]+ps,BLUE,2.5)
    b+=T(x0-5,yb-Eo*sE+6,'$ℰ_{ox}$',BLUE,'end')+T(xs+8,yb-E_[0]*sE+(-4 if sgn>0 else 14),'$ℰ_s=(ε_{ox}/ε_s)ℰ_{ox}≈ℰ_{ox}/3$',BLUE,z=14)
    b+=T(x0+30,yb-Eo*sE*.5+5,'$V_{ox}$',RED,'middle',halo=False)+(A(xs+(xW-xs)*.3,yb+13,xs+(xW-xs)*.22,yb-7,RED,1.2,s=5)+T(xs+(xW-xs)*.3+5,yb+21,'這塊面積是 $V_s$',RED,z=14) if sgn>0 else '')
    y=yb+(42 if sgn>0 else max(he,30)+10)
    # V
    sV=58 if mode!='inv' else 50
    if sgn>0:yb=y+Vt*sV+10
    else:yb=y+24
    b+=ax(yb,'$V(x)$',y-2 if sgn>0 else yb-12)
    pv=[(X(a),yb-v*sV) for a,v in zip(xx,V) if X(a)<xe]+[(xe,yb)]
    b+=P([(30,yb-Vt*sV),(x0,yb-Vt*sV),(xs,yb-Vs*sV)]+pv,BLUE,2.5)
    if sgn>0:
        b+=L(xs,yb-Vs*sV,xs+92,yb-Vs*sV,G,1.1,'3 4')+L(x0,yb-Vt*sV,xs+92,yb-Vt*sV,G,1.1,'3 4')+V2(xs+80,yb-Vt*sV,yb-Vs*sV)+T(xs+87,yb-(Vt+Vs)/2*sV+5,'$V_{ox}$',RED)+V2(xs+80,yb-Vs*sV,yb)+T(xs+87,yb-Vs*sV/2+5,'$V_s$'+('$≈2|V_p|$' if mode=='inv' else ''),RED)+T(x0-6,yb-Vt*sV-6,'$V_G$',RED,'end')
    else:
        yy=yb-Vt*sV;b+=L(x0,yy,xs+96,yy,G,1.1,'3 4')+V2(xs+84,yb,yy)+T(xs+91,(yb+yy)/2+5,('$V_{ox}$，幾乎是全部的 $V_G$' if mode=='acc' else '$|V_{ox0}|$'),RED)+T(36,yy+17,'$V_G$' if mode=='acc' else '',RED)
        b+=T(xs+10,yb-8,'$V_s≈0$' if mode=='acc' else '$|V_{s0}|$（很小）',RED)
    y=(yb if sgn>0 else yb-Vt*sV)+(22 if sgn>0 else 26)
    # band
    sb=62;vc=mode=='pos';top=max(-VG+Ec+(CHI-CHO)+Vfb,Ec-Vs+(CHI-CHO))+(CHO if vc else 0);y0=y+top*sb+8
    bb,d=band(y0,sb,VG,Vfb,xg,x0,xs,xe,Wp,vac=vc);Y=d['Y'];b+=bb
    if vc:b+=T(xe+5,Y(Ec+CHI)+5,'$E_{vac}$','#1a7f8c')+V2(xg+20,Y(0),Y(Ec+CHI+Vfb))+T(xg+15,Y(1.5),'$qφ_m$',RED,'end')+V2(xe-50,Y(0),Y(Ec+CHI))+T(xe-44,Y(Ec+.9),'$qφ_s$',RED)+V2(xs+150,Y(Ec),Y(Ec+CHI))+T(xs+156,Y(Ec+.9),'$qχ$',RED)
    ybot=Y(min(-VG,Ev-Vs if Vs>0 else Ev,Ev))+12
    if VG!=0:
        b+=L(xg,Y(0),xs,Y(0),G,1.1,'3 4')+V2(xg+14,Y(0),Y(-VG))+T(xg+21,Y(-VG/2)+5,'$qV_G$',RED)
    b+=L(xs,Y(Ec),xW+10 if sgn>0 else xs+70,Y(Ec),G,1.1,'3 4')
    if sgn>0:
        xa=xs+16;va=d['v'](xa);b+=V2(xs+5,Y(Ec)+1,Y(Ec-Vs)-1)+T(xs+13,Y(Ec)-7,'$qV_s$'+('$=2q|V_p|$' if mode=='inv' else ''),RED)
        xr=xW+26 if xW+26<xe-40 else xe-44;b+=V2(xr,Y(0),Y(Ei)-1)+T(xr+6,Y(Ei/2)+4,'$q|V_p|$',RED,z=13)
        b+=L(xW,Y(Ec)-4,xW,ybot+12,OR,1.2,'4 4')+H2(xs,xW,ybot+4,OR)+T((xs+xW)/2,ybot+22,'$W_{D(max)}$' if mode=='inv' else '$W_D$',OR,'middle')+H2(x0,xs,ybot+4,INK)+T((x0+xs)/2,ybot+22,'$d_{ox}$',a='middle')
        if mode=='inv':
            for k in range(7):b+=EL(xs+5+(k%4)*7,Y(Ec-Vs)-6-(7 if k>3 else 0),2.9)
            xi=next(q for q in np.linspace(xs,xW,400) if d['v'](q)<=Ei);b+=D(xi,Y(0),PU,4)+L(xi,Y(0),xi,ybot+4,GR,1,'2 3')+T(xi+2,ybot+46,'$x_i$：$E_i$ 碰到 $E_{Fp}$',GR,z=13)
    else:
        for k in range(5):b+=HO(xs+6+k*6.5,Y(Ev-Vs)+8+(k*1.2),3)
        if mode=='pos':
            b+=T(xs+34,Y(Ec)-12,'$qV_{s0}$',RED)+V2(xs+28,Y(Ec)-14,Y(Ec)-1,RED) if 0 else T(xs+12,Y(Ec-Vs)-7,'往上翹 $q|V_{s0}|$',RED,z=14)
            yA=Y(d['tm']);yB=Y(d['ts']);b+=L(x0,yA,xs+52,yA,G,1.1,'3 4')+L(xs,yB,xs+52,yB,G,1.1,'3 4')+V2(xs+40,yA,yB)+T(xs+47,(yA+yB)/2+5,'$q|V_{ox0}|$',RED)
        else:b+=T(xs+12,Y(Ec-Vs)-7,'往上翹，$V_s<0$',RED,z=14)
        b+=H2(x0,xs,ybot+4,INK)+T((x0+xs)/2,ybot+22,'$d_{ox}$',a='middle')
    return svg(int(ybot+(56 if mode=='inv' else 30)),b,re.sub(r'[$<>{}|_]','',title)+'。由上到下是結構、電荷、電場、電位和能帶，共用同一個深度座標')
F['b2']=stack(.62,0,'dep','空乏：$0<V_s<2|V_p|$')
F['c2']=stack(-.62,0,'acc','堆積：$V_G<0$')
F['c3']=stack(VT0+.45,0,'inv','強反轉：$V_G>V_{th}$')
F['f3']=stack(0,.55,'pos','熱平衡：$φ_{ms}>0$，$V_G=0$')
