// 在網格搜尋與投影公式之間交叉核對，同時檢查實際板書和隔天題的可行域。
() => {
  const range=Array.from({length:401},(_,i)=>i/100);
  const minBy=(xs,f)=>xs.reduce((best,x)=>f(x)<f(best)?x:best);
  const g=minBy(range,loss);
  const constrained=minBy(range.filter(v=>v<=.8),v=>(3*v-2)**2+(v-4)**2);
  const board=FILM.EL.map(e=>e.s);
  return {
    '垂足與格點最小值':Math.abs(g-(4+2*3)/(1+4)),
    '配平方曲線':Math.max(...range.map(k=>Math.abs(loss(k)/(5*(k-2)**2+5)-1))),
    '圖上的最低點':board.includes('S = 5(g − 2)² + 5')?Math.abs(loss(g)/5-1):1,
    '單次指令上限':Math.abs(constrained/.8-1),
    '最近距離平方':Math.abs(((3*constrained-2)**2+(constrained-4)**2)/10.4-1)
  };
}
