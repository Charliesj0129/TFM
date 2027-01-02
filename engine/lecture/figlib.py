"""講義圖庫：線、字、電荷、能帶。所有圖共用同一組元件參數，顏色固定。"""
import numpy as np,re,math,random
INK,BLUE,OR,PU,GR,G,RED='#17181b','#1d5fd1','#b4530a','#7a2bb5','#555b66','#8a8f99','#b3261e'
GAT,OXF,SIF,NPL,DEPF,BF,OF='#c9cdd6','#dbe8fb','#f6f7f9','#dfe4ee','#fdf0e5','#a9c5f7','#f7c9a6'
W=480
F={}
def _m(s,z):
    """迷你數學：字母斜體，_x 或 _{..} 下標，^ 上標"""
    o='';i=0
    while i<len(s):
        c=s[i]
        if c in'_^':
            if s[i+1]=='{':
                j=s.index('}',i);t=s[i+2:j];i=j+1
            else:t=s[i+1];i+=2
            d=.24*z if c=='_' else -.38*z
            o+=f'<tspan dy="{d:.1f}" font-size="{z*.72:.1f}" font-style="normal">{t}</tspan><tspan dy="{-d:.1f}" font-size="0.1">\u200b</tspan>';continue
        j=i
        while j<len(s) and s[j] not in'_^':j+=1
        t=s[i:j];o+=re.sub(r'([A-Za-zα-ωℰ]+)',r'<tspan font-style="italic">\1</tspan>',t);i=j
    return o
MF="'STIX Two Text','Times New Roman',serif"
def T(x,y,s,c=INK,a='start',z=15,w=400,halo=True,r=None):
    s=s.replace('<','\x02').replace('>','\x03');p=s.split('$');o=''
    for k,t in enumerate(p):
        if not t:continue
        if k%2:
            t=t.replace('-','−');o+=f'<tspan font-family="{MF}" font-size="{z*1.1:.1f}" font-weight="400">{_m(t,z*1.1)}</tspan>'
        else:o+=t
    o=o.replace('\x02','&lt;').replace('\x03','&gt;')
    h=' paint-order="stroke" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"' if halo else ''
    tr=f' transform="rotate({r} {x:.1f} {y:.1f})"' if r is not None else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}" text-anchor="{a}" font-size="{z}" font-weight="{w}"{h}{tr}>{o}</text>'
def L(x0,y0,x1,y1,c=INK,w=1.8,d=''):return f'<path d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
def P(p,c=INK,w=2.4,d='',f='none',o=1):return '<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+f'" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'+(f' stroke-dasharray="{d}"' if d else '')+(f' opacity="{o}"' if o<1 else '')+'/>'
def A(x0,y0,x1,y1,c=INK,w=1.6,two=False,s=6,d=''):
    t=math.atan2(y1-y0,x1-x0);o=L(x0,y0,x1,y1,c,w,d)
    def hd(x,y,t):return f'<path d="M{x-s*math.cos(t-.42):.1f} {y-s*math.sin(t-.42):.1f}L{x:.1f} {y:.1f}L{x-s*math.cos(t+.42):.1f} {y-s*math.sin(t+.42):.1f}Z" fill="{c}" stroke="{c}" stroke-width=".8" stroke-linejoin="round"/>'
    return o+hd(x1,y1,t)+(hd(x0,y0,t+math.pi) if two else '')
def V2(x,y0,y1,c=RED,w=1.5):
    s=min(6,abs(y1-y0)/2.3);return A(x,y0,x,y1,c,w,True,s)
