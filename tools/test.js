// 自動上完整堂課：node tools/test.js <課程> [截圖資料夾]。電腦版每題先答錯再答對，手機版全部答對。
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const root=path.resolve(__dirname,'../site',process.argv[2]),out=process.argv[3];if(out)fs.mkdirSync(out,{recursive:true});let bad=0;const fail=m=>{bad++;console.log('要修  ',m)};
const T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.mp3':'audio/mpeg','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]),f=path.join(root,u==='/'?'index.html':u);if(!f.startsWith(root)||!fs.existsSync(f)){if(!/favicon/.test(u))fail('缺檔 '+u);r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(fs.readFileSync(f))});
async function lesson(b,name,opt,wrongFirst){const p=await b.newPage(opt);p.on('pageerror',e=>fail(name+' 程式錯誤 '+e.message));await p.addInitScript(()=>{window.FAST=true});
 if(process.env.SF_FONTS)await require(process.env.SF_FONTS)(p);
 await p.goto(`http://localhost:${srv.address().port}/`);await p.waitForTimeout(400);if(out)await p.screenshot({path:`${out}/${name}-home.png`});
 await p.click('.seats button:not(:disabled)');await p.click('#go .go');const n=await p.evaluate(()=>LESSON.beats.length);let seen=-1,wrongs=0,shots={};const t0=Date.now();
 while(Date.now()-t0<50000){const s=await p.evaluate(w=>{const v=e=>e&&!e.disabled&&e.offsetParent,q=s=>[...document.querySelectorAll(s)].filter(v),home=document.body.className==='home',beat=SF.S.beat;if(home)return{home,done:SF.S.done};
   const st=SF.L.beats[beat].steps,o={beat,over:document.documentElement.scrollWidth-innerWidth,ke:document.querySelectorAll('.katex-error').length,leak:/undefined|NaN|\$/.test(document.body.innerText),stage:document.getElementById('stage').offsetHeight,desk:document.getElementById('desk').scrollHeight-document.getElementById('desk').clientHeight};
   if(document.querySelector('#knob')&&/拉上面/.test(document.getElementById('act').innerText)){o.act='do';return o}
   const T=document.querySelector('textarea');if(T&&!T.value){T.value='先推走電洞，能帶彎兩個拳頭，玻璃分壓，形成通道';o.act='text';return o}
   const os=q('#act .o');if(os.length){o.act='opts';o.n=os.length;return o}const g=q('#act .go');if(g.length){o.act='go';o.label=g[0].textContent;return o}o.act='wait';return o},wrongFirst);
  if(s.home){if(!s.done)fail(name+' 沒有上完就回到開頭');console.log(`${name}：上完 ${n} 段，答錯再答對 ${wrongs} 題，${((Date.now()-t0)/1000).toFixed(0)} 秒`);const again=await p.locator('text=只複習點名').count();if(!again)fail(name+' 沒有出現複習');await p.close();return}
  if(s.over>0)fail(`${name} 第 ${s.beat} 段橫向溢出 ${s.over}`);if(s.ke)fail(name+' 公式錯誤');if(s.leak)fail(name+` 第 ${s.beat} 段有未處理的文字`);
  const key=s.beat+'-'+s.act;if(out&&!shots[key]&&s.act!=='wait'){shots[key]=1;await p.waitForTimeout(250);await p.screenshot({path:`${out}/${name}-${key}.png`})}
  try{if(s.act==='do')await p.evaluate(()=>{const st=SF.L.beats[SF.S.beat].steps.filter(x=>x.kind==='do'),k=document.getElementById('knob');window._i=(window._i||0);const g=st[(window._i++>>2)%st.length].goal;k.value=(g.min+Math.min(g.max,g.min+.5))/2;k.dispatchEvent(new Event('input'))});
  else if(s.act==='opts'){const w=await p.evaluate(w=>{const st=SF.L.beats[SF.S.beat].steps,bs=[...document.querySelectorAll('#act .o:not(:disabled)')],all=SF.L.beats.flatMap(b=>b.steps).flatMap(s=>s.opts||[]),tx=b=>b.textContent.trim();window._w=window._w||{};const id=bs.map(tx).sort().join();const ok=bs.find(b=>all.some(o=>o.ok&&o.t===tx(b))),no=bs.find(b=>b!==ok);if(w&&ok&&!window._w[id]){window._w[id]=1;no.click();return 1}(ok||bs[0])?.click();return 0},wrongFirst);wrongs+=w}
  else if(s.act==='go')await p.locator('#act .go').first().click({timeout:800})}catch(e){}
  await p.waitForTimeout(s.act==='wait'?25:60)}fail(name+' 卡住：'+JSON.stringify(await p.evaluate(()=>[SF.S.beat,document.getElementById('cap').innerText,document.getElementById('act').innerText])))}
srv.listen(0,async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});await Promise.all([lesson(b,'desktop',{viewport:{width:1280,height:800},colorScheme:'light'},true),lesson(b,'mobile',{viewport:{width:390,height:800},colorScheme:'dark'},false)]);
 // 真聲音：第一句旁白要真的播放，而且播完才換下一句
 const p=await b.newPage();await p.goto(`http://localhost:${srv.address().port}/`);await p.click('#go .go');await p.waitForTimeout(500);const a=await p.innerText('#cap');await p.waitForTimeout(6500);const c=await p.innerText('#cap');if(a===c)fail('旁白沒有自動換句');else console.log('旁白自動換句正常');await b.close();srv.close();console.log(bad?`${bad} 項要修`:'全部通過');process.exit(bad?1:0)});
