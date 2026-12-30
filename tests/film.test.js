// 僅載入手繪引擎，在最小的假畫面上跑板書與字幕，不依賴網路。
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');

function drawFormula(text) {
  const source=fs.readFileSync(path.join(__dirname,'../engine/film/film.js'),'utf8');
  const fake=()=>({
    style:{setProperty(){}},querySelectorAll:selector=>selector==="button"?[{},{}]:[],querySelector:()=>({}),
    setAttribute(){},append(){},getBoundingClientRect(){return {}}
  });
  const elements=Object.fromEntries('b c d s p r i e o'.split(' ').map(id=>[id,fake()]));
  const context={
    window:{},addEventListener(){},requestAnimationFrame(){},
    document:{getElementById:id=>elements[id],querySelector:fake,querySelectorAll:()=>[],createElement:fake}
  };
  vm.runInNewContext(source,context);
  context.film({},pen=>pen.during(()=>pen.write(10,20,text),()=>pen.say(text)));
  context.window.FILM.seek(context.window.FILM.END-.001);
  return [elements.b.innerHTML,elements.c.innerHTML];
}
function plain(html){return html.replace(/<[^>]*>/g,'');}

test('多個冪次中間的符號與後項要留在基線',()=>{
  const [board,caption]=drawFormula('x^{2} + y^{2} = r^{2}');
  for(const html of [board,caption])assert.equal(plain(html),'x2 + y2 = r2');
  assert.equal((caption.match(/<sup>/g)||[]).length,3);
});
test('同一頁可用下標、指數及指數內的下標',()=>{
  const [board,caption]=drawFormula('V_{fb} = e^{x_i} − 1');
  for(const html of [board,caption])assert.equal(plain(html),'Vfb = exi − 1');
  assert.match(caption,/<sup><sub><i>i<\/i><\/sub><\/sup>/);
});
test('比較符號與文本在板書和字幕中都要當文字',()=>{
  for(const html of drawFormula('x < y & <input>')) {
    assert.doesNotMatch(html,/<input>/);
    assert.equal(plain(html),'x &lt; y &amp; &lt;input&gt;');
  }
});

const lessonSource=fs.readFileSync(path.join(__dirname,'../engine/understanding/lesson.js'),'utf8');
test('表格依各欄的最長標籤分配位置，從一欄到十欄',()=>{
  const context={};
  vm.runInNewContext(lessonSource,context);
  for(const cells of [['名稱'],['第一組條件','第二組條件'],['編號','輸入電壓','電流'],['版本',0,1,2,3,4,5,6,7,8]]){
    const columns=context.tableLayout([cells,cells.map(()=>'?')]);
    assert.equal(columns.length,cells.length);
    let right=0;
    for(const [j,cell] of cells.entries()){
      const {x,size}=columns[j];
      const radius=String(cell).length*size/2;
      assert(x-radius>right&&x+radius<720&&size>=24);
      right=x+radius;
    }
  }
});
