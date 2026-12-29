{
const $=i=>document.getElementById(i),L=LESSON,B=L.beats,KEY='sf:'+L.id,stage=$('stage'),cap=$('cap'),act=$('act'),board=$('board');
let S={seat:7,beat:0,pred:{},miss:[],done:0};try{Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}};
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const tex=s=>esc(s).replace(/\$([^$]+)\$/g,(_,m)=>katex.renderToString(m.replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&amp;/g,'&'),{throwOnError:false}));
const sleep=t=>new Promise(r=>setTimeout(r,window.FAST?1:t));
const shuffle=a=>{a=[...a];for(let i=a.length;i>1;){const j=Math.random()*i--|0;[a[i],a[j]]=[a[j],a[i]]}return a};
let run=0,sig={},scene=null,sceneName='';
class Stop extends Error{}
const alive=r=>{if(r!==run)throw new Stop};
const btn=(t,c,f)=>{const b=document.createElement('button');b.innerHTML=tex(t);if(c)b.className=c;b.onclick=f;act.append(b);return b};
const click=(t,c='go')=>new Promise(r=>{const b=btn(t,c,()=>{b.remove();r()})});
function show(name,st){ // scene.js 註冊 SCENES[name]=(元素, 狀態, api)=>({set(狀態), sound?()→聲粒, stop?()})
 if(name&&name!==sceneName){scene?.stop?.();stage.replaceChildren();sceneName=name;scene=SCENES[name](stage,{...st},{snd:SND,pred:S.pred})}
 else if(st)scene?.set?.(st)}
async function say(o,r){alive(r);cap.innerHTML=(o.who?`<small>${esc(o.who)}</small>`:'')+tex(o.t);if(o.set||o.scene)show(o.scene,o.set);if(o.fx)SND.fx[o.fx]?.();await SND.speak(o,sig);alive(r)}
const re=async(t,o,r)=>say({t,a:o},r);
async function draw(who,n,r){ // 抽籤：學生事先不知道會抽到誰，每一題都得先想
 const d=$('draw');d.innerHTML=`<svg viewBox="0 0 400 620" role="img" aria-label="抽籤筒"><g class="shake">${[-62,-38,-12,16,42,66].map((x,i)=>`<rect x="${190+x}" y="${215-(i*37%50)}" width="17" height="250" rx="8" fill="${i%2?'#ffe9a8':'#ffd02e'}"/>`).join('')}<path d="M104 300h192l-16 270a20 20 0 0 1-20 18H140a20 20 0 0 1-20-18z" fill="#1c1326"/><path d="M104 300h192l-3 44H107z" fill="#3a2a4b"/></g></svg>`;d.hidden=false;SND.fx.shake();await sleep(950);alive(r);
 SND.fx.pick();SND.buzz([60,40,90]);d.innerHTML=`<svg viewBox="0 0 400 620" role="img" aria-label="抽到 ${n} 號"><g class="up"><rect x="130" y="30" width="140" height="420" rx="60" fill="#ffd02e"/><text x="200" y="185" text-anchor="middle" font-size="112">${n}</text><text x="200" y="245" text-anchor="middle" font-size="38">號</text><text x="200" y="300" text-anchor="middle" font-size="27">${esc(who)}</text></g><path d="M104 330h192l-16 240a20 20 0 0 1-20 18H140a20 20 0 0 1-20-18z" fill="#1c1326"/><path d="M104 330h192l-3 44H107z" fill="#3a2a4b"/></svg>`;
 await SND.speak({t:n+'號',a:L.seats?.[n]},sig);await sleep(350);alive(r);d.hidden=true}
async function ask(s,r,{grade=true,id}={}){ // 先問、等三秒、才給選項
 cap.innerHTML=tex(s.t);act.innerHTML='';await SND.speak(s,sig);alive(r);
 if(grade){act.innerHTML='<div class="think"><i></i></div><p class="note">先在心裡講出答案，選項等一下才出現。</p>';for(let i=0;i<3;i++){SND.fx.tick();await sleep(1000);alive(r)}}
 for(let first=true;;){act.innerHTML='';const os=shuffle(s.opts),o=await new Promise(f=>os.forEach((o,i)=>{btn(o.t,'o',e=>{const b=e.currentTarget;act.querySelectorAll('.o').forEach(x=>x.disabled=true);if(grade)b.classList.add(o.ok?'ok':'no');f(o)})}));alive(r);
  if(!grade)return o;
  if(first&&id){S.miss=S.miss.filter(x=>x!==id);if(!o.ok)S.miss.push(id);save()}first=false;
  o.ok?SND.fx.ok():SND.fx.no();SND.buzz(o.ok?40:[30,60,30]);await say({t:o.re,a:o.a},r);if(o.ok)return o;await click('我再想一次');alive(r);cap.innerHTML=tex(s.t)}}
