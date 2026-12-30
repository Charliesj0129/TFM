// 與 test_page.js 共用入口。所有檔案以 file:// 開啟，失敗不得只印訊息。
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');
const lid = process.argv[2], output=process.argv[3];
const root = path.resolve(__dirname,'..');
const src = path.join(root,'lessons',lid), site=path.join(root,'site',lid);
const modern = fs.existsSync(path.join(src,'film.yaml'));
const url = pathToFileURL(path.join(site,'index.html')).href;
const errors=[];
const shot = async(p,name)=>{
  if(output)await p.screenshot({path:path.join(output,name+'.png')});
};
async function open(browser,width,height,controlled=false) {
  const p=await browser.newPage({viewport:{width,height}});
  p.setDefaultTimeout(5000);
  p.on('pageerror',e=>errors.push(e.message));
  p.on('requestfailed',r=>{
    if(modern && !r.url().endsWith('.mp3'))errors.push('缺少資源 '+path.basename(r.url()));
  });
  if(process.env.SF_FONTS)await require(process.env.SF_FONTS)(p);
  if(controlled)await p.addInitScript(()=>{
    // 僅推進播放器的動畫時鐘，測整堂課時不跳過任何一道題。
    let callback, now=0;
    const raf=window.requestAnimationFrame;
    window.requestAnimationFrame=fn=>fn.name==='loop'?(callback=fn,0):raf.call(window,fn);
    window.frame=()=>callback(now+=100);
  });
  await p.goto(url);
  await p.waitForFunction(()=>window.FILM!==undefined);
  await p.evaluate(()=>document.fonts.ready);
  return p;
}

async function inspect(browser,w,h) {
  const p=await open(browser,w,h), tag=w+'-';
  const summary=await p.evaluate(()=>[FILM.CAP.length,FILM.ASK.length,FILM.END]);
  assert(summary[0]>0&&summary[1]>0&&Number.isFinite(summary[2]),'動畫時間軸無效');
  await shot(p,tag+'cover');
  await p.evaluate(()=>document.querySelector('#i').hidden=true);
  for(let i=0;i<summary[0];i++) {
    const status=await p.evaluate(async ([i,modern])=>{
      const c=FILM.CAP[i], el=document.querySelector('#c'), svg=document.querySelector('#b');
      FILM.seek(c.until-.002);
      await document.fonts.ready;
      const bad=[], v=svg.viewBox.baseVal;
      if(el.scrollWidth>el.clientWidth+2||el.scrollHeight>el.clientHeight+3)bad.push('字幕被切掉');
      if(document.documentElement.scrollWidth>innerWidth+1)bad.push('整頁溢出');
      if(/undefined|NaN|Infinity/.test(svg.innerHTML+el.textContent))bad.push('未定義的數字');
      const rects=[...svg.querySelectorAll('text')].map(t=>t.getBBox());
      for(const [j,a] of rects.entries()){
        if(a.x<v.x-1||a.x+a.width>v.x+v.width+2||a.y<v.y-3||a.y+a.height>v.y+v.height+6)bad.push('板書超出白板 '+j);
        if(modern)for(const b of rects.slice(j+1)){
          if(Math.min(a.x+a.width,b.x+b.width)>Math.max(a.x,b.x)+4&&
             Math.min(a.y+a.height,b.y+b.height)>Math.max(a.y,b.y)+5)bad.push('兩行板書重疊');
        }
      }
      if(modern && c.meta?.step?.think){
        const answer=FILM.CAP[i+1]?.meta?.step;
        if(answer?.derive && svg.textContent.includes(answer.derive))bad.push('先露出下一行答案');
      }
      return {bad,show:c.aha||c.meta?.step?.board||c.meta?.step?.derive};
    },[i,modern]);
    for(const failure of status.bad)errors.push(tag+i+' '+failure);
    if(process.env.SF_ALL_SHOTS||status.show||status.bad.length)await shot(p,tag+i);
  }
  if(w===1280 && fs.existsSync(path.join(src,'verify.js'))){
    const check=fs.readFileSync(path.join(src,'verify.js'),'utf8');
    const numbers=await p.evaluate('(\n'+check+'\n)()');
    assert(Object.keys(numbers).length,'verify.js 沒有核對任何數值');
    for(const [name,value] of Object.entries(numbers)) {
      console.log(name+' 誤差 '+(100*value).toFixed(5)+'%');
      assert(Number.isFinite(value) && value>=0 && value<.01,name+' 超過誤差上限');
    }
  }
  await p.close();
  console.log(w+'px｜'+summary[0]+' 句、'+summary[1]+' 次停筆或提問');
}

