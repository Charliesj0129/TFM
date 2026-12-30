// 窮舉所有可能的第一個失敗位置，驗證最壞情形。
() => {
  function solve(start,end){
    let worst=0;
    for(let first=start+1;first<=end;first++){
      let a=start,b=end,n=0;
      while(b-a>1){
        const mid=Math.floor((a+b)/2);
        if(mid>=first)b=mid;else a=mid;
        n++;
      }
      if(b!==first)return Infinity;
      worst=Math.max(n,worst);
    }
    return worst;
  }
  return {
    '八種邊界':Math.abs(solve(0,8)-3),
    '九種邊界':Math.abs(solve(0,9)-4),
    '十三種邊界':Math.abs(solve(1,14)-4),
    '板書決策樹':FILM.EL.some(e=>e.s==='2 × 2 × 2 = 8')?0:1
  };
}