const STEP={
 async say(s,r){await say(s,r)},
 async predict(s,r){const o=await ask(s,r,{grade:false});S.pred[s.key]=o.t;save();act.innerHTML='';if(s.after)await say(s.after,r)},
 async reveal(s,r){cap.innerHTML='';act.innerHTML=`<p class="note">上課前你猜的是</p><p class="re"><b>${tex(S.pred[s.key]||'（跳過了）')}</b></p>`;await say(s,r)},
 async do(s,r){show(s.scene,s.set);await say(s,r);act.innerHTML='<p class="note">直接拉上面的滑桿</p>';if(scene.sound)SND.sonify(scene.sound);
  await new Promise(f=>{let t0=0;const iv=setInterval(()=>{if(r!==run){clearInterval(iv);return f()}const v=scene.get(s.goal.key);if(v>=s.goal.min&&v<=s.goal.max){t0=t0||Date.now();if(Date.now()-t0>(window.FAST?0:900)){clearInterval(iv);f()}}else t0=0},80)});alive(r);
  SND.fx.land();SND.buzz(60);act.innerHTML='';if(s.keep)await sleep(900);SND.sonify(null);await say(s.done,r)},
 async mate(s,r){await draw(s.who,s.seat,r);await say(s,r)},
 async call(s,r){await draw('你',S.seat,r);await ask(s,r,{id:s.id})},
 async feel(s,r){show(s.scene,s.set);act.innerHTML='';for(const x of s.lines)await say(x,r);act.innerHTML='';await click(s.btn||'我做了');alive(r)},
 async listen(s,r){const d=document.createElement('div');d.className='dark';d.textContent='閉上眼睛，用聽的';stage.append(d);show(null,s.set);
  try{await SND.speak(s,sig);alive(r);SND.sonify(scene.sound);act.innerHTML='';if(SND.muted)act.innerHTML='<p class="note">聲音是關的。請先打開右上角的聲音，這一題要用耳朵。</p>';await sleep(3600);alive(r);await ask({...s,t:s.t},r,{id:s.id,grade:true})}finally{SND.sonify(null);d.remove()}},
 async eq(s,r){const d=document.createElement('div');d.innerHTML=`<div class="eq">${katex.renderToString('\\displaystyle '+s.eq,{throwOnError:false,displayMode:false})}</div><span>${tex(s.why)}</span>`;board.append(...[d]);$('desk').scrollTop=0;await say(s,r)},
 async open(s,r){await draw('你',S.seat,r);act.innerHTML='';await say(s,r);
  const T=document.createElement('textarea');T.id='say-it';T.placeholder='用自己的話，像在教同學';act.append(T);const R=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(R&&window.top===window){const b=btn('用說的','',()=>{const g=new R;g.lang='zh-TW';g.continuous=true;g.onresult=e=>{T.value=[...e.results].map(x=>x[0].transcript).join('')};g.onerror=()=>{b.textContent='麥克風無法使用，請用打字'};g.onend=()=>{b.textContent='用說的'};b.textContent='正在聽，說完按這裡';b.onclick=()=>{g.stop();b.remove()};g.start()})}
  const n=document.createElement('p');n.className='note';n.textContent='先大聲講一遍，再打幾個關鍵句。按「用說的」時，瀏覽器可能會把語音送到它的辨識服務。';if(!(R&&window.top===window))n.textContent='先大聲講一遍，再打幾個關鍵句。';act.append(n);
  await click('講完了');alive(r);const v=T.value,got=s.ideas.map(i=>i.any.some(k=>new RegExp(k,'i').test(v)));act.innerHTML=`<ul>${s.ideas.map((i,k)=>`<li class="${got[k]?'y':''}">${tex(i.t)}</li>`).join('')}</ul><p class="note">綠點是在你的文字裡找到的重點，只比對關鍵字。沒亮的，請自己確認剛才有沒有講到。</p>`;SND.fx.ok();await say(s.model,r);await click('對照完了');alive(r)},
 async again(s,r){ // 剛才答錯的，換個時間再點一次
  const m=[...S.miss].map(id=>ALL[id]).filter(Boolean);if(!m.length)return say(s.none,r);await say(s,r);for(const q of m){await draw('你',S.seat,r);await ask(q,r,{id:q.id})}}
};
const ALL={};B.forEach((b,i)=>b.steps.forEach((s,k)=>{if(s.kind==='call')ALL[s.id=b.id+'-'+k]=s;if(s.kind==='listen')s.id=b.id+'-'+k}));
function dots(i){$('dots').innerHTML='';B.forEach((b,k)=>{const x=document.createElement('button');x.className=k<i?'d':k===i?'n':'';x.innerHTML='<i></i>';x.setAttribute('aria-label',b.title);x.title=b.title;x.onclick=()=>play(k);$('dots').append(x)})}
function halt(){run++;sig.fin?.();SND.sonify(null);$('draw').hidden=true;stage.querySelector('.dark')?.remove()}
async function play(i){halt();const r=run,b=B[i];document.body.className='';document.querySelector('header').hidden=false;S.beat=i;save();dots(i);board.innerHTML=act.innerHTML=cap.innerHTML='';stage.style.setProperty('--st',b.color);stage.style.background=b.color;
 try{if(b.scene)show(b.scene,b.set||{});for(const s of b.steps){act.innerHTML='';await STEP[s.kind](s,r);alive(r)}
  act.innerHTML='';if(i<B.length-1){await click('下一段：'+B[i+1].title);alive(r);play(i+1)}else{S.done=Date.now();S.beat=0;save();await click('下課');alive(r);home()}}catch(e){if(!(e instanceof Stop))throw e}}
