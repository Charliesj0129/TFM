{
const $=i=>document.getElementById(i),K=(s,d)=>katex.renderToString(s,{throwOnError:false,displayMode:d});
const math=el=>{const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),a=[];while(w.nextNode())if(w.currentNode.data.includes('$'))a.push(w.currentNode);a.forEach(n=>{const s=document.createElement('span');s.innerHTML=n.data.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/\$\$([^$]+)\$\$|\$([^$]+)\$/g,(_,d,i)=>K((d||i).replace(/&lt;/g,'<').replace(/&amp;/g,'&'),!!d));n.replaceWith(...s.childNodes)})};
// 物理：全頁共用
const area=(v,o,m)=>{const u=Math.min(v,o/m);return o*u-m*u*u/2};          // V²，I_D = k_n × area
const q=x=>Math.sqrt(Math.max(0,1-x));                                      // 剛好夾止時 Qn(x)/Qn(0)，x 以 L 為 1
const dL=(dv,na)=>Math.sqrt(2*1.036e-12*Math.max(0,dv)/(1.602e-19*na))*1e4; // µm
const gain=L=>{const d=dL(1,1e18);return 2*(L-d)/(d/2)};                    // g_m r_o，V_G−V_th=1 V、ΔV_D=1 V
const sub=(a,b)=>`${a}<tspan dy="5" font-size="11">${b}</tspan><tspan dy="-5">&#8203;</tspan>`;
const T=(x,y,t,a='start',c='')=>`<text x="${x}" y="${y}" text-anchor="${a}" ${c?`style="fill:var(--${c})"`:''}>${t}</text>`;
const P=(pts,c,w=2.5,x='')=>`<path d="M${pts.map(p=>p[0].toFixed(1)+' '+p[1].toFixed(1)).join('L')}" fill="none" stroke="var(--${c})" stroke-width="${w}" ${x}/>`;
const R=(n,a,b)=>Array.from({length:n+1},(_,i)=>a+(b-a)*i/n);
const fig=(id,h,draw)=>{const s=$(id),go=()=>{const w=s.clientWidth;if(!w)return;s.setAttribute('viewBox',`0 0 ${w} ${h}`);s.style.height=h+'px';s.innerHTML=draw(w,h)};new ResizeObserver(go).observe(s);s.setAttribute('role','img');return go};
const knob=(host,id,label,a,b,st,v,u,d,f)=>{const l=document.createElement('label');l.className='k';l.innerHTML=`<span>${label}</span><input type="range" id="${id}" min="${a}" max="${b}" step="${st}" value="${v}"><output></output>`;math(l);const i=l.children[1],o=l.children[2],up=()=>{o.textContent=(+i.value).toFixed(d)+' '+u;f(+i.value)};i.oninput=up;$(host).append(l);const set=x=>{i.value=x;up()};up();return set};
math(document.body);

