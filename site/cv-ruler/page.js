{
// 物理：d_ox=10 nm、N_A=1e17、300 K；講義 128 頁的精確式
const q=1.602e-19,VT=.0259,ni=1e10,es=1.036e-12,Cox=3.45e-7,NA=1e17,LD=Math.sqrt(es*VT/(q*NA)),up=Math.log(NA/ni),r=(ni/NA)**2,E0=es/Cox*1e7;
const F=(u,m=1)=>Math.sqrt(Math.max(1e-18,Math.exp(-u)+u-1+m*r*(Math.exp(u)-u-1)));       // m=0：沒有少數載子
const Qs=(u,m=1)=>Math.sign(u)*Math.SQRT2*es*VT/LD*F(u,m);                                 // 大小，C/cm²
const xb=(u,m=1)=>Math.abs(u)<1e-3?LD*1e7:LD*Math.SQRT2*F(u,m)/Math.abs(1-Math.exp(-u)+m*r*(Math.exp(u)-1))*1e7; // 電荷增量的平均深度，nm
const VG=(u,m=1)=>u*VT+Qs(u,m)/Cox,inv=(v,m=1)=>{let a=-40,b=200;for(let i=0;i<70;i++){const c=(a+b)/2;VG(c,m)<v?a=c:b=c}return a};
const W=u=>Math.sqrt(2*es*Math.max(0,u)*VT/(q*NA))*1e7,Wm=W(2*up),Vth=2*up*VT+q*NA*Wm*1e-7/Cox;
const at=(v,mode)=>{const u=inv(v,mode===2?0:1),x=mode===0?xb(u):xb(mode===1?Math.min(u,2*up):u,0);return{u,x,c:E0/(E0+x),w:mode===2?W(u):Math.min(W(u),Wm)}};
math(document.body);
const NAMES=['低頻','高頻','V_G 掃太快'];
const axis=(l,t,r,b)=>P([[l,t-6],[l,b],[r,b]],'dim',1.2),dash='stroke-dasharray="4 4"';

{const s={v:2.5,m:1},v0=-2,v1=3.5,CV=[0,1,2].map(m=>R(220,v0,v1).map(v=>[v,at(v,m).c]));
const d=fig('f0',470,w=>{const l=54,r=w-14,px=(r-l-10)/(E0+190),S=l+10+E0*px,X=x=>S+x*px,a=at(s.v,s.m),t=44,b=172,t2=246,b2=428,Xv=v=>l+(v-v0)/(v1-v0)*(r-l),Y=c=>b2-c/1.05*(b2-t2),G=S-E0*px,x=X(a.x);
 const f=$('f0');f.dataset.c=a.c;f.setAttribute('aria-label',`${['低頻','高頻','深度空乏'][s.m]}量測，電荷增量在 ${a.x.toFixed(0)} 奈米深，C/Cox ${a.c.toFixed(2)}`);
 const inversion=s.m<2?Math.max(0,s.v-Vth):0;
 return `<rect x="${l-6}" y="${t}" width="${G-l+6}" height="${b-t}" fill="var(--dim)"/><rect x="${G}" y="${t}" width="${S-G}" height="${b-t}" fill="var(--soft)" stroke="var(--dim)"/><rect x="${S}" y="${t}" width="${r-S}" height="${b-t}" fill="none" stroke="var(--dim)"/><rect x="${S}" y="${t}" width="${a.w*px}" height="${b-t}" fill="var(--dim)" opacity=".22"/>`
 +(inversion?`<rect x="${S}" y="${t}" width="${3+3*Math.min(inversion,2)}" height="${b-t}" fill="var(--q)"/>`:'')
 +P([[G,t-4],[G,b+4]],'e',4)+P([[x,t-4],[x,b+4]],'e',4)+P([[G,b+16],[x,b+16]],'e',1.6)+P([[G,b+11],[G,b+21]],'e',1.6)+P([[x,b+11],[x,b+21]],'e',1.6)
 +T(G,b+40,`距離 ${E0.toFixed(0)} + ${a.x<1?'<1':a.x.toFixed(0)} = ${(E0+a.x).toFixed(0)} nm`,'start','e')
 +T(l-6,t-14,'閘極')+T(Math.max(l+32,(G+S)/2-14),t-14,'氧化層')+T(r,t-14,'p 型矽','end')
 +(a.w*px>74?T(X(a.w/2)+(inversion?6:0),t+24,'空乏區','middle'):'')+(inversion?T(X(0)+16,b-12,'反轉層','start','q'):'')
 +axis(l,t2,r,b2)+[0,1,2].filter(m=>m!==s.m).map(m=>P(CV[m].map(p=>[Xv(p[0]),Y(p[1])]),'dim',1.3)).join('')+P(CV[s.m].map(p=>[Xv(p[0]),Y(p[1])]),'ink',3)
 +P([[Xv(Vth),t2+4],[Xv(Vth),b2]],'dim',1.2,'stroke-dasharray="2 4"')+T(Xv(Vth),b2+19,sub('V','th'),'middle')+T(Xv(0),b2+19,'0','middle')
 +`<circle cx="${Xv(s.v)}" cy="${Y(a.c)}" r="6" fill="var(--e)"/>`+T(l-8,t2+2,sub('C/C','ox'),'end')+T(l-8,Y(1)+16,'1','end')+T(r,b2+19,sub('V','G'),'end')
 +T(r,Y(at(3.5,0).c)+20,'低頻','end')+T(r,Y(at(3.5,1).c)-9,'高頻','end')+T(r,Y(at(3.5,2).c)+19,'深度空乏','end')
 +T(s.v>2.4?Math.min(Xv(s.v)-12,r-74):Xv(s.v)+12,Y(a.c)+(a.c>.8?24:-14),a.c.toFixed(2),s.v>2.4?'end':'start','e')});
const set=knob('k0','v0','$V_G$',v0,v1,.01,2.5,'V',2,v=>{s.v=v;d()});
NAMES.forEach((t,i)=>{const e=document.createElement('button');e.innerHTML=t.replace('V_G','$V_G$');e.id='m'+i;math(e);e.classList.toggle('on',i===1);e.onclick=()=>{s.m=i;[...$('p0').children].forEach(c=>c.classList.toggle('on',c===e));d()};$('p0').append(e)})}

{const s={v:1.32},C=R(200,-.5,3.5).map(v=>[v,inv(v)*VT]),d=fig('f2',400,w=>{const l=54,r=w-14,t=22,b=236,X=v=>l+(v+.5)/4*(r-l),Y=u=>b-(u+.12)/1.3*(b-t),a=at(s.v,0),f=$('f2'),bx=l+(r-l)*a.c,y=306;f.dataset.c=a.c;f.setAttribute('aria-label',`表面電位 ${(a.u*VT).toFixed(2)} 伏特，氧化層分到 ${(a.c*100).toFixed(0)}%`);
 return axis(l,t,r,b)+P([[l,Y(2*up*VT)],[r,Y(2*up*VT)]],'dim',1.2,dash)+T(l+8,Y(2*up*VT)-8,`2${sub('V','p')} = ${(2*up*VT).toFixed(2)} V`)+P([[X(Vth),t],[X(Vth),b]],'dim',1.2,'stroke-dasharray="2 4"')+T(X(Vth),b+19,sub('V','th'),'middle')+T(X(0),b+19,'0','middle')
 +P(C.map(p=>[X(p[0]),Y(p[1])]),'ink',3)+`<circle cx="${X(s.v)}" cy="${Y(a.u*VT)}" r="6" fill="var(--e)"/>`+T(l-8,t+2,sub('V','s'),'end')+T(r,b+19,sub('V','G'),'end')
 +T(X(s.v)+(s.v>2.6?-6:12),Y(a.u*VT)+(a.u<4?-14:26),`${(a.u*VT).toFixed(2)} V`,s.v>2.6?'end':'start','e')
 +`<rect x="${l}" y="${y}" width="${bx-l}" height="34" fill="var(--q)"/><rect x="${bx}" y="${y}" width="${r-bx}" height="34" fill="var(--e)"/>`
 +T(l,y-12,`氧化層 ${(a.c*100).toFixed(0)} mV`,'start','q')+T(r,y-12,`半導體 ${(100-a.c*100).toFixed(0)} mV`,'end','e')+T(l,y+60,`屏蔽完成 ${(a.c*100).toFixed(0)}%，也就是 ${sub('C/C','ox')} = ${a.c.toFixed(2)}`)});knob('k2','v2','$V_G$',-.5,3.5,.01,1.32,'V',2,v=>{s.v=v;d()})}

{const s={o:5,i:0},U=R(300,-9,2*up+9),sh=(u,o,i)=>-q*o*1e11/Cox+q*i*1e11*(u-up)*VT/Cox,c=u=>E0/(E0+xb(Math.min(u,2*up),0)),d=fig('f4',330,w=>{const l=54,r=w-14,t=20,b=286,v0=-2.2,v1=3,X=v=>l+(v-v0)/(v1-v0)*(r-l),Y=y=>b-y/1.05*(b-t),cv=(o,i)=>U.map(u=>[VG(u)+sh(u,o,i),c(u)]).filter(p=>p[0]>=v0&&p[0]<=v1).map(p=>[X(p[0]),Y(p[1])]),f=sh(0,s.o,s.i);$('f4').dataset.f=f;$('f4').setAttribute('aria-label',`平帶電壓 ${f.toFixed(2)} 伏特`);
 return axis(l,t,r,b)+P(cv(0,0),'dim',1.4,dash)+P(cv(s.o,s.i),'ink',3)+[[0,'dim'],[f,'e']].map(([v,k])=>`<circle cx="${X(v)}" cy="${Y(c(0))}" r="5.5" fill="var(--${k})"/>`).join('')
 +T(r,t+6,`平帶點移動 ${f>0?'+':f<0?'−':''}${Math.abs(f).toFixed(2)} V`,'end','e')+T(l-8,t+2,sub('C/C','ox'),'end')+T(X(0),b+19,'0','middle')+T(r,b+19,sub('V','G'),'end')});
knob('k4','o4','$Q_{ox}/q$',-10,10,.5,5,'',1,v=>{s.o=v;d()});knob('k4','i4','$D_{it}$',0,20,.5,0,'',1,v=>{s.i=v;d()});
const n=document.createElement('p');n.className='src';n.textContent='單位：$Q_{ox}/q$ 是 $10^{11}$ cm⁻²，$D_{it}$ 是 $10^{11}$ cm⁻²eV⁻¹。';math(n);$('k4').append(n)}

const Q=[
['說明強反轉層的電場屏蔽效應，以及它對 MOS(p) 結構 C–V 特性的影響。','強反轉下，$V_G$ 的增量 $\\Delta V_G$ 由強反轉層電荷增量 $\\Delta Q_{inv}$ 承擔，新增的電力線中止於強反轉層。由波茲曼關係，極小的 $\\Delta V_s$ 就能產生極大的 $\\Delta Q_{inv}$，所以 $\\Delta V_{ox}\\approx-\\Delta Q_{inv}/C_{ox}\\approx\\Delta V_G$、$\\Delta V_s\\approx0$、$V_s\\approx2V_p$。空乏區與閘極隔離，寬度停在 $W_{D(max)}$。對 C–V 的影響：$C_s=dQ_s/dV_s\\to\\infty$，低頻時 $C\\approx C_{ox}$，MOS 如同具起始電壓 $V_{th}$ 的平行板電容。高頻時少數載子跟不上，對訊號的屏蔽能力降低，$C=C_{min}$。',['電力線增量中止於強反轉層，$\\Delta V_{ox}\\approx\\Delta V_G$、$\\Delta V_s\\approx0$（3 分）','原因是波茲曼關係（2 分）','$V_s\\approx2V_p$、$W_D=W_{D(max)}$，不再隨 $V_G$ 變（2 分）','低頻 $C\\approx C_{ox}$，並提到頻率越高屏蔽越差（3 分）']],
['畫出理想 MOS(p) 結構的低頻、高頻、深度空乏 C–V 曲線，標出 $C_{ox}$、$C_{fb}$、$C_{min}$、$V_{th}$，並說明差別的原因。','三條在 $V_G\\lt V_{th}$ 重合：堆積區 $C\\approx C_{ox}$，$V_G=0$ 時是 $C_{fb}$，之後隨 $W_D$ 變寬而下降。這段由多數載子回應，與頻率無關。$V_G>V_{th}$ 後分開：低頻由少數載子電子在表面回應，回升到 $C_{ox}$；高頻時電子跟不上，由空乏區邊緣的電洞回應，停在 $C_{min}$；直流 $V_G$ 調升太快時反轉層來不及建立，$W_D>W_{D(max)}$，曲線低於 $C_{min}$，放慢或停下後恢復。',['三條曲線的形狀正確，$V_{th}$ 前重合（3 分）','四個標示都在正確位置（2 分）','說出多數載子與少數載子的分工（3 分）','深度空乏的原因是 $V_G$ 調升過快，並寫出 $W_D>W_{D(max)}$（2 分）']],
['理想 MOS(p)：$d_{ox}=10$ nm、$N_A=10^{17}$ cm⁻³、$V_p=0.417$ V、$\\varepsilon_{ox}=3.45\\times10^{-13}$ F/cm、$\\varepsilon_s=1.036\\times10^{-12}$ F/cm。求 $C_{ox}$、$W_{D(max)}$、$C_{min}$。','$C_{ox}=3.45\\times10^{-13}/10^{-6}=3.45\\times10^{-7}$ F/cm²。$W_{D(max)}=\\sqrt{4\\varepsilon_sV_p/qN_A}=1.04\\times10^{-5}$ cm，也就是 104 nm。$C_{s}=\\varepsilon_s/W_{D(max)}=9.97\\times10^{-8}$ F/cm²。串接得 $C_{min}=7.73\\times10^{-8}$ F/cm²，約 $0.22\\,C_{ox}$。用尺驗算：$30/(30+104)=0.22$。',['$C_{ox}=3.45\\times10^{-7}$ F/cm²，單位正確（3 分）','$W_{D(max)}=104$ nm（4 分）','用串接而不是相加，得 $C_{min}=7.73\\times10^{-8}$ F/cm²（3 分）']],
['同學寫：「高頻時反轉層的電子消失了，所以電容降到 $C_{min}$。」指出錯在哪裡。如果電子真的不在，曲線會長什麼樣？','反轉層由緩慢的直流 $V_G$ 建立，高頻量測時仍然存在，$W_D$ 也因此停在 $W_{D(max)}$。改變的是<b>增量</b>：電子來不及隨 $v_g$ 增減，$dQ_s$ 改由空乏區邊緣的電洞提供。如果電子真的不在，就沒有屏蔽，$W_D$ 會繼續變寬，電容低於 $C_{min}$ 並隨 $V_G$ 下降，那是深度空乏。',['分清楚直流建立的電荷和交流的電荷增量（4 分）','高頻時由空乏區邊緣的多數載子回應（3 分）','電子不在的情況是深度空乏，$C\\lt C_{min}$（3 分）']],
['n-MOSFET 的源極、汲極和基體都接地，用 1 MHz 量閘極電容，$V_G>V_{th}$ 時會得到 $C_{ox}$ 還是 $C_{min}$？為什麼和 MOS 電容不同？','接近 $C_{ox}$。MOS 電容的電子靠空乏區再生，很慢，1 MHz 跟不上。MOSFET 的電子由 n⁺ 源、汲極供應，約 ps 就到，遠快於 1 MHz 的週期，所以電子能在表面回應，屏蔽成立，電容呈現低頻的樣子（長通道的傳輸時間也要遠短於週期）。',['答案是 $C_{ox}$（3 分）','MOS 電容的電子靠再生，速度慢（3 分）','MOSFET 由 S/D 供應，約 ps（4 分）']]
];
practice('cv-ruler',Q);
window.PHYS={F,Qs,xb,VG,inv,at,Vth,Wm,up,VT,LD,r,Cox,es,q,NA,E0};
}
