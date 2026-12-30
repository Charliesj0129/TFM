// 以可控制的錄音結束事件驗證時間順序。
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');

function sound() {
  const clips=[];
  class Audio {
    constructor() { clips.push(this); }
    play() { this.stopped=false; return Promise.resolve(); }
    pause() { this.stopped=true; }
    removeAttribute() {}
    load() {}
  }
  const context={Audio,document:{getElementById:()=>null},setTimeout(){},clearTimeout(){}};
  vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../engine/understanding/narration.js'),'utf8'),context);
  const button={setAttribute(){}},notice={};
  const voice=context.narrator(button,notice);
  return {clips,voice,button,notice};
}

test('沒有指定留白也要等話說完才可以揭曉',()=>{
  const {clips,voice,button}=sound();
  button.onclick();
  const c={meta:{clip:'x',breath:0},until:2};
  assert(voice.advance(c,1.95,2.05,1)<2);
  clips[0].onended();
  assert.equal(voice.advance(c,1.99,2.05,1),2.05);
});
test('較長的旁白延後切換，句後留白等長',()=>{
  const {clips,voice,button}=sound();
  button.onclick();
  const c={meta:{clip:'x',breath:1.25},until:5};
  assert.equal(voice.advance(c,3.7,3.8,1),3.75);
  assert.equal(voice.advance(c,3.75,3.85,1),3.75);
  clips[0].onended();
  assert.equal(voice.advance(c,3.75,3.85,1),3.85);
  assert.equal(clips.length,1);
});
test('關聲取消未播完的錄音，過期回呼不影響下一句',()=>{
  const {clips,voice,button,notice}=sound();
  const c={meta:{clip:'a',breath:1},until:3};
  voice.advance(c,0,.1,1);
  assert.equal(clips.length,0);
  button.onclick();
  voice.advance(c,0,.1,1);
  const expired=clips[0].onerror;
  button.onclick();
  assert(clips[0].stopped);
  button.onclick();
  voice.advance(c,3,3.1,1);
  assert.equal(clips.length,1);
  voice.advance({meta:{clip:'b',breath:.6},until:6},3.1,3.2,1);
  expired();
  assert.equal(notice.textContent,'');
  assert.equal(clips[1].stopped,false);
});
