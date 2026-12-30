// 手繪動畫引擎，預設無聲。腳本依序落筆，設定可提供旁白、來源與進度紀錄。
function film(P,script,config={}){const $=i=>document.getElementById(i),EL=[],CAP=[],ASK=[],AHA=[];let T=0,meta=null;
const voice=config.voice, captionAt=(s,extra={})=>CAP.push({a:T,s,meta,...extra});
const val=(k,t)=>{let v=P[k].v0||0;for(const s of P[k]){if(t<s.a)break;const p=Math.min(1,(t-s.a)/(s.b-s.a)),e=p*p*(3-2*p);v=s.from+(s.to-s.from)*e}return v};
const wob=(x,s)=>1.3*Math.sin(x*.031+s*2.1)+.8*Math.sin(x*.083+s*5);
const line=(x0,y0,x1,y1,s=1)=>Array.from({length:25},(_,i)=>{const p=i/24,w=wob((x1-x0+y1-y0)*p+x0,s),h=Math.abs(y1-y0)>Math.abs(x1-x0);return[x0+(x1-x0)*p+(h?w:0),y0+(y1-y0)*p+(h?0:w)]});
const box=(x,y,w,h,s)=>[...line(x,y,x+w,y,s),...line(x+w,y,x+w,y+h,s+1),...line(x+w,y+h,x,y+h,s+2),...line(x,y+h,x,y,s+3)];
// ── 腳本工具
const add=(o,d)=>{EL.push({a:T,b:T+d,out:1e9,c:'ink',w:4,...o});return EL.at(-1)};
const draw=(pts,c='ink',d=.8,o={})=>{const e=add({pts:typeof pts==='function'?pts:()=>pts,c,...o},d);T+=d;return e};
const write=(x,y,s,c='ink',o={})=>{const n=s.replace(/[_{}]/g,'').length,d=.12+n*.07,e=add({x,y,s,c,size:32,...o},d);T+=d;return e};
const say=(s,hold=0)=>{captionAt(s);const n=s.replace(/[_{}^]/g,'').length;T+=1+n*.2+hold};
const aha=(s,hold=0)=>{T+=.3;AHA.push(T);captionAt(s,{aha:1});T+=5+hold};
const move=(k,to,d)=>{const from=val(k,1e9);P[k].push({a:T,b:T+d,from,to});T+=d};
const during=(f,g)=>{const t=T;f();const e=T;T=t;g();T=Math.max(T,e)};
const erase=(...e)=>e.forEach(x=>x.out=T);
const ask=(s,o)=>{captionAt(s);T+=s.length/17+.4;ASK.push({t:T-.1,o})};

// 一段結束：休息，可以重看這一段
const rest=(s,back)=>ask(s,[['跟得上，繼續',''],['這段再看一次',back]]);
// 停下來等學生先寫下一行：不限時、逐級提示，並記錄有沒有卡住
const yours=(name,prompt,hints,o={})=>{captionAt(prompt);T+=prompt.length/17+.4;ASK.push({t:T-.1,w:{name,hints,...o}})};
const show=(f,d=.8)=>{const e=add({f},d);T+=d;return e},gap=d=>{T+=d};
script({val,line,box,draw,write,say,aha,move,during,erase,ask,show,wait:gap,add,yours,rest,now:()=>T,
 clear(){for(const e of EL)if(e.out>T)e.out=T},
 cue(data){meta=data},
 completeBoard(){const q=ASK.at(-1);if(q)q.t=T-.1}
});const END=T;
for(let i=0;i<CAP.length;i++){
 const c=CAP[i],next=CAP[i+1]?.a??END;
 c.until=ASK.find(q=>q.t>=c.a && q.t<next)?.t??next;
}
// ── 畫出來
const C={ink:'#17181c',red:'#e5352b',blue:'#1f5fe0',green:'#078a55',dim:'#6b6f78',orange:'#d97700'};
// 上下標可以重複、巢狀，遇到括號結尾回到前一層。例如 e^{x_i} + y^{2}。
function toks(s){
 const out=[], chars=Array.from(s), modes=[];
 for(let i=0;i<chars.length;i++){
  const c=chars[i], mode=modes.join('');
  if((c==='_'||c==='^')&&i+1<chars.length){
   const next=chars[++i];
   if(next==='{')modes.push(c);
   else out.push([next,mode+c]);
  }else if(c==='}'&&modes.length)modes.pop();
  else out.push([c,mode]);
 }
 return out;
}
const escapeText=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
function svgT(s,n,size){
 let html='',level=0;
 for(const [c,mode] of toks(s).slice(0,n)){
  let y=0,em=size;
  for(const direction of mode){y+=em*(direction==='_'?.24:-.4);em*=.66}
  html+='<tspan dy="'+(y-level)+'" font-size="'+em+'">'+escapeText(c)+'</tspan>';
  level=y;
 }
 return html;
}
const htm=s=>toks(s).map(([ch,mode])=>{
 let c='<i>'+escapeText(ch)+'</i>';
 for(const direction of Array.from(mode).reverse()){
  const tag=direction==='^'?'sup':'sub';
  c='<'+tag+'>'+c+'</'+tag+'>';
 }
 return c;
}).join('');
let tip=null;
function render(t){let h='';tip=null;
 for(const e of EL){if(t<e.a||t>=e.out)continue;const p=Math.min(1,(t-e.a)/(e.b-e.a));
  if(e.f)h+=e.f(t,p);
  else if(e.pts){const q=e.pts(t),n=(q.length-1)*p,k=Math.floor(n),s=q.slice(0,k+1);if(k<q.length-1){const f=n-k;s.push([q[k][0]+(q[k+1][0]-q[k][0])*f,q[k][1]+(q[k+1][1]-q[k][1])*f])}h+=`<path d="M${s.map(a=>a[0].toFixed(1)+' '+a[1].toFixed(1)).join('L')}" fill="none" stroke="${C[e.c]}" stroke-width="${e.w}" stroke-linecap="round" stroke-linejoin="round" ${e.dash?'stroke-dasharray="16 11"':''}/>`;if(p<1)tip=s.at(-1)}
  else if(e.s){const n=toks(e.s).length,k=Math.ceil(n*p);let i=0;h+=`<text x="${e.x}" y="${e.y}" text-anchor="${e.an||'start'}" fill="${C[e.c]}" ${e.ol&&p===1?`data-ol="${e.size}" data-ot="${e.ol}"`:''}>${svgT(e.s,n,e.size).replace(/<tspan /g,m=>i++<k?m:'<tspan opacity="0" ')}</text>`}}
 if(tip)h+=`<g transform="translate(${tip[0]},${tip[1]}) rotate(28)"><path d="M0 0L-7 -16H7Z" fill="${C.ink}"/><rect x="-9" y="-92" width="18" height="77" rx="5" fill="${C.ink}"/><rect x="-9" y="-40" width="18" height="10" fill="#ffcf33"/></g>`;
 $('b').innerHTML=h;
 for(const x of $('b').querySelectorAll('[data-ol]')){const sz=+x.dataset.ol,tc=x.textContent,ol=x.dataset.ot,a=tc.indexOf(ol),b=a+ol.length-1,A=x.getExtentOfChar(a),B=x.getExtentOfChar(b),y=+x.getAttribute('y')-sz*.86;x.insertAdjacentHTML('afterend',`<path d="M${A.x-1} ${y}H${B.x+B.width+2}" stroke="${x.getAttribute('fill')}" stroke-width="2.6" stroke-linecap="round"/>`)}
 caption(t)}
let shown=null,over=null;
function caption(t){const c=over||CAP.findLast(c=>c.a<=t),el=$('c');if(!c){el.textContent='';shown=null;return}if(shown!==c){shown=c;config.onCaption?.(c);el.className=c.aha?'a':'';el.innerHTML=`<span>${htm(c.s)}</span>`}
 const dt=over?(performance.now()-over.now)/1000:t-c.a,I=el.querySelectorAll('i'),k=c.aha?1e9:dt*17+1;I.forEach((x,i)=>x.style.opacity=i<k?1:0);if(c.aha)el.firstChild.style.setProperty('--w',Math.min(100,Math.max(0,dt-.25)*160)+'%')}
// ── 播放
const inp=document.querySelector('#s input'),tm=document.querySelector('time');inp.max=END;let t=0,on=false,rate=1,last=0,wait=null;
const mmss=s=>`${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,'0')}`;$('d').textContent=`準備紙筆。動畫約 ${Math.round(END/60)} 分鐘，中途會停下來等你先寫，想多久都可以。`;
AHA.forEach(a=>{const u=document.createElement('u');u.dataset.t=a;u.style.left=`calc(9px + (100% - 18px)*${a/END})`;$('s').append(u)});
const icon=()=>$('p').innerHTML=on?'<svg viewBox="0 0 20 20"><path d="M4 3h4v14H4zM12 3h4v14h-4z" fill="currentColor"/></svg>':'<svg viewBox="0 0 20 20"><path d="M5 2l12 8-12 8z" fill="currentColor"/></svg>';
const ui=()=>{inp.value=t;inp.style.setProperty('--p',t/END*100+'%');tm.textContent=mmss(END-t);document.querySelectorAll('#s u').forEach(u=>u.classList.toggle('on',t>=+u.dataset.t))};
const paint=()=>{render(t);ui()};
function loop(n){const d=Math.min(.1,(n-last)/1000);last=n;if(over){caption(t);if(n-over.now>over.ms){over=null;play()}}
 else if(on){const o=t;const current=CAP.findLast(c=>c.a<=t);
 const next=Math.min(END,t+d*rate);
 t=voice?voice.advance(current,t,next,rate):next;
 const q=ASK.find(q=>!q.done&&o<q.t&&t>=q.t);if(q){t=q.t;q.done=1;stop();wait=q;options(q)}paint();if(t>=END){stop();report();config.onFinish?.(Object.values(LOG).filter(x=>x.test));$('e').hidden=false;$('e').querySelector('button').focus()}}requestAnimationFrame(loop)}
const LOG=Object.create(null);
function yourTurn(q){const o=$('o'),w=q.w;let k=0;const go=r=>{LOG[w.name+(w.test?'':'｜途中')]={r,back:w.back,test:w.test};o.hidden=true;wait=over=null;play()},btn=(s,f,c)=>{const b=document.createElement('button');b.textContent=s;b.className=c||'';b.onclick=f;o.append(b);return b};o.innerHTML='';o.hidden=false;btn('寫好了，對答案',()=>go(k?'用了提示':'自行作答'));const h=btn(`提示（${w.hints.length}）`,()=>{if(k<w.hints.length){over={s:w.hints[k++],now:performance.now(),ms:1/0};h.textContent=k<w.hints.length?`再一個提示（${w.hints.length-k}）`:'寫不出來，看答案'}else go('卡住')},'g')}
function options(q){if(q.w)return yourTurn(q);const o=$('o');o.innerHTML='';o.hidden=false;q.o.forEach(([s,re])=>{const b=document.createElement('button');b.innerHTML=htm(s).replace(/<\/?i>/g,'');b.onclick=()=>{b.blur();if(typeof re==='number'){seek(re);play();return}o.hidden=true;wait=null;if(!re){play();return}over={s:re,now:performance.now(),ms:(1800+re.length*210)/rate};b.blur()};o.append(b)})}
function report(){const r=$('rep');if(!r)return;const L=Object.entries(LOG).filter(([,v])=>v.test);r.innerHTML='';L.forEach(([n,v])=>{const d=document.createElement('li');d.innerHTML=`<span>${htm(n).replace(/<\/?i>/g,'')}</span><b class="${v.r==='自行作答'?'ok':''}">${v.r}</b>`;if(v.r!=='自行作答'&&v.back!==undefined){const b=document.createElement('button');b.textContent='回去看這步';b.onclick=()=>{$('e').hidden=true;seek(v.back);play()};d.append(b)}r.append(d)});r.previousElementSibling.textContent=!L.length?'這次沒有默寫。':L.every(([,v])=>v.r==='自行作答')?'你沒有用提示，請再核對推理。':'沒寫出來的那幾行，就是要再想的地方。'}
const play=()=>{if(wait||over)return;if(t>=END){seek(0)}on=true;voice?.resume();icon()},stop=()=>{on=false;voice?.pause();icon()};
const seek=x=>{voice?.reset();config.onSeek?.(t,x);t=Math.max(0,Math.min(END,x));wait=over=null;$('o').hidden=true;ASK.forEach(q=>q.done=q.t<=t);paint()};
const toggle=()=>{if(!wait&&!over)on?stop():play()};
$('p').onclick=toggle;$('b').onclick=toggle;inp.oninput=()=>seek(+inp.value);$('r').onclick=()=>{rate={1:1.5,1.5:.75,.75:1}[rate];$('r').textContent=rate+'×'};
addEventListener('keydown',e=>{if(!$('i').hidden||!$('e').hidden||document.querySelector('dialog[open]')||/BUTTON|TEXTAREA/.test(e.target.tagName))return;if(e.code==='Space'){e.preventDefault();toggle()}else if(e.target!==inp&&/Arrow(Left|Right)/.test(e.code))seek(t+(e.code==='ArrowLeft'?-5:5))});
const[ia,ib]=$('i').querySelectorAll('button');ia.onclick=()=>{$('i').hidden=true;config.onStart?.();play()};if(ib)ib.onclick=()=>{$('i').hidden=true;seek(P.jump);play()};$('i').querySelectorAll('[data-at]').forEach(b=>b.onclick=()=>{$('i').hidden=true;seek(P[b.dataset.at]);play()});const[eb,ec]=$('e').querySelectorAll('button');eb.onclick=()=>{$('e').hidden=true;for(const key in LOG)delete LOG[key];seek(0);config.onStart?.();play()};ec.onclick=()=>{$('e').hidden=true};
icon();paint();requestAnimationFrame(loop);window.FILM={END,CAP,ASK,AHA,seek,val,EL,play,stop,get time(){return t},get waiting(){return !!wait},get playing(){return on}};
}
