// 新課只寫 film.yaml 與需要的專業圖。時間軸、留白、停筆、出處與複習由共用引擎處理。
function tableLayout(rows) {
  // 每欄先留足最長一格的字寬，再平分多餘空間。兩欄比較和十欄序列都置中。
  const units=rows[0].map((_,j)=>Math.max(...rows.map(row=>Array.from(String(row[j])).length)));
  const total=units.reduce((a,b)=>a+b,0);
  const size=Math.min(32,(672-14*units.length)/total);
  const gap=(672-size*total)/units.length;
  let edge=24;
  return units.map(n=>{
    const width=n*size+gap;
    edge+=width;
    return {x:edge-width/2,size};
  });
}

function startLesson(data) {
  const $ = id => document.getElementById(id);
  const claims = {observation:'觀測',inference:'作者推論',extension:'教學補充'};
  $('kind').textContent = {lecture:'講義',exercise:'習題',paper:'論文'}[data.kind];
  $('puzzle').textContent = data.puzzle;
  $('core').textContent = data.core;
  const finish = nextDay(data);
  const timeline = {};
  const voice = narrator($('voice'), $('notice'));
  if (data.recorded) {
    $('voice').hidden = $('soundChoice').hidden = false;
    $('optIn').checked = false;
    $('optIn').onchange = () => $('voice').click();
  }
  let current, fromStart = false, reverseOnly = true;
  const starts = {};
  film(timeline, pen=>{
    const {say,write,draw,line,aha,yours,rest,cue,now,wait,during,clear,completeBoard}=pen;
    let alt;
    data.chapters.forEach((chapter,index)=>{
      const last = index === data.chapters.length-1;
      starts[chapter.id] = now();
      if (last) timeline.jump=now();
      let row=0;
      chapter.steps.forEach(step=>{
        const breath = step.pause ?? (step.insight ? 1.25 : step.derive ? 1 : .6);
        if (step.board) {
          clear();
          row=0;
          alt=data.boards[step.board].alt;
        }
        cue({chapter,index,step,alt,clip:step.clip,breath});
        during(()=>{
          if (step.board) {
            const board=data.boards[step.board];
            if (board.custom) illustrate(step.board,pen);
            else if(board.rows){
              const columns=tableLayout(board.rows);
              board.rows.forEach((cells,i)=>{
                const y=110+69*i;
                cells.forEach((cell,j)=>{
                  const {x,size}=columns[j];
                  write(x,y,String(cell), !i?'blue':cell==='壞'?'red':cell==='？'?'dim':'ink',
                    {an:'middle',size});
                });
                if(i===0) draw(line(24,y+21,698,y+21),'dim',.4,{w:2});
              });
            } else board.lines.forEach((s,i)=>{
              write(360,92+76*i,s,i===0?'blue':'ink',{an:'middle',size:Math.min(34,620/s.length)});
            });
          }
          if(step.derive){
            const y=405+row*61;
            if(row===0) draw(line(68,359,652,359),'dim',.3,{w:1.5});
            write(360,y,step.derive,row===2?'red':'ink',{an:'middle',size:Math.min(34,950/step.derive.length)});
            row++;
          }
        },()=>{
          if (step.think) {
            yours(step.name,step.think,step.hints,{
              test:last,back:starts[step.back||chapter.id],role:step.role
            });
          } else if (step.insight) aha(step.insight,breath);
          else say(step.why||step.say,breath);
        });
        if (step.think) {
          wait(breath);
          completeBoard();
        }
      });
      if (!last) {
        cue({chapter,index,alt});
        rest('到這裡先停一下。要接著想，還是重看這一段？',starts[chapter.id]);
      }
    });
  },{
    voice,
    onStart(){fromStart=true;reverseOnly=true;},
    onSeek(from,to){if (to > from + .01) reverseOnly=false;},
    onFinish(tests){
      if (fromStart && reverseOnly && tests.length>=2) finish();
    },
    onCaption(c) {
      if (!c.meta) return;
      current=c.meta;
      const {chapter,index,alt}=current;
      $('chapter').textContent = [String(index+1).padStart(2,'0'),claims[chapter.claim],chapter.title]
        .filter(Boolean).join(' · ');
      $('b').setAttribute('aria-label',alt);
    }
  });
  $('d').textContent='無聲約 '+Math.max(1,Math.round(FILM.END/60))+' 分鐘。準備紙筆，停筆不限時。';
  $('reference').onclick = () => {
    if (!current) return;
    const playing = FILM.playing;
    FILM.stop();
    const src = data.sources[current.step?.source || current.chapter.source];
    const title = document.createElement(src.url?'a':'strong');
    title.textContent = src.title;
    if (src.url) { title.href=src.url;title.rel='noopener noreferrer';title.target='_blank'; }
    const where = document.createElement('p');
    where.textContent = src.where;
    $('source').replaceChildren(title,where);
    $('glossary').replaceChildren();
    // 只顯示目前為止已經寫在白板上的符號。問題和隔天題不預告後面的解。
    const used = new Set(FILM.CAP.filter(c=>c.a<=FILM.time).flatMap(c=>c.meta?.step?.uses||[]));
    for (const symbol of used) {
      const term=document.createElement('dt'), desc=document.createElement('dd');
      term.textContent=symbol;
      desc.textContent=data.terms[symbol];
      $('glossary').append(term,desc);
    }
    $('notes').onclose=()=>{if (playing) FILM.play();};
    $('notes').showModal();
  };
}
