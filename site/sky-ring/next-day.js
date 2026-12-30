// 匿名紀錄只留在這個瀏覽器。草稿與紙上作答不進 localStorage，也不傳出。
function nextDay(lesson) {
  const key = 'tfm:transfer:' + lesson.id + ':' + lesson.revision;
  const dlg = document.querySelector('#challenge');
  const problem = document.querySelector('#problem');
  const review = document.querySelector('#review');
  const task = lesson.next_day;
  const containers = document.querySelectorAll('.returning');
  const day = () => {
    const date = new Date();
    return Math.floor(Date.UTC(date.getFullYear(),date.getMonth(),date.getDate())/86400000);
  };
  const item = (parent, tag, value) => {
    const node = document.createElement(tag);
    node.textContent = value;
    parent.append(node);
    return node;
  };
  let record, blocked = false;
  function read() {
    try { record = JSON.parse(localStorage.getItem(key)); }
    catch { blocked = true; }
  }
  function save() {
    try { localStorage.setItem(key,JSON.stringify(record)); }
    catch { blocked = true; }
  }
  function render() {
    for (const area of containers) {
      area.replaceChildren();
      if (blocked) {
        item(area,'p','瀏覽器未允許本機紀錄，無法保留隔天題進度。');
      } else if (record) {
        const elapsed = day()-record.learned;
        if (elapsed < 1) {
          item(area,'p','明天用同一個瀏覽器回來，換一道沒看過的題目。');
        } else {
          const label = record.tested ? '回看第一次作答紀錄' :
            elapsed === 1 ? '挑戰隔天陌生題' : '補做新題（不計隔天成效）';
          item(area,'button',label).onclick = open;
        }
      }
    }
  }
  function download() {
    const file = new Blob([JSON.stringify(record,null,2)], {type:'application/json'});
    const link = document.createElement('a');
    link.href = URL.createObjectURL(file);
    link.download = lesson.id + '-' + record.attempt + '.json';
    link.click();
    setTimeout(()=>URL.revokeObjectURL(link.href),1000);
  }
  function answer() {
    review.replaceChildren();
    item(review,'p',record.assisted?'首次作答有借助提示或未能獨立寫完。':'你回報首次沒有看提示。這還不能判斷推理正確。');
    if (record.familiar) item(review,'p','已見過原題，不列入陌生題。');
    if (record.tested-record.learned!==1) item(review,'p','這次不在隔天的量測範圍內。');
    for (const [k,title] of [['start','怎麼起步'],['reason','推理'],['check','檢查']]) {
      item(review,'h3',title);
      item(review,'p',task[k]);
    }
    item(review,'p','保留紙上的第一次作答供人工複核。紀錄只含課程、日期、匿名試次與作答方式，不含答案或姓名。');
    item(review,'button','下載待複核紀錄').onclick = download;
  }
  function open() {
    read();
    if (blocked || !record || day() <= record.learned) return render();
    problem.replaceChildren();
    review.replaceChildren();
    item(problem,'p',task.prompt);
    dlg.showModal();
    if (record.tested) return answer();
    item(review,'p','先闔上教材，在紙上寫第一步、理由和檢查。送出後才能看對照，第一次的紀錄會保留。');
    const label = document.createElement('label');
    const seen = document.createElement('input');
    seen.type = 'checkbox';
    label.append(seen,' 我以前看過這一題');
    review.append(label);
    function seal(assisted) {
      read();
      if (blocked || !record || day() <= record.learned) { dlg.close(); return render(); }
      if (!record.tested) {
        record = {...record, tested:day(), familiar:seen.checked, assisted, review:null};
        save();
      }
      render();
      answer();
    }
    item(review,'button','獨立寫完，對照推理').onclick = () => seal(false);
    item(review,'button','用了提示或還沒寫出來').onclick = () => seal(true);
  }
  read();
  render();
  window.addEventListener('pageshow',()=>{read();render();});
  document.addEventListener('visibilitychange',()=>{if(!document.hidden){read();render();}});
  return () => {
    read();
    if (!record && !blocked) {
      const attempt = Array.from(crypto.getRandomValues(new Uint8Array(10)),
        n=>n.toString(16).padStart(2,'0')).join('');
      record = {schema:1,lesson:lesson.id,revision:lesson.revision,attempt,learned:day()};
      save();
    }
    render();
  };
}