H2=lambda x0,x1,y,c=RED,w=1.5:A(x0,y,x1,y,c,w,True,min(6,abs(x1-x0)/2.3))
def R(x,y,w,h,f='none',c=INK,sw=1.6,d=''):return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" stroke="{c}" stroke-width="{sw}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
def FL(t,b,c,o=1):return '<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in t)+'L'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in b[::-1])+f'Z" fill="{c}" opacity="{o}"/>'
D=lambda x,y,c=INK,r=4.5:f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.3"/>'
EL=lambda x,y,r=4.2:f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{BLUE}"/>'
HO=lambda x,y,r=4.2:f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
IO=lambda x,y,r=5,c=OR:f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{c}" stroke-width="1.5"/><path d="M{x-r*.5:.1f} {y:.1f}H{x+r*.5:.1f}" stroke="{c}" stroke-width="1.5"/>'
PL=lambda x,y,c=RED,s=3.6:f'<path d="M{x-s:.1f} {y:.1f}H{x+s:.1f}M{x:.1f} {y-s:.1f}V{y+s:.1f}" stroke="{c}" stroke-width="1.8"/>'
N=lambda x,y,t,c=INK:f'<circle cx="{x}" cy="{y}" r="11.5" fill="#fff" stroke="{c}" stroke-width="1.8"/><text x="{x}" y="{y+5.2}" text-anchor="middle" font-size="15" font-weight="700" fill="{c}">{t}</text>'
def svg(h,b,lab):return f'<svg viewBox="0 0 {W} {h}" role="img" aria-label="{lab}" font-family="\'Noto Sans TC\',sans-serif">{b}</svg>'
# ---- 模型（伏特；a0=2|Vp|，gam 是基體係數） ----
a0,gam,vt=.8333,.42,.02585;Vp=a0/2
ub=np.exp(-a0/vt)
Fr=lambda p:np.sqrt(np.maximum(vt*np.exp(-p/vt)+p-vt+ub*(vt*np.exp(np.minimum(p/vt,90))-p-vt),0))
ion=lambda p:gam*np.sqrt(np.maximum(p,0));VT0=a0+float(ion(a0))
def Vs_of(Vg):
    lo,hi=-1.,2.5
    for _ in range(90):
        mi=(lo+hi)/2;g=mi+gam*np.sign(mi)*Fr(mi);lo,hi=(mi,hi) if Vg>g else (lo,mi)
    return lo
def prof(Vs,n=900):
    if abs(Vs)<1e-3:return np.array([0,3.]),np.array([0,0.])
    V=Vs*np.geomspace(1,2e-3,n);f=2*np.sqrt(a0)*Fr(V);dx=np.abs(np.diff(V))*2/(f[1:]+f[:-1]);return np.concatenate([[0],np.cumsum(dx)]),V
Ec,Ei,Ev=Vp+.56,Vp,Vp-.56
CHI,CHO=1.75,.65
def band(y0,sc,VG,Vfb=0,xg=40,x0=92,xs=152,xe=440,Wp=190,vac=False,ev=True,ei=True,lab=True,oxv=False,Vxfb=0,c=INK,names=True):
    """y0=基板費米能階 y。Vxfb：平帶時氧化層壓降（固定電荷造成）"""
    Y=lambda e:y0-e*sc;Vs=Vs_of(VG-Vfb);xx,V=prof(Vs);X=lambda u:xs+u*Wp
    pv=[(X(a),b) for a,b in zip(xx,V) if X(a)<xe];pv.append((xe,0.))
    DE=CHI-CHO;ts=Ec-Vs+DE;tm=-VG+Ec+DE+(Vfb-Vxfb)
    b=''
    if vac:
        b+=P([(xg,Y(tm+CHO)),(x0,Y(tm+CHO)),(xs,Y(ts+CHO))]+[(a,Y(Ec-v+CHI)) for a,v in pv],'#1a7f8c',2)
    b+=P([(x0,Y(-VG)+(0 if not oxv else 0)),(x0,Y(tm)),(xs,Y(ts)),(xs,Y(Ec-Vs))],c,2.6)
    b+=L(xg,Y(-VG),x0,Y(-VG),PU,3)
    b+=P([(a,Y(Ec-v)) for a,v in pv],c,2.6)
    if ei:b+=P([(a,Y(Ei-v)) for a,v in pv],GR,1.6,'3 5')
    b+=L(xs,Y(0),xe,Y(0),PU,2.4)
    if ev:b+=P([(a,Y(Ev-v)) for a,v in pv],c,2.2)
    if names:
        b+=T(xe+5,Y(Ec)+5,'$E_c$')+(T(xe+5,Y(Ei)+5,'$E_i$',GR) if ei else '')+T(xe+5,Y(0)+5,'$E_{Fp}$',PU)+(T(xe+5,Y(Ev)+15,'$E_v$') if ev else '')
        b+=T(xg-4,Y(-VG)+5,'$E_{Fm}$',PU,'end')
    return b,dict(Y=Y,X=X,Vs=Vs,tm=tm,ts=ts,VG=VG,xg=xg,x0=x0,xs=xs,xe=xe,Wp=Wp,v=lambda x:float(np.interp((x-xs)/Wp,xx,V)),xx=xx,V=V)
