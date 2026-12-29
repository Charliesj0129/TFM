{
const $=i=>document.getElementById(i),V=[],EL=[],CAP=[],ASK=[],AHA=[],P={vs:[],e:[],g:[]};let T=0;
// ── 物理與座標：高度是電子能量，214 px = 1 eV；V_p = 0.42 V → 90 px
const VP=90,X0=232,X1=728,Y={c:130,i:250,f:340,v:370},EV=214,VT=.0259;
const val=(k,t)=>{let v=P[k].v0||0;for(const s of P[k]){if(t<s.a)break;const p=Math.min(1,(t-s.a)/(s.b-s.a)),e=p*p*(3-2*p);v=s.from+(s.to-s.from)*e}return v};
const bend=(x,vs)=>{const W=vs<0?70:300*Math.sqrt(vs/(2*VP)),u=1-(x-X0)/Math.max(W,1);return u>0?vs*u*u:0};
const wob=(x,s)=>1.3*Math.sin(x*.031+s*2.1)+.8*Math.sin(x*.083+s*5);
const line=(x0,y0,x1,y1,s=1)=>Array.from({length:25},(_,i)=>{const p=i/24,w=wob((x1-x0+y1-y0)*p+x0,s),h=Math.abs(y1-y0)>Math.abs(x1-x0);return[x0+(x1-x0)*p+(h?w:0),y0+(y1-y0)*p+(h?0:w)]});
const box=(x,y,w,h,s)=>[...line(x,y,x+w,y,s),...line(x+w,y,x+w,y+h,s+1),...line(x+w,y+h,x,y+h,s+2),...line(x,y+h,x,y,s+3)];
const band=(k,s)=>t=>Array.from({length:91},(_,i)=>{const x=X0+(X1-X0)*i/90;return[x,Y[k]+bend(x,val('vs',t))+wob(x,s)]});
// ── 腳本工具
const add=(o,d)=>{EL.push({a:T,b:T+d,out:1e9,c:'ink',w:4,...o});return EL.at(-1)};
const draw=(pts,c='ink',d=.8,o={})=>{const e=add({pts:typeof pts==='function'?pts:()=>pts,c,...o},d);T+=d;return e};
const write=(x,y,s,c='ink',o={})=>{const n=s.replace(/[_{}]/g,'').length,d=.12+n*.07,e=add({x,y,s,c,size:32,...o},d);T+=d;return e};
const say=(s,hold=0)=>{CAP.push({a:T,s});const n=s.replace(/[_{}^]/g,'').length;T+=.75+n*.155+hold};
const aha=s=>{T+=.3;AHA.push(T);CAP.push({a:T,s,aha:1});T+=3.6};
const move=(k,to,d)=>{const from=val(k,1e9);P[k].push({a:T,b:T+d,from,to});T+=d};
const during=(f,g)=>{const t=T;f();const e=T;T=t;g();T=Math.max(T,e)};
const erase=(...e)=>e.forEach(x=>x.out=T);
const ask=(s,o)=>{CAP.push({a:T,s});ASK.push({t:T+.9,o});T+=1};

// ── 第一脈：能帶圖在畫什麼
say('先畫一塊 p 型矽。別管公式，看線就好。');
draw(box(70,96,80,510,1),'ink',.9);write(108,80,'閘極','ink',{an:'middle',size:28});draw(box(150,96,X0-150,510,4),'ink',.8);write(194,80,'氧化層','ink',{an:'middle',size:28});
draw(band('c',1),'ink',.7);write(738,140,'E_c','ink');draw(band('v',2),'ink',.7);write(738,390,'E_v','ink');
const ax=draw(line(400,300,400,180,3),'dim',.5),ah=draw([[388,198],[400,178],[412,198]],'dim',.25),at_=write(416,240,'電子的能量','dim');
say('這張圖的高度，是電子的能量。',.3);
EL.push({a:T,b:T+.8,out:1e9,holes:1});
say('電子像水珠，往低處流。電洞像氣泡，往高處浮。',.4);
erase(ax,ah,at_);
during(()=>say('現在，閘極加正電壓。'),()=>move('g',1,1));
ask('表面的能帶，會往哪邊彎？',[['往上彎','很自然的直覺：正的，比較高嘛。可是這張圖的高度，是電子的能量。'],['往下彎','對。不過先別急，說得出為什麼嗎？']]);
say('電子帶負電。正電壓的旁邊，是它待起來最舒服的低處。');
during(()=>say('所以，往下彎。'),()=>move('vs',50,2));
aha('能帶圖，是倒過來的電位圖');

// ── 第二脈：距離就是人數
say('接下來，畫全章最重要的一條線。');
draw(t=>line(X0,Y.f,X1,Y.f,5),'green',1.1,{dash:1});write(738,346,'E_{Fp}','green');
say('氧化層擋著，矽裡面沒有電流，所以 E_F 是平的。',.3);
say('能帶會彎，它不彎。');
draw(band('i',3),'blue',1);write(738,258,'E_i','blue');
say('再補上 E_i。你可能把這四條線，分開背了很久。',.3);
say('其實只要看兩條：E_i 和 E_F，差多少。',.2);
EL.push({a:T,b:T+1.2,out:1e9,gap:1});
say('E_i 在上面越高，電洞就越多。');
const eq1=write(500,520,'p = n_i e^{(E_i−E_F)/kT}','red',{size:36,an:'middle'});T+=.8;
aha('兩條線的距離，就是人數');

// ── 第三脈：沒換材料
say('好，把能帶再往下拉。盯著最左邊，表面。');
during(()=>{say('距離變短，電洞就變少。這叫空乏。')},()=>move('vs',78,2.4));
during(()=>say('碰到了。電子和電洞一樣少，跟純矽一樣。',.4),()=>move('vs',VP,1.4));
ask('再往下拉一點，表面會怎樣？',[['什麼載子都沒了','很多人都這樣想。電洞沒了，不就空了嗎？可是，看公式。'],['電子開始變多','對。而且用的是同一個公式。']]);
say('E_i 跑到 E_F 下面，差值變號。電洞的式子，換成電子的。',.3);
erase(eq1);const eq2=write(500,520,'n = n_i e^{(E_F−E_i)/kT}','blue',{size:36,an:'middle'});
during(()=>say('看，表面有電子了。',.4),()=>move('vs',132,2.2));
say('等等，我們有加任何 n 型雜質嗎？沒有。',.4);
aha('沒換材料，只是線移過去了');

// ── 第四脈：鏡子
let m1,m2,m3,m4;
erase(eq2);
say('那要拉到多低，才算「真的」反轉？',.3);
say('公平一點：電子要跟原來的電洞一樣多。',.3);
draw(line(640,Y.i+5,640,Y.f-5,2),'red',.5,{w:6});write(630,306,'qV_p','red',{an:'end',size:34});
say('原來的電洞，是用這麼長的距離換來的。',.2);
say('所以電子也要這麼長。只是，在線的下面。',.2);
during(()=>say('先降一個 V_p，碰到線……',.2),()=>{m1=draw(line(214,Y.i+5,214,Y.f-5,2),'red',.6,{w:6});m2=write(205,306,'qV_p','red',{an:'end',size:30})});
during(()=>say('再降一個 V_p，穿過去。',.3),()=>{during(()=>move('vs',2*VP,1.6),()=>{T+=.4;m3=draw(line(214,Y.f+5,214,Y.f+VP-5,4),'blue',1,{w:6})});m4=write(205,396,'qV_p','blue',{an:'end',size:30})});
const eq3=write(520,540,'V_s = V_p + V_p = 2V_p','ink',{size:42,an:'middle'});T+=.6;
aha('2 不是規定，是鏡子');

// ── 第五脈：屏蔽
say('那電壓再加，能帶會繼續掉嗎？',.3);
say('能帶每多降 60 mV，表面電子就變成 10 倍。',.3);
during(()=>say('你加的正電荷，電子一下就接住了。',.3),()=>{move('e',1,2.2)});
say('既然接得住，能帶就幾乎不用再動。這就是屏蔽。',.4);
aha('接得住，所以不動了');
say('V_{th} 以後加的電壓，全拿去放電子。電流，從這裡開始。',.4);

// ── 全部接起來
erase(eq3,m1,m2,m3,m4);const BACK=T;
during(()=>say('回頭看。從頭到尾，只有一件事在變。'),()=>{move('e',0,.6);move('vs',-26,1.6)});
const st=(s,n,c,to,d)=>{const e=write(500,520,s,c,{size:44,an:'middle'}),f=write(500,572,n,'dim',{size:32,an:'middle'});T+=.9;if(to!==undefined){erase(e,f);move('vs',to,d)}return[e,f]};
CAP.push({a:T,s:'E_i，走到哪裡了？'});
st('堆積','V_s < 0','red',0,.9);st('平帶','V_s = 0','ink',55,1);st('空乏','0 < V_s < V_p','ink',VP,.9);st('本質','V_s = V_p','ink',135,1);st('弱反轉','V_p < V_s < 2V_p','blue',2*VP,1);
st('強反轉','V_s ≥ 2V_p','blue');
say('你背了六個名字。它們是同一條線，走到六個地方。',1.6);
const END=T;AHA.push(END);

// ── 畫出來
const C={ink:'#17181c',red:'#e5352b',blue:'#1f5fe0',green:'#078a55',dim:'#6b6f78'};
const toks=s=>{const o=[];let m='';if(/\^\{/.test(s)){const[a,b]=s.split('^{');return[...toks(a),...toks(b.slice(0,-1)).map(([c,k])=>[c,'^'+k])]}for(let i=0;i<s.length;i++){const ch=s[i];if((ch==='_'||ch==='^')){m=ch;if(s[i+1]==='{')i++;else{o.push([s[++i],m]);m=''}}else if(ch==='}')m='';else o.push([ch,m])}return o};
const svgT=(s,n,size)=>{let h='',lv=0;toks(s).slice(0,n).forEach(([c,m])=>{const y=m==='_'?size*.24:m==='^'?-size*.4:m==='^_'?-size*.26:0;h+=`<tspan dy="${y-lv}" font-size="${m==='^_'?size*.46:m?size*.66:size}">${c==='<'?'&lt;':c}</tspan>`;lv=y});return h};
const htm=s=>{let h='',in_='';toks(s).forEach(([c,m])=>{h+=m?`<sub><i>${c}</i></sub>`:`<i>${c}</i>`});return h};
const HX=Array.from({length:21},(_,i)=>[246+i*23.4,14+((i*7)%5)*4]),EX=Array.from({length:22},(_,i)=>[242+(i%8)*13.5+(i>7?6:0),12+Math.floor(i/8)*15]);
let tip=null;
function render(t){const vs=val('vs',t),back=t>=BACK,g=back?Math.max(0,Math.min(1,vs/60)):val('g',t),ex=val('e',t);let h='';tip=null;
 for(const e of EL){if(t<e.a||t>=e.out)continue;const p=Math.min(1,(t-e.a)/(e.b-e.a));
  if(e.gap){let up='',dn='';for(let i=0;i<99;i++){const x=X0+5*i;if(i/99>p)break;const y=Y.i+bend(x,vs);if(y<Y.f)up+=`M${x+2.5} ${y}V${Y.f}`;else dn+=`M${x+2.5} ${Y.f}V${y}`}h=`<path d="${up||'M0 0'}" stroke="${C.red}" stroke-width="5.4" opacity=".2"/><path d="${dn||'M0 0'}" stroke="${C.blue}" stroke-width="5.4" opacity=".26"/>`+h}
  else if(e.holes)HX.forEach(([x,d],i)=>{const o=Math.min(1,Math.exp(-bend(x,vs)/EV/VT/1.6))*Math.min(1,Math.max(0,p*21-i));if(o>.03)h+=`<circle cx="${x}" cy="${Y.v+bend(x,vs)+d+4+2*Math.sin(t*1.7+i)}" r="8" fill="#fff" stroke="${C.red}" stroke-width="3.4" opacity="${o.toFixed(2)}"/>`});
  else if(e.pts){const q=e.pts(t),n=(q.length-1)*p,k=Math.floor(n),s=q.slice(0,k+1);if(k<q.length-1){const f=n-k;s.push([q[k][0]+(q[k+1][0]-q[k][0])*f,q[k][1]+(q[k+1][1]-q[k][1])*f])}h+=`<path d="M${s.map(a=>a[0].toFixed(1)+' '+a[1].toFixed(1)).join('L')}" fill="none" stroke="${C[e.c]}" stroke-width="${e.w}" stroke-linecap="round" stroke-linejoin="round" ${e.dash?'stroke-dasharray="16 11"':''}/>`;if(p<1)tip=s.at(-1)}
  else if(e.s){const n=toks(e.s).length,k=Math.ceil(n*p),wide=p<1?`<text x="${e.x}" y="${e.y}" text-anchor="${e.an||'start'}" visibility="hidden">${svgT(e.s,n,e.size)}</text>`:'';h+=`<text ${p<1?'data-w':''} x="${e.x}" y="${e.y}" text-anchor="${e.an||'start'}" fill="${C[e.c]}">${svgT(e.s,n,e.size).replace(/<tspan /g,(m,i)=>m)}</text>`;if(p<1)h=h.replace(/(<text data-w[^>]*>)(.*?)(<\/text>)$/,(_,a,b,c)=>{let i=0;return a+b.replace(/<tspan /g,m=>i++<k?m:'<tspan opacity="0" ')+c})}}
 for(let i=0;i<5;i++)if(g>i/5){h+=`<text x="122" y="${170+i*92}" text-anchor="middle" font-size="44" fill="${C.red}" opacity="${Math.min(1,g*5-i)}">+</text>`;if(ex>i/5)h+=`<text x="92" y="${206+i*82}" text-anchor="middle" font-size="44" fill="${C.red}" opacity="${Math.min(1,ex*5-i)}">+</text>`}
 if(vs<-3)for(let i=0;i<5;i++)h+=`<text x="122" y="${170+i*92}" text-anchor="middle" font-size="44" fill="${C.blue}" opacity="${Math.min(1,-vs/20)}">−</text>`;
 EX.forEach(([x,d],i)=>{const l=bend(x,vs),q=Math.max(0,(l-VP)/VP),o=i<8?Math.min(1,q*1.5-i*.05):Math.min(1,Math.max(0,ex*15-(i-8)));if(o>.02)h+=`<circle cx="${x}" cy="${Y.c+bend(x,vs)-d+2*Math.sin(t*2+i*2)}" r="7.5" fill="${C.blue}" opacity="${o.toFixed(2)}"/>`});
 if(AHA[0]&&t>30&&EL.some(e=>e.gap&&t>e.a))h+=`<circle cx="${X0}" cy="${Y.i+vs}" r="9" fill="${C.blue}" stroke="#fff" stroke-width="3"/>`;
 if(tip)h+=`<g transform="translate(${tip[0]},${tip[1]}) rotate(28)"><path d="M0 0L-7 -16H7Z" fill="${C.ink}"/><rect x="-9" y="-92" width="18" height="77" rx="5" fill="${C.ink}"/><rect x="-9" y="-40" width="18" height="10" fill="#ffcf33"/></g>`;
 $('b').innerHTML=h;caption(t)}
let shown=null,over=null;
function caption(t){const c=over||CAP.findLast(c=>c.a<=t),el=$('c');if(!c)return;if(shown!==c){shown=c;el.className=c.aha?'a':'';el.innerHTML=`<span>${htm(c.s)}</span>`}
 const dt=over?(performance.now()-over.now)/1000:t-c.a,I=el.querySelectorAll('i'),k=c.aha?1e9:dt*17+1;I.forEach((x,i)=>x.style.opacity=i<k?1:0);if(c.aha)el.firstChild.style.setProperty('--w',Math.min(100,Math.max(0,dt-.25)*160)+'%')}
// ── 播放
const inp=document.querySelector('#s input'),tm=document.querySelector('time');inp.max=END;let t=0,on=false,rate=1,last=0,wait=null;
const mmss=s=>`${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,'0')}`;$('d').textContent=`約 ${Math.round(END/60*2)/2} 分鐘的手繪動畫，沒有聲音。中途會停下來問你兩次。`;
AHA.slice(0,5).forEach(a=>{const u=document.createElement('u');u.dataset.t=a;u.style.left=`calc(9px + (100% - 18px)*${a/END})`;$('s').append(u)});
const icon=()=>$('p').innerHTML=on?'<svg viewBox="0 0 20 20"><path d="M4 3h4v14H4zM12 3h4v14h-4z" fill="currentColor"/></svg>':'<svg viewBox="0 0 20 20"><path d="M5 2l12 8-12 8z" fill="currentColor"/></svg>';
const ui=()=>{inp.value=t;inp.style.setProperty('--p',t/END*100+'%');tm.textContent=mmss(END-t);document.querySelectorAll('#s u').forEach(u=>u.classList.toggle('on',t>=+u.dataset.t))};
const paint=()=>{render(t);ui()};
function loop(n){const d=Math.min(.1,(n-last)/1000);last=n;if(over){caption(t);if(n-over.now>over.ms){over=null;play()}}
 else if(on){const o=t;t=Math.min(END,t+d*rate);const q=ASK.find(q=>!q.done&&o<q.t&&t>=q.t);if(q){t=q.t;q.done=1;stop();wait=q;options(q)}paint();if(t>=END){stop();$('e').hidden=false;$('e').querySelector('button').focus()}}requestAnimationFrame(loop)}
function options(q){const o=$('o');o.innerHTML='';o.hidden=false;q.o.forEach(([s,re])=>{const b=document.createElement('button');b.textContent=s;b.onclick=()=>{o.hidden=true;wait=null;over={s:re,now:performance.now(),ms:(1400+re.length*165)/rate};b.blur()};o.append(b)})}
const play=()=>{if(wait||over)return;if(t>=END){seek(0)}on=true;icon()},stop=()=>{on=false;icon()};
const seek=x=>{t=Math.max(0,Math.min(END,x));wait=over=null;$('o').hidden=true;ASK.forEach(q=>q.done=q.t<=t);paint()};
const toggle=()=>{if(!wait&&!over)on?stop():play()};
$('p').onclick=toggle;$('b').onclick=toggle;inp.oninput=()=>seek(+inp.value);$('r').onclick=()=>{rate={1:1.5,1.5:.75,.75:1}[rate];$('r').textContent=rate+'×'};
addEventListener('keydown',e=>{if(!$('i').hidden||!$('e').hidden||e.target.tagName==='BUTTON')return;if(e.code==='Space'){e.preventDefault();toggle()}else if(e.target!==inp&&/Arrow(Left|Right)/.test(e.code))seek(t+(e.code==='ArrowLeft'?-5:5))});
$('i').querySelector('button').onclick=()=>{$('i').hidden=true;play()};const[eb,ec]=$('e').querySelectorAll('button');eb.onclick=()=>{$('e').hidden=true;seek(0);play()};ec.onclick=()=>{$('e').hidden=true};
icon();paint();requestAnimationFrame(loop);window.FILM={END,CAP,ASK,AHA,seek,val,EL};
}