// 核心圖：上為 |Qn|/Cox 對 Vc，下為 I_D 對 V_D，共用橫軸
function core(id,s,ref){return fig(id,ref?452:430,(w)=>{const vm=2.4,l=54,r=w-14,X=v=>l+v/vm*(r-l),t0=26,b0=ref?216:200,om=ref?2.1:1.35,Y=u=>b0-u/om*(b0-t0),t1=b0+44,b1=ref?418:396,am=ref?1.72:.62,Z=a=>b1-Math.min(a,am*1.04)/am*(b1-t1),{v,o,m}=s,e=Math.max(0,o-m*v),ds=o/m,ve=Math.min(v,ds),A=area(v,o,m);
 $(id).setAttribute('aria-label',`面積 ${A.toFixed(3)} 平方伏特，汲極端剩餘電荷 ${e.toFixed(2)} 伏特`);$(id).dataset.a=A;
 const vs=R(120,0,Math.min(vm,Math.max(v,.001)));
 return `<path d="M${X(0)} ${Y(0)}V${Y(o)}L${X(ve)} ${Y(Math.max(0,o-m*ve))}V${Y(0)}z" fill="var(--qf)"/>`
 +P([[l,t0-8],[l,b0],[r,b0]],'dim',1.2)+P([[l,t1-6],[l,b1],[r,b1]],'dim',1.2)
 +(ref?P([[X(0),Y(1)],[X(.8),Y(0)]],'dim',1.2,'stroke-dasharray="4 4"')+P(R(80,0,vm).map(x=>[X(x),Z(area(x,1,1.25))]),'dim',1.2,'stroke-dasharray="4 4"'):'')
 +P([[X(0),Y(o)],[X(ds),Y(0)]],'q')+P([[X(v),v>ds?Y(0):Y(e)],[X(v),b1]],'dim',1.2,'stroke-dasharray="2 4"')
 +(e>.004?P([[X(v),Y(0)],[X(v),Y(e)]],'e',5):`<circle cx="${X(ds)}" cy="${Y(0)}" r="5" fill="var(--e)"/>`)
 +P(R(120,0,vm).map(x=>[X(x),Z(area(x,o,m))]),'ink',1.2,'opacity=".35"')+P(vs.map(x=>[X(x),Z(area(x,o,m))]),'ink',3)
 +(()=>{const d=.22,z=x=>b1-(A+e*(x-v))/am*(b1-t1);return P([[X(Math.max(0,v-d)),z(Math.max(0,v-d))],[X(v+d),z(v+d)]],'e',2.5)})()
 +`<circle cx="${X(v)}" cy="${Z(A)}" r="5.5" fill="var(--ink)"/>`
 +T(l-8,t0-2,sub('|Q','n')+'|','end','q')+T(r,b0+19,sub('V','c'),'end')+T(l-8,t1+2,sub('I','D'),'end')+T(r,b1+19,sub('V','D'),'end')
 +T(X(ds),b0+19,sub('V','D(sat)'),X(ds)>r-60?'end':'middle')
 +(e>.004?T(X(v)+10,Math.min(Y(e)-6,Y(0)-10),`汲極端剩 ${(e/o*100).toFixed(0)}%`,X(v)>r-130?'end':'start','e'):T(X(ds)+12,Y(0)-14,'汲極端剩 0%','start','e'))
 +(X(ve)-l>104?T(X(ve*.4),Y(o*.22),`面積 ${A.toFixed(2)}`,'middle','q'):T(X(ds*.5)+18,Y(o*.5)-(e/o>.4&&e/o<.8?34:14),`面積 ${A.toFixed(2)}`,'start','q'))
 +T(X(v)>r-90?r:X(v)+(Z(A)+24>b1-4?52:12),Z(A)+24>b1-4?b1-8:Z(A)+24,`${(A*1000).toFixed(0)} µA`,X(v)>r-90?'end':'start')})}
{const s={v:.4,o:1,m:1.25},d=core('f0',s);knob('k0','v0','$V_D$',0,2.4,.01,.4,'V',2,v=>{s.v=v;d()})}
{const s={v:.8,o:1,m:1.25},d=core('f2',s,1),a=knob('k2','v2','$V_D$',0,2.4,.01,.8,'V',2,v=>{s.v=v;d()}),b=knob('k2','o2','$V_G-V_{th}$',.4,2,.01,1,'V',2,v=>{s.o=v;d()}),c=knob('k2','m2','$m$',1,1.6,.01,1.25,'',2,v=>{s.m=v;d()});
 [['線性區',.08,1,1.25],['三極管區',.45,1,1.25],['剛好夾止',.8,1,1.25],['閘極加倍',2.2,2,1.25],['m 變大',2.2,1,1.6]].forEach(([t,v,o,m],i)=>{const e=document.createElement('button');e.textContent=t;e.onclick=()=>{a(v);b(o);c(m);[...$('p2').children].forEach(x=>x.classList.toggle('on',x===e))};$('p2').append(e);if(i===2)e.classList.add('on')});
 $('k2').addEventListener('input',()=>[...$('p2').children].forEach(x=>x.classList.remove('on')))}
// 連續方程式
{const s={x:.6},d=fig('f1',360,w=>{const l=54,r=w-14,X=x=>l+x*(r-l),b=168,t=22,Y=u=>b-u*(b-t)/1.05,b2=332,t2=212,Z=e=>b2-Math.min(e,6)/6*(b2-t2),Q=q(s.x),E=1/Q;$('f1').dataset.p=Q*E;$('f1').setAttribute('aria-label',`電荷 ${Q.toFixed(2)}，電場 ${E.toFixed(2)}`);
 return `<path d="M${X(0)} ${b}L${R(80,0,1).map(x=>X(x)+' '+Y(q(x))).join('L')}z" fill="var(--qf)"/>`+P([[l,t-6],[l,b],[r,b]],'dim',1.2)+P([[l,t2-6],[l,b2],[r,b2]],'dim',1.2)+P(R(100,0,1).map(x=>[X(x),Y(q(x))]),'q')+P(R(200,0,.973).map(x=>[X(x),Z(1/q(x))]),'e')
 +P([[X(s.x),t],[X(s.x),b2]],'dim',1.2,'stroke-dasharray="2 4"')+`<circle cx="${X(s.x)}" cy="${Y(Q)}" r="5.5" fill="var(--q)"/><circle cx="${X(s.x)}" cy="${Z(E)}" r="5.5" fill="var(--e)"/>`
 +T(l-8,t+4,sub('|Q','n')+'|','end','q')+T(l-8,t2+4,'電場','end','e')+T(l,b2+20,'源極')+T(r,b2+20,'汲極','end')
 +T(l+12,b-14,`電荷 ${Q.toFixed(2)}`,'start','q')+T(l+12,t2+22,`電場 ${E.toFixed(2)}`,'start','e')+T(l+12,t2+46,`相乘 ${(Q*E).toFixed(2)}`)});knob('k1','x1','位置 $x/L$',0,.97,.01,.6,'',2,v=>{s.x=v;d()})}
