// 直接開啟輸出的檔案，關閉網路，檢查沒有多抓相對路徑資源，聲音也有封裝。
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
(async()=>{
  const browser=await chromium.launch();
  try {
    for(const file of process.argv.slice(2)) {
      const url=pathToFileURL(file).href,errors=[];
      const p=await browser.newPage({offline:true,viewport:{width:390,height:820}});
      p.on('request',r=>{if(r.url()!==url&&!r.url().startsWith('data:'))errors.push('載入外部檔案')});
      p.on('pageerror',e=>errors.push(e.message));
      await p.addInitScript(()=>{
        const play=HTMLMediaElement.prototype.play;
        HTMLMediaElement.prototype.play=function(){window.nowPlaying=this;return play.call(this)};
      });
      await p.goto(url);
      await p.waitForFunction(()=>window.FILM?.END>0,null,{timeout:3500});
      assert(!await p.evaluate(()=>!!window.nowPlaying),'未選旁白前播放');
      const count=await p.evaluate(()=>Object.keys(JSON.parse(document.getElementById('voiceFiles').textContent)).length);
      if(count)await p.check('#optIn');
      await p.click('#i button');
      if(count) {
        await p.waitForFunction(()=>window.nowPlaying?.currentTime>.05,null,{timeout:5000});
        assert(await p.evaluate(()=>window.nowPlaying.currentSrc.startsWith('data:audio/mpeg;base64,')));
        await p.click('#voice');
      }
      await p.evaluate(()=>FILM.seek(FILM.ASK[0].t-.08));
      await p.waitForSelector('#o button',{timeout:3000});
      assert.deepEqual(errors,[]);
      console.log(await p.title(),count,'個內嵌音檔，離線開啟與停筆正常');
      await p.close();
    }
  } finally {await browser.close()}
})().catch(e=>{console.error(e.message);process.exitCode=1});
