// 不用投影式：把很遠的點源放到不同方位，以實際路徑長差交叉檢查平面波極限。
() => {
  const samples=Array.from({length:36},(_,i)=>direction(.69,i*Math.PI/18));
  const radius=1e9;
  const delay=([a,b,c])=>(Math.hypot(radius*a+3000,radius*b,radius*c)-radius)/300;
  return {
    '單位方向':Math.max(...samples.map(v=>Math.abs(Math.hypot(...v)-1))),
    '各方位延遲與 6.9 毫秒':Math.max(...samples.map(v=>Math.abs(delay(v)/6.9-1))),
    '旋轉真的換了方向':Math.hypot(...samples[0].map((v,i)=>v-samples[18][i]))>1?0:1,
    '到站順序反轉':Math.abs(delay(direction(-.69,0))/-6.9-1),
    '板書的時差上限':FILM.EL.some(e=>e.s==='3000 ÷ 300 = 10 毫秒')?Math.abs(delay(direction(1,0))/10-1):1
  };
}