// 夾止區：Vc(x)，L=1 µm，N_A=1e17，V_D(sat)=0.8 V
{const s={v:1.6},D=.8,vc=(x,l,v)=>x<=l?D*(1-q(x/l)):D+(v-D)*((x-l)/(1-l))**2,d=fig('f4',348,w=>{const l=66,r=w-16,X=x=>l+x*(r-l),b=300,t=24,Y=v=>b-v/2.5*(b-t),Ls=1-dL(s.v-D,1e17),sat=s.v>=D,i=area(s.v,1,1.25)/area(9,1,1.25);
 // 夾止前用同一條連續方程式求電位
 const f=sat?x=>vc(x,Ls,s.v):x=>D*(1-Math.sqrt(1-i*x));$('f4').dataset.dl=1-Ls;$('f4').setAttribute('aria-label',`夾止區寬 ${((1-Ls)*1000).toFixed(0)} 奈米`);
 return (sat&&Ls<.999?`<rect x="${X(Ls)}" y="${t}" width="${X(1)-X(Ls)}" height="${b-t}" fill="var(--e)" opacity=".13"/>`:'')+P([[l,t-6],[l,b],[r,b]],'dim',1.2)+P([[l,Y(D)],[r,Y(D)]],'dim',1.2,'stroke-dasharray="4 4"')
 +P(R(200,0,1).map(x=>[X(x),Y(vc(x,1,D))]),'dim',1.4)+P(R(400,0,sat?Ls:1).map(x=>[X(x),Y(f(x))]),'q',3)+(sat?P(R(60,Ls,1).map(x=>[X(x),Y(f(x))]),'e',3):'')
 +T(l-8,t+4,sub('V','c'),'end')+T(l-8,Y(D)+5,sub('V','D(sat)'),'end')+T(l,b+22,'源極')+T(r,b+22,'汲極','end')
 +(sat&&s.v>D+.12?T(X(Ls)-10,(Y(D)+Y(s.v))/2+4,`${sub('ΔV','D')} = ${(s.v-D).toFixed(2)} V`,'end','e')+T(X(Ls)-10,t+12,`夾止區 ${((1-Ls)*1000).toFixed(0)} nm`,'end','e'):'')
 +T(X(.03),Y(D)-10,sat?`通道壓降 ${D.toFixed(2)} V，不再變`:`通道壓降 ${s.v.toFixed(2)} V`,'start','q')});knob('k4','v4','$V_D$',.1,2.4,.01,1.6,'V',2,v=>{s.v=v;d()})}
// 增益：靜態圖就夠，所以不做互動
fig('f5',340,w=>{const l=58,r=w-20,b=290,t=20,X=L=>l+Math.log10(L/.08)/Math.log10(3/.08)*(r-l),Y=g=>b-Math.log10(g/3)/Math.log10(500/3)*(b-t);$('f5').setAttribute('aria-label','本質增益隨通道長度下降，1 微米約 107，0.1 微米約 7');$('f5').dataset.g=gain(1)+','+gain(.1);
 return [10,100].map(g=>P([[l,Y(g)],[r,Y(g)]],'line',1)+T(l-8,Y(g)+5,g,'end')).join('')+[.1,.3,1,3].map(L=>T(X(L),b+22,L,L===3?'end':'middle')).join('')+P([[l,t],[l,b],[r,b]],'dim',1.2)+P(R(80,Math.log10(.08),Math.log10(3)).map(e=>[X(10**e),Y(Math.max(3,gain(10**e)))]),'ink',3)
 +[[1,'end',-12,-8],[.1,'start',14,8]].map(([L,a,dx,dy])=>`<circle cx="${X(L)}" cy="${Y(gain(L))}" r="6" fill="var(--e)"/>`+T(X(L)+dx,Y(gain(L))+dy,'約 '+gain(L).toFixed(0),a,'e')).join('')+T(l+10,t+6,sub('g','m')+sub('r','o'))+T(r,b+44,'通道長度 L（µm）','end')})();