async function playThrough(browser) {
  const p=await open(browser,375,760,true);
  const audio=[];
  await p.evaluate(()=>{
    const create=window.Audio;
    window.createdAudio=0;
    window.Audio=class extends create { constructor(...args){super(...args);window.createdAudio++;} };
  });
  p.on('request',r=>{if(r.url().endsWith('.mp3'))audio.push(r.url());});
  await p.evaluate(()=>document.querySelector('#i button').click());
  const n=await p.evaluate(()=>FILM.ASK.length);
  let hint=false, rest=false, hasTest=false;
  for(let i=0;i<n;i++) {
    const result=await p.evaluate(i=>{
      for(let j=0;!FILM.waiting&&j<10000;j++)window.frame();
      const q=FILM.ASK[i], t=FILM.time;
      for(let j=0;j<50;j++)window.frame();
      const btn=document.querySelector('#o button');
      return {stopped:FILM.waiting&&FILM.time===t&&t===q.t,write:!!q.w,test:!!q.w?.test,
        rest:typeof q.o?.[1]?.[1]==='number',visible:btn&&btn.getBoundingClientRect().bottom<innerHeight,
        full:[...document.querySelectorAll('#c i')].every(i=>i.style.opacity==='1')};
    },i);
    assert(result.stopped&&result.visible&&result.full,'第 '+i+' 題未在完整提問時停住 '+JSON.stringify(result));
    if(result.rest&&!rest) {
      rest=true;
      const ok=await p.evaluate(()=>{
        const t=FILM.time;
        document.querySelectorAll('#o button')[1].click();
        return FILM.time<t&&FILM.playing;
      });
      assert(ok,'不能單段重播');
      i=await p.evaluate(()=>FILM.ASK.findIndex(q=>q.t>FILM.time))-1;
      continue;
    }
    if(result.write&&(!hint||(!hasTest&&result.test))){
      hint=true;
      if(result.test)hasTest=true;
      await p.evaluate(()=>{
        document.querySelector('#o button.g').click();
        window.frame();
      });
      assert(await p.evaluate(()=>FILM.waiting&&!FILM.playing),'提示後自行揭曉');
      await shot(p,result.test?'test-hint':'hint');
    }
    if(i===0)await shot(p,'question');
    await p.evaluate(()=>document.querySelector('#o button').click());
  }
  await p.evaluate(()=>{for(let j=0;document.querySelector('#e').hidden&&j<5000;j++)window.frame();});
  assert(await p.isVisible('#e'),'沒有抵達結尾');
  const count=await p.evaluate(()=>FILM.ASK.filter(q=>q.w?.test).length);
  assert.equal(await p.locator('#rep li').count(),count,'混入途中紀錄或漏收默寫');
  assert.equal(await p.locator('#rep button').count(),1,'沒有單獨留下需要提示的默寫');
  assert.equal(audio.length,0,'預設無聲卻載入錄音');
  assert.equal(await p.evaluate(()=>window.createdAudio),0,'預設無聲時不必啟動音訊');
  await shot(p,'end');
  if(modern){
    assert(rest,'缺少段落重播');
    await measureDay(p);
  }
  await p.evaluate(()=>document.querySelector('#rep button').click());
  assert(await p.isHidden('#e')&&await p.evaluate(()=>FILM.playing),'回到卡住的位置失敗');
  await p.reload();
  await p.evaluate(()=>document.querySelectorAll('#i button')[1].click());
  assert(await p.evaluate(()=>FILM.time>0&&FILM.playing),'直接默寫未跳到指定位置');
  await p.close();
  console.log('無聲試上｜停筆、提示、重看與結尾正常');
}

