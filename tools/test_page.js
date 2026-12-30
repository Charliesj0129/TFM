// node tools/test_page.js <課程> [截圖資料夾]：檢查講義式頁面的數字、版面與練習
const {chromium}=require('playwright'),path=require('path');const f='file://'+path.resolve(__dirname,'../site',process.argv[2],'index.html'),out=process.argv[3];let bad=0;const fail=m=>{bad++;console.log('要修  ',m)};
if(require('fs').existsSync(path.resolve(__dirname,'../lessons',process.argv[2],'film.yaml')) ||
   require('fs').existsSync(path.resolve(__dirname,'../lessons',process.argv[2],'script.js'))){
  require('./test_film');
} else (async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});await Promise.all([[1280,'light'],[1280,'dark'],[720,'light'],[375,'light'],[375,'dark']].map(async([w,c])=>{const n=w+c,p=await b.newPage({viewport:{width:w,height:850},colorScheme:c});p.on('pageerror',e=>fail(n+' '+e.message));if(process.env.SF_FONTS)await require(process.env.SF_FONTS)(p);await p.goto(f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
 for(let i=0;await p.$('#b'+i);i++)await p.click('#b'+i);
 const r=await p.evaluate(()=>{const o=[...document.querySelectorAll('body *')].filter(e=>!e.closest('.eq,.scroll,.katex')&&e.getBoundingClientRect().right>innerWidth+1).slice(0,3).map(e=>e.tagName+'.'+e.className+' '+e.textContent.slice(0,20));return{o,sw:document.documentElement.scrollWidth-innerWidth,ke:document.querySelectorAll('.katex-error').length,leak:/\$|undefined|NaN/.test(document.body.innerText),small:[...document.querySelectorAll('figure text')].filter(t=>{const a=t.getBoundingClientRect(),s=t.closest('svg').getBoundingClientRect();return a.left<s.left-20||a.right>s.right+14}).map(t=>t.textContent)}});
 const cut=w<400?await p.evaluate(()=>[...document.querySelectorAll('.eq')].filter(e=>e.scrollWidth>e.clientWidth+2).map(e=>e.textContent.slice(0,30))):[];if(cut.length)fail(n+' 公式被切掉 '+cut);
 if(r.sw>0||r.o.length)fail(n+' 溢出 '+r.o);if(r.ke)fail(n+' 公式錯誤');if(r.leak)fail(n+' 有未處理文字');if(r.small.length)fail(n+' 圖上文字出界 '+r.small);
 if(out)await p.screenshot({path:`${out}/${n}.png`,fullPage:true});
 if(n==='1280light'){// 與獨立數值積分比較
  const e=await p.evaluate('('+require('fs').readFileSync(path.resolve(__dirname,'../lessons',process.argv[2],'verify.js'),'utf8').replace(/^\/\/.*$/gm,'').trim()+')()');for(const[k,v]of Object.entries(e)){console.log(k,'誤差',(v*100).toFixed(4)+'%');if(!(v<.01))fail('數值誤差 '+k)}
  await p.fill('#w0','測試');await p.check('#c0-0');await p.reload();await p.waitForTimeout(200);if(await p.inputValue('#w0')!=='測試'||!await p.isChecked('#c0-0'))fail('重新整理後作答不見了')}
 await p.close()}));await b.close();console.log(bad?bad+' 項要修':'全部通過');process.exit(bad?1:0)})();
