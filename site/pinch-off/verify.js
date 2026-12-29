// 在頁面裡執行，回傳各項相對誤差
()=>{let m=0;const set=(i,v)=>{const k=document.getElementById(i);k.value=v;k.dispatchEvent(new Event('input',{bubbles:true}))};for(const o of[.5,1,2])for(const mm of[1,1.25,1.6])for(const v of[.05,.4,.8,1.5,2.4]){set('o2',o);set('m2',mm);set('v2',v);let s=0;const N=20000;for(let i=0;i<N;i++)s+=Math.max(0,o-mm*(i+.5)*v/N)*v/N;m=Math.max(m,Math.abs(+document.getElementById('f2').dataset.a-s)/s)}
   // 斜率等於汲極端電荷
   let g=0;for(const v of[.1,.4,.7]){const h=1e-4,d=(PHYS.area(v+h,1,1.25)-PHYS.area(v-h,1,1.25))/2/h;g=Math.max(g,Math.abs(d-(1-1.25*v))/(1-1.25*v))}
   let c=0;for(const x of[0,.3,.6,.9]){let s=0;const N=4000,V=t=>.8*(1-PHYS.q(t));const E=(V(x+1e-5)-V(Math.max(0,x-1e-5)))/(x?2e-5:1e-5);c=Math.max(c,Math.abs(PHYS.q(x)*E/.4-1))}
   return{'圖上面積對數值積分':m,'斜率等於汲極端電荷':g,'電流連續':c}}