async function measureDay(p) {
  const key=await p.evaluate(()=>Object.keys(localStorage).find(k=>k.startsWith('tfm:transfer:')));
  assert(key,'完整試上後未建立隔天練習');
  assert.equal(await p.locator('.returning button').count(),0,'當天不應看到新題');
  await p.evaluate(key=>{
    const data=JSON.parse(localStorage.getItem(key));
    data.learned--;
    localStorage.setItem(key,JSON.stringify(data));
    window.dispatchEvent(new Event('pageshow'));
    document.querySelector('#e .returning button').click();
  },key);
  assert(await p.isVisible('#challenge'),'隔天不能作答');
  assert.equal(await p.locator('#review h3').count(),0,'作答前露出評準');
  await shot(p,'next-day');
  await p.evaluate(()=>document.querySelectorAll('#review button')[1].click());
  assert.equal(await p.locator('#review h3').count(),3);
  const state=await p.evaluate(k=>JSON.parse(localStorage.getItem(k)),key);
  assert(state.assisted&&state.review===null,'使用提示或按下送出竟算成功');
  await p.evaluate(()=>{
    document.querySelector('#challenge').close();
    document.querySelector('#e .returning button').click();
  });
  assert.equal(await p.locator('#review button').count(),1,'能重填第一次作答');
  const [download]=await Promise.all([p.waitForEvent('download'),p.click('#review button')]);
  assert.deepEqual(JSON.parse(fs.readFileSync(await download.path(),'utf8')),state,'下載的紀錄和紙本複核狀態不同');
  await p.evaluate(()=>document.querySelector('#challenge').close());
  // 在同一份合成試次檢查晚回來、已見過、未核對的情形。先移除上一個模擬的提交。
  await p.evaluate(k=>{
    const {schema,lesson,revision,attempt,learned}=JSON.parse(localStorage.getItem(k));
    localStorage.setItem(k,JSON.stringify({schema,lesson,revision,attempt,learned:learned-1}));
    window.dispatchEvent(new Event('pageshow'));
  },key);
  assert.match(await p.innerText('#e .returning button'),/補做/);
  await p.click('#e .returning button');
  await p.check('#review input');
  await p.locator('#review button').first().click();
  const later=await p.evaluate(k=>JSON.parse(localStorage.getItem(k)),key);
  assert(later.familiar && !later.assisted && later.review===null && later.tested-later.learned===2);
  assert.match(await p.innerText('#review'),/不列入陌生題/);
  assert.match(await p.innerText('#review'),/不在隔天/);
  await p.evaluate(()=>document.querySelector('#challenge').close());
  console.log('隔天練習｜當天隱藏、隔天先答、下載、不能重寫首次紀錄、補做與已見題分開');
}

async function checkEligibility(browser) {
  const p=await open(browser,375,760,true);
  for(const jumpToTest of [true,false]){
    await p.evaluate(skip=>{
      document.querySelectorAll('#i button')[skip?1:0].click();
      if(!skip)FILM.seek(FILM.CAP.find(c=>c.meta.chapter.id===LESSON.chapters.at(-1).id).a);
      for(let i=0;i<20000&&document.querySelector('#e').hidden;i++){
        window.frame();
        if(FILM.waiting)document.querySelector('#o button').click();
      }
    },jumpToTest);
    assert(await p.isVisible('#e'),'跳到重建後未到結尾');
    assert.equal(await p.evaluate(()=>localStorage.length),0,'跳過講解不應計入完整課程');
    await p.reload();
  }
  await p.addInitScript(()=>{
    Object.defineProperty(window,'localStorage',{get(){throw new DOMException('不允許','SecurityError')}});
  });
  await p.reload();
  assert.match(await p.innerText('#i .returning'),/無法保留/);
  await p.evaluate(()=>{
    document.querySelector('#i button').click();
    for(let i=0;!FILM.waiting&&i<3000;i++)window.frame();
  });
  assert(await p.evaluate(()=>FILM.waiting),'本機儲存被封鎖時不能試上');
  await p.close();
  console.log('資格檢查｜直接重建與快轉排除，無本機儲存可繼續學習');
}

