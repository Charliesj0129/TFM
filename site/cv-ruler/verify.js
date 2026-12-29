// 在頁面裡執行，回傳各項相對誤差
()=>{const p=PHYS,out={},mx=(k,v)=>out[k]=Math.max(out[k]||0,Math.abs(v));
const set=(i,v)=>{const k=document.getElementById(i);k.value=v;k.dispatchEvent(new Event('input',{bubbles:true}))};
// 屏蔽比例等於 C/Cox：對精確解做數值微分，與圖上的值比
for(const v of[-.4,.5,1,1.32,2,3]){set('v2',v);const h=1e-4,du=(p.inv(v+h)-p.inv(v-h))*p.VT/2/h;mx('屏蔽比例等於 C/Cox',(1-du)/(+document.getElementById('f2').dataset.c)-1)}
// Cs=εs/平均深度：積分泊松方程式得到 ρ(x)，再求電荷增量的重心
const prof=us=>{const X=[0],U=[us];let x=0,u=us;while(Math.abs(u)>1e-4&&X.length<2e5){const f=v=>-Math.SQRT2/p.LD*p.F(v)*Math.sign(us)*1e-7,h=Math.min(.02,.01/Math.abs(f(u))),a=f(u),b=f(u+a*h/2),c=f(u+b*h/2),d=f(u+c*h);u+=h*(a+2*b+2*c+d)/6;x+=h;X.push(x);U.push(u)}return{X,U}};
const rho=u=>-(1-Math.exp(-u)+p.r*(Math.exp(u)-1));
for(const us of[-3,5,15,2*p.up,2*p.up+3]){const d=1e-3,A=prof(us+d),B=prof(us-d);let j=0,s=0,m=0;const at=x=>{while(j<B.X.length-2&&B.X[j+1]<x)j++;const t=Math.min(1,(x-B.X[j])/(B.X[j+1]-B.X[j]));return rho(B.U[j]+t*(B.U[j+1]-B.U[j]))};let px=0,pd=rho(us+d)-rho(us-d);for(let i=1;i<A.X.length;i++){const x=A.X[i],g=rho(A.U[i])-at(x),h=x-px;s+=(g+pd)/2*h;m+=(g*x+pd*px)/2*h;px=x;pd=g}mx('平均深度對泊松方程式積分',m/s/p.xb(us)-1)}
// 頁面上寫的數字
const near=(k,a,b,tol)=>mx('文中數字：'+k,Math.abs(a-b)<=tol?0:1);
near('Cmin/Cox',p.at(2.5,1).c,.22,.01);near('W 104 nm',p.Wm,104,.5);near('Vth 時屏蔽 37%',p.at(p.Vth,0).c,.37,.005);near('Vth+0.5 時 92%',p.at(p.Vth+.5,0).c,.92,.005);near('Vs 多 0.14 V',(p.inv(p.Vth+1)-2*p.up)*p.VT,.14,.005);
const J=p.q*1e10*p.Wm*1e-7/2e-6;near('J 8 nA',J*1e9,8,.5);near('0.02 V/s',J/p.Cox,.024,.001);near('0.4 Hz',J/p.Cox/2/Math.PI/.01,.4,.05);near('Qox 0.23 V',p.q*5e11/p.Cox,.23,.005);
set('v2',1.32);return out}
