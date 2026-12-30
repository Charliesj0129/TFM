// 三維單位向量繞兩站連線旋轉。畫面採斜投影，不把示意線當量測資料。
function direction(ratio, phase) {
  const radius = Math.sqrt(1-ratio*ratio);
  return [ratio, radius*Math.cos(phase), radius*Math.sin(phase)];
}

function illustrate(view, pen){
  const {line,draw,write,show}=pen;
  const label=(x,y,s,c='ink',size=26)=>write(x,y,s,c,{size});
  const dot=(x,y,c)=>show((t,p)=>'<circle cx="'+x+'" cy="'+y+'" r="'+p*8+'" fill="'+c+'"/>',.16);
  if(view==='overlay'){
    label(53,42,'時間往右　／　合成示意，非實測','dim',25);
    draw([[60,73],[60,252],[660,252]],'ink',.5,{w:2});
    draw([[60,163],[660,163]],'dim',.24,{w:1.5,dash:1});
    // 只演示圖例中的對齊動作。避免讓人把示意曲線反推成天文台的資料。
    for (const i of [0,1]) {
      const trace=Array.from({length:320},(_,k)=>{
        const t=k/319;
        const a=(10+84*t*t)*Math.exp(-Math.max(t-.89,0)*24);
        const wave=a*Math.sin(2*Math.PI*(2.5*t+6*t*t)+.21*i);
        return [60+596*t,163-wave-i*4*Math.sin(59*t)];
      });
      const color=i?'red':'blue';
      draw(trace,color,.95,{w:i?3:4});
      draw([[88,285+43*i],[135,285+43*i]],color,.2);
      label(156,294+43*i,i?'H 站　平移、反相後':'L 站',color,27);
    }
    return;
  }
  if(view==='times'){
    label(95,44,'同一段訊號的抵達時刻','ink',31);
    for(const [i,name,delay,colour] of [[0,'L 站',0,'blue'],[1,'H 站',6.9,'red']]){
      const y=132+i*100,x=212+delay*42;
      draw(line(142,y,660,y,2+i),'dim',.35,{w:2});
      label(54,y+9,name,colour);
      draw([[x,y-25],[x,y+25]],colour,.25);
      label(x-16,y-38,i?'晚 6.9 毫秒':'先到',colour);
    }
    label(120,322,'依圖一圖說重畫時間標記，非波形','dim',23);
    return;
  }
  if (view==='circle'||view==='rotate') {
    const origin=[131,189], axis=425;
    const project=([u,v,w])=>[origin[0]+axis*u+76*w,origin[1]-186*v+42*w];
    const point=p=>project(direction(.69,p*Math.PI*2));
    const arc=Array.from({length:121},(_,i)=>point(i/120));
    draw(line(origin[0],origin[1],635,origin[1]),'ink',.55);
    label(550,232,'兩站軸','dim',24);
    draw([[origin[0],origin[1]],...arc.slice(0,1)],'blue',.42);
    draw([origin,point(.5)],'blue',.42,{dash:1,w:2});
    label(67,140,'傳播方向','blue',24);
    if(view==='rotate'){
      show((t,p)=>{
        const [x,y]=point(p);
        return '<path d="M131 189L'+x+' '+y+'" stroke="#1f5fe0" stroke-width="5"/>'+
          '<path d="M'+arc.slice(0,Math.floor(p*120)+1).map(q=>q.join(' ')).join('L')+'" fill="none" stroke="#e5352b" stroke-width="5"/>'+
          '<circle cx="'+x+'" cy="'+y+'" r="7" fill="#e5352b"/>';
      },4);
    }else draw(arc,'red',.65);
    dot(origin[0]+axis*.69,origin[1],'#17181c');
    label(91,341,'繞一圈，軸上的投影不動。','dim',26);
    return;
  }
  const L=[170,280], H=[530,280];
  draw([L,H],'ink',.6);
  dot(...L,'#1f5fe0');dot(...H,'#e5352b');
  label(130,325,'L 站','blue');label(508,325,'H 站','red');
  label(274,325,'約三千公里','dim',24);
  if(view==='base')return;
  const r=view==='parallel'?1:view==='across'?0:view==='half'?.5:.69;
  const u=Math.sqrt(1-r*r), foot=[L[0]+360*r*r,L[1]-360*r*u];
  // 藍線為波前，法向量 (r,-u)。掃過兩站所需的路程為基線長乘 r。
  const wave=(t,p)=>{
    const cx=L[0]+p*(foot[0]-L[0]);
    const cy=r===0?60+220*p:L[1]+p*(foot[1]-L[1]);
    return '<path d="M'+(cx-u*105)+' '+(cy-r*105)+'l'+(u*540)+' '+(r*540)+'" stroke="#1f5fe0" stroke-width="5" clip-path="url(#waveBox)"/>';
  };
  show(()=>'<defs><clipPath id="waveBox"><rect x="26" y="28" width="660" height="268"/></clipPath></defs>',.01);
  if (r===0){
    show(wave,1.6);
    label(195,92,'一起到，時差是零','blue',30);
    return;
  }
  if (r===1) {
    show(wave,1.7);label(99,91,'波前向右掃過','blue');
    label(99,151,'走完兩站的距離','ink');return;
  }
  draw([L,foot],'red',.7);
  show(wave,1.5);
  draw([foot,H],'blue',.42,{dash:1,w:3});
  const [a,b]=foot,d=17;
  draw([[a-d*r,b+d*u],[a-d*r+d*u,b+d*u+d*r],[a+d*u,b+d*r]],'ink',.25,{w:2.5});
  label(41,48,'波走的距離','red',25);
  label(445,66,'同一片波前','blue',25);
  draw(Array.from({length:25},(_,k)=>{
    const theta=Math.acos(r)*k/24;return [170+72*Math.cos(theta),280-72*Math.sin(theta)];
  }),'ink',.37,{w:2.5});
  label(251,255,'θ','ink',30);
}