async function voiceCheck(browser){
  const p=await open(browser,1280,800);
  if(!await p.evaluate(()=>LESSON.recorded)){
    assert(await p.isHidden('#soundChoice')&&await p.isHidden('#voice'));
    console.log('無聲建置，沒有執行旁白播放測試');
    await p.close();return;
  }
  const files=await p.evaluate(()=>FILM.CAP.map(c=>c.meta?.clip).filter(Boolean));
  for(const clip of files)assert(fs.statSync(path.join(site,'voice',clip+'.mp3')).size>500,'空錄音');
  await p.evaluate(()=>{
    const play=HTMLMediaElement.prototype.play;
    window.samples=[];
    HTMLMediaElement.prototype.play=function(){if(!window.samples.includes(this))window.samples.push(this);return play.call(this);};
  });
  await p.check('#optIn');
  await p.click('#i button');
  await p.waitForFunction(()=>window.samples[0]?.currentTime>.05);
  await p.click('#p');
  assert(await p.evaluate(()=>window.samples.every(a=>a.paused)),'暫停後仍有聲音');
  await p.click('#p');
  await p.waitForFunction(()=>window.samples[0]?.currentTime>.2);
  await p.click('#r');
  await p.waitForFunction(()=>window.samples[0]?.playbackRate===1.5);
  await p.waitForFunction(()=>window.samples.length>=2,null,{timeout:30000});
  assert(await p.evaluate(()=>window.samples.filter(a=>!a.paused).length<=1),'兩句同時播放');
  await p.click('#voice');
  assert(await p.evaluate(()=>window.samples.every(a=>a.paused)),'關閉後聲音殘留');
  await p.evaluate(()=>FILM.seek(FILM.ASK[0].t-.05));
  await p.waitForFunction(()=>FILM.waiting);
  await p.click('#reference');
  assert(await p.isVisible('#notes'));
  await p.keyboard.press('Escape');
  assert(await p.evaluate(()=>FILM.waiting),'看完出處就漏掉作答');
  const prompt=await p.evaluate(()=>{
    const q=FILM.ASK[0];
    return FILM.CAP.findLast(c=>c.a<=q.t).meta.clip;
  });
  await p.click('#voice');
  const oldCount=await p.evaluate(()=>window.samples.length);
  await p.click('#o button');
  await p.waitForFunction(n=>window.samples.length>n,oldCount);
  assert(!await p.evaluate(clip=>window.samples.at(-1).src.includes(clip),prompt),'停筆時開啟旁白，作答後竟然重念上一題');
  await p.evaluate(()=>{
    const q=FILM.ASK[0];
    FILM.seek(FILM.CAP.findLast(c=>c.a<=q.t).a);
  });
  await p.waitForFunction(clip=>window.samples.at(-1).src.includes(clip)&&window.samples.at(-1).currentTime>.1,prompt);
  assert(await p.evaluate(()=>!FILM.waiting&&window.samples.filter(a=>!a.paused).length===1),'換段後錄音重疊');
  await p.waitForFunction(()=>FILM.waiting,null,{timeout:30000});
  assert(await p.evaluate(()=>window.samples.at(-1).ended&&!FILM.playing),'提問未唸完就停下或自動揭曉');
  await p.close();
  const missing=await open(browser,375,760);
  await missing.route('**/*.mp3',route=>route.abort());
  await missing.check('#optIn');
  await missing.click('#i button');
  await missing.waitForFunction(()=>document.querySelector('#voice').getAttribute('aria-pressed')==='false');
  assert(await missing.evaluate(()=>FILM.playing),'無法播放時沒有退回無聲');
  await missing.close();
  console.log('旁白｜實播、自動換句、暫停、變速、關閉與缺檔回退正常');
}

(async()=>{
  const browser=await chromium.launch();
  try {
    await Promise.all([inspect(browser,1280,800),inspect(browser,375,760)]);
    await playThrough(browser);
    if(modern)await Promise.all([voiceCheck(browser),checkEligibility(browser)]);
    if(errors.length)throw Error(errors.join('\n'));
    console.log(lid+' 全部通過');
  } finally {await browser.close();}
})().catch(e=>{console.error(e.message);if(errors.length)console.error(errors.slice(0,15));process.exitCode=1;});