// 練習
const Q=[
['說明通道產生夾止區的原因、夾止區的特徵，以及它對汲極電流的影響。','$V_D$ 沿通道的電位分布 $V_c(x)$ 抵銷閘極的作用（通道去偏壓效應），汲極端最嚴重。$V_D=V_{D(sat)}$ 時 $Q_n(L)=0$；$V_D$ 再增加 $\\Delta V_D$，夾止點由 $L$ 左移到 $L\'$，兩者之間就是夾止區。它是空乏區、高電場，承接 $\\Delta V_D$，把抵達的電子掃到汲極。長通道 $\\Delta L\\ll L$，通道壓降 $V_{D(sat)}$ 與電阻 $R_C$ 都不變，所以 $I_D$ 飽和，與 $V_D$ 無關。',['原因：去偏壓效應使汲極端 $Q_n(L)=0$，$V_D>V_{D(sat)}$ 後夾止點左移（3 分）','特徵：空乏區、高電場、承接 $\\Delta V_D$（3 分）','影響：$V_{D(sat)}$ 和 $R_C$ 固定，所以 $I_D$ 飽和（3 分）','有寫出長通道 $\\Delta L\\ll L$ 這個條件（1 分）']],
['$V_G=3$ V、$V_{th}=1$ V、$m=1.25$、$k_n=1000\\ \\mu\\mathrm{A/V^2}$，長通道。求 $V_{D(sat)}$，以及 $V_D=1$ V 和 $V_D=3$ V 時的 $I_D$。','三角形的高是 $3-1=2$ V，底是 $V_{D(sat)}=2/1.25=1.6$ V。$V_D=1$ V 還沒切到底：$I_D=1000\\,(2\\times1-\\tfrac{1.25}{2}\\times1^2)=1375\\ \\mu$A。$V_D=3$ V 已超過 1.6 V，面積用完了：$I_D=1000\\times\\tfrac{2^2}{2\\times1.25}=1600\\ \\mu$A。',['先算 $V_{D(sat)}=1.6$ V，再判斷各在哪一區（4 分）','$V_D=1$ V：1375 µA（3 分）','$V_D=3$ V：1600 µA。若代 3 V 進三極管式會得到 375 µA，那是錯的（3 分）']],
['同學寫：「夾止之後汲極端沒有電荷，電阻變成無限大，所以電流降為零。」指出錯在哪一步。','前半句在長通道近似下可以接受，錯在從「電荷少」跳到「電流小」。穩態電流處處相等，電荷少的地方由更大的電場補償。$Q_n(L)=0$ 對應的是 $dI_D/dV_D=0$，也就是電流不再<b>增加</b>。而且夾止區很短、電場很強，會把電子掃過去，並不會擋住它們。',['指出混淆了增加量（$g_d$）和總量（$I_D$）（5 分）','用電流連續說明電場會補償（3 分）','說出夾止區的高電場會把電子掃到汲極（2 分）']],
['兩顆長通道元件只差在基體摻雜，B 的 $N_A$ 比 A 高。在相同的 $V_G-V_{th}$ 下，兩條 $I_D$–$V_D$ 曲線哪裡相同、哪裡不同？不要代公式，用三角形說明。','$N_A$ 高，$C_s$ 就大，$m=1+C_s/C_{ox}$ 也大。三角形的高相同，但 B 的斜邊比較陡、底比較短。所以：$V_D$ 很小時兩條曲線的起始斜率相同（高度相同，假設移動率也相同）；B 較早飽和；B 的飽和電流較低，兩者的比是 $m_A/m_B$。',['$N_A\\uparrow\\Rightarrow C_s\\uparrow\\Rightarrow m\\uparrow$（3 分）','起始斜率相同，因為三角形的高相同（3 分）','B 的底較短，所以較早飽和、飽和電流較低（4 分）']]
];
const store={get:()=>{try{return JSON.parse(localStorage.getItem('sf:pinch-page')||'{}')}catch(e){return{}}},set:v=>{try{localStorage.setItem('sf:pinch-page',JSON.stringify(v))}catch(e){}}},S=store.get();
$('q').innerHTML=Q.map(([t,a,p],i)=>`<div class="t"><p>${t}</p><textarea id="w${i}" aria-label="第 ${i+1} 題作答"></textarea><div class="pre"><button id="b${i}" aria-expanded="false">對答案</button></div><div class="ans" id="a${i}" hidden><p>${a}</p>${p.map((x,k)=>`<label><input type="checkbox" id="c${i}-${k}"><span>${x}</span></label>`).join('')}</div></div>`).join('');math($('q'));
Q.forEach(([,,p],i)=>{const w=$('w'+i),a=$('a'+i),b=$('b'+i);w.value=S['w'+i]||'';w.oninput=()=>{S['w'+i]=w.value;store.set(S)};b.onclick=()=>{a.hidden=!a.hidden;b.textContent=a.hidden?'對答案':'收起答案';b.setAttribute('aria-expanded',!a.hidden)};p.forEach((_,k)=>{const c=$(`c${i}-${k}`);c.checked=!!S[c.id];c.onchange=()=>{S[c.id]=c.checked;store.set(S)}})});
window.PHYS={area,q,dL,gain};
}