async function quiz(){halt();const r=run;document.body.className='';document.querySelector('header').hidden=false;$('dots').innerHTML='';board.innerHTML='';scene?.stop?.();scene=null;sceneName='';stage.replaceChildren();stage.style.background='#8fd0ff';
 const d=document.createElement('div');d.style.cssText='font-weight:900;font-size:clamp(40px,8vw,90px);text-align:center';stage.append(d);
 try{const q=shuffle(Object.values(ALL));for(let k=0;k<q.length;k++){d.textContent=`${k+1}／${q.length}`;await draw('你',S.seat,r);await ask(q[k],r,{id:q[k].id})}act.innerHTML='';cap.innerHTML=S.miss.length?`有 ${S.miss.length} 題第一次沒答對，隔一段時間再來。`:'全部一次答對。';await click('回到開頭');home()}catch(e){if(!(e instanceof Stop))throw e}}
function home(){halt();document.body.className='home';document.querySelector('header').hidden=true;scene?.stop?.();scene=null;sceneName='';
 stage.innerHTML=`<svg viewBox="0 0 600 640" preserveAspectRatio="xMidYMax slice" role="img" aria-label="裝著號碼籤的籤筒">${[[-150,60,-13,3],[-95,20,-7,11],[-34,-30,-2,0],[34,30,4,5],[90,-5,9,8],[146,70,15,2]].map(([x,y,a,n])=>`<g transform="translate(${300+x*.75} ${130+y}) rotate(${a} 0 400)"><rect x="-27" width="54" height="460" rx="24" fill="${n?'#ffe9a8':'#ffd02e'}"/><text y="68" text-anchor="middle" font-size="36" id="${n?'':'myn'}">${n||S.seat}</text></g>`).join('')}<path d="M140 340h320l-24 300H164z" fill="#1c1326"/><path d="M140 340h320l-5 62H145z" fill="#3a2a4b"/><text x="300" y="530" text-anchor="middle" font-size="54" fill="#ffd02e">抽籤</text></svg>`;
 board.innerHTML=act.innerHTML='';cap.innerHTML='';
 act.innerHTML=`<div style="flex-basis:100%"><h1>${esc(L.title)}</h1><p>${esc(L.promise)}</p><p style="margin-top:20px"><b>選你的座號</b>，老師會抽籤點人</p><div class="seats">${Array.from({length:12},(_,i)=>`<button aria-pressed="${S.seat===i+1}" data-n="${i+1}">${i+1}</button>`).join('')}</div><div class="row" id="go"></div><p class="note">約 ${L.minutes} 分鐘。會用到耳朵和雙手，請戴耳機或開喇叭。</p></div>`;
 act.querySelectorAll('.seats button').forEach(b=>{const n=+b.dataset.n;if(L.mates.some(m=>m.seat===n)){b.disabled=true;b.title='這個座號有同學坐了';b.style.opacity=.35}b.onclick=()=>{SND.start();S.seat=n;save();act.querySelectorAll('.seats button').forEach(x=>x.setAttribute('aria-pressed',x===b));document.getElementById('myn').textContent=n;SND.speak({t:n+'號',a:L.seats?.[n]},sig)}});
 const g=$('go'),add=(t,c,f)=>{const b=document.createElement('button');b.textContent=t;b.className=c;b.onclick=()=>{SND.start();f()};g.append(b)};
 if(S.beat>0){add('接著上：'+B[S.beat].title,'go',()=>play(S.beat));add('從頭開始','',()=>play(0))}else add(S.done?'再上一次':'上課','go',()=>play(0));if(S.done)add('只複習點名','',quiz)}
cap.onclick=()=>sig.fin?.();$('quit').onclick=home;
$('mute').onclick=e=>{SND.mute(!SND.muted);e.target.textContent=SND.muted?'聲音關':'聲音開';e.target.setAttribute('aria-pressed',SND.muted)};
{const r=[1,1.25,1.5,.85];let i=0;$('speed').onclick=e=>{i=(i+1)%4;SND.rate(r[i]);e.target.textContent=r[i]+'×'}}
addEventListener('keydown',e=>{if(/INPUT|TEXTAREA/.test(e.target.tagName))return;const o=[...act.querySelectorAll('.o:not(:disabled)')];if(+e.key&&o[e.key-1])o[e.key-1].click();else if(e.key===' '&&e.target.tagName!=='BUTTON'){e.preventDefault();sig.fin?.()}});
window.SF={play,home,S,L,get scene(){return scene}};home();
}
