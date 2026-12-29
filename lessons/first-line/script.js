// 數值：d_ox=10 nm、N_A=1e17、V_fb=0。180 px = 1 V
film({vs:[],vc:[],el:[],hi:[]},({val,line,box,draw,write,say,aha,move,during,erase,ask,show,wait,now})=>{
const PH=.835,Vd=v=>Math.sqrt(2*1.036e-12*1.602e-19*1e17*Math.max(0,v))/3.45e-7,S=180,B=568,XG=150,XO=186,XS=246,XE=476;
const st=t=>{const vs=val('vs',t),vc=val('vc',t),ion=Vd(vs+vc),el=Math.max(0,val('el',t)-vc-(ion-Vd(vs)));return{vs,vc,ion,el,phi:vs+vc,W:162*Math.sqrt((vs+vc)/PH)}};
const K={red:'#e5352b',blue:'#1f5fe0',sky:'#a9c4fb',orange:'#ffa62b',ink:'#17181c',dim:'#6b6f78'};
// 結構圖
const device=(t,p)=>{const s=st(t);let h='';const n=Math.round((s.ion+s.el)*6*p);for(let i=0;i<Math.min(n,8);i++)h+=`<text x="${160+(i%2)*16}" y="${114+Math.floor(i/2)*13}" text-anchor="middle" font-size="20" fill="${K.red}">+</text>`;
 for(let i=0;i<10;i++)for(let j=0;j<2;j++){const x=XS+17+i*22+(j?9:0);if(x<XS+s.W)h+=`<circle cx="${x}" cy="${113+j*24}" r="8" fill="${K.sky}" opacity="${p}"/><path d="M${x-4} ${113+j*24}h8" stroke="${K.ink}" stroke-width="2.4" opacity="${p}"/>`}
 const m=s.el*10;for(let i=0;i<8;i++){const o=Math.max(0,Math.min(1,m-i));if(o)h+=`<circle cx="${XS+7+(i%2)*2}" cy="${101+i*6.6}" r="5" fill="${K.blue}" opacity="${o}"/>`}return h};
// 帳單
const bill=(t,p)=>{const s=st(t);let y=B,h='';const seg=(v,c,l,lc='#fff')=>{if(v<.004)return;const k=v*S*p;y-=k;h+=`<rect x="72" y="${y}" width="58" height="${k}" fill="${c}"/>`;if(k>24)h+=l(y+k/2+8,lc)};
 const tx=(a,b)=>(yy,c)=>`<text x="101" y="${yy}" text-anchor="middle" font-size="24" fill="${c}">${a}${b?`<tspan dy="6" font-size="16">${b}</tspan>`:''}</text>`;
 const named=t>=(NAME||1e9);seg(s.vs,K.red,tx(named?'2V':'V',named?'p':'s'));seg(s.vc,K.orange,tx('V','c'),K.ink);if(s.el<.004&&!named)seg(s.ion,K.sky,tx('V','ox'),K.ink);else{seg(s.ion,K.sky,tx('離子'),K.ink);seg(s.el,K.blue,tx('電子'))}
 return h+`<rect x="72" y="${y}" width="58" height="${B-y}" fill="none" stroke="${K.ink}" stroke-width="4"/>`};
// 電位圖
const pot=(t,p)=>{const s=st(t),top=B-(s.phi+s.ion+s.el)*S,y1=B-s.phi*S,pt=[];for(let i=0;i<=80;i++){const x=XG+(XE-XG)*i/80;if(x>XG+(XE-XG)*p)break;const u=1-(x-XS)/Math.max(1,s.W);pt.push([x,x<XO?top:x<XS?top+(y1-top)*(x-XO)/(XS-XO):u>0?B-s.phi*S*u*u:B])}
 return `<path d="M130 ${top}H${XG}M130 ${y1}H${XS}" stroke="${K.dim}" stroke-width="2" stroke-dasharray="3 6" opacity="${p}"/><path d="M${pt.map(a=>a.map(v=>v.toFixed(1)).join(' ')).join('L')}" fill="none" stroke="${K.ink}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>`};
let NAME=0;const R=498,eq=(y,s,c='ink',o={})=>write(R,y,s,c,{size:30,...o});

say('考卷給你一張白紙：推導 V_{th}。');
const ans=write(425,290,'V_{th} = V_{fb} + 2V_p + √2ε_s q N_A(2V_p) / C_{ox}','dim',{size:34,an:'middle',ol:1});
say('答案長這樣。可是第一行，要寫什麼？',.3);
ask('你現在會先寫什麼？',[['直接默寫這串','少記一項，後面就全錯，而且你不會發現。'],['先畫圖','好習慣。但畫完之後，式子的第一行還是要寫。'],['腦袋空白','沒關係。空白的時候，去找一件「一定不會錯」的事。']]);
erase(ans);say('擦掉。假裝世界上還沒有人推導過。',.2);

draw(box(XG,96,XO-XG,60,1),'ink',.5);draw(box(XO,96,XS-XO,60,3),'ink',.5);draw(box(XS,96,XE-XS,60,5),'ink',.6);
write(150,84,'閘極','ink',{an:'middle',size:24});write(216,84,'氧化層','ink',{an:'middle',size:24});write(372,84,'p 型矽','ink',{an:'middle',size:24});
say('你手上只有一顆 MOS，和一個電壓 V_G。');
say('電壓不會憑空消失。你加了多少，路上就花掉多少。',.4);
const q1=eq(134,'電壓，花到哪了？','red',{size:34});
say('這就是第一行。它不是公式，是一個問題。',.4);
show(device,.5);move('vs',.5,1.4);
const plot=show(pot,2);say('從閘極走到矽的深處，電位一路降到零。');
const bl=show(bill,1.2);say('把每一段花掉的，疊成一張帳單。',.2);
say('氧化層花掉 V_{ox}，矽花掉 V_s。沒有第三個地方了。',.2);
const e1=eq(190,'V_G = V_{ox} + V_s','ink',{size:36});
aha('第一行：電壓花到哪了');

say('第二行也不用背。問：臨界，是哪一刻？');
ask('那一刻，哪一筆是你已經知道的？',[['V_s','對，就是上一段那面鏡子。'],['V_{ox}','它要靠電荷才算得出來。另一筆，你在上一段就知道了。']]);
during(()=>say('能帶彎到 2V_p，表面的電子，濃度追上原來的電洞。'),()=>move('vs',PH,1.8));
const e2=eq(244,'V_s = 2V_p','red');
say('帳單只剩一格不知道：V_{ox}。');
say('氧化層是電容。它的電壓，等於電荷除以 C_{ox}。');
const e3=eq(294,'V_{ox} = |Q_s| / C_{ox}');
ask('臨界那一刻，矽裡的負電荷主要是誰？',[['反轉層的電子','濃度是追上了，但只有表面薄薄一層。算總量，不到 2%。'],['空乏區的離子','對。電子濃度雖然追上了，卻只有薄薄一層，總量不到 2%。']]);
say('所以，只要數離子。每單位體積 N_A 個，排了 W_D 這麼深。');
const e4=eq(344,'|Q_s| = qN_A W_D');
say('又冒出一個 W_D。先別翻書，看圖。',.2);

erase(plot);const W=162,x0=XS,x1=XS+W;
const c1=draw([...line(x0,206,x1,206,1),...line(x1,206,x1,254,2),...line(x1,254,x0,254,3),...line(x0,254,x0,206,4)],'ink',.9),c2=write(x0+W/2,240,'−qN_A','ink',{an:'middle',size:28}),c3=write(x1,284,'W_D','ink',{an:'middle',size:26});
say('離子排得很均勻，所以電荷是一塊長方形。');
const t1=draw([...line(x0,540,x0,350,2),...line(x0,350,x1,540,3),...line(x1,540,x0,540,1)],'ink',1.1),t2=write(x0-8,340,'qN_A W_D/ε_s','ink',{size:26}),t3=write(x1,570,'W_D','ink',{an:'middle',size:26});
say('一路往表面累加，電場就是一個三角形。',.2);
const t4=show((t,p)=>{let d='';for(let i=0;i<16*p;i++){const x=x0+6+i*10;d+=`M${x} 537V${540-190*(1-(x-x0)/W)+6}`}return`<path d="${d||'M0 0'}" stroke="${K.red}" stroke-width="6" opacity=".5"/>`},1);
const t5=write(x0+12,506,'V_s','ink',{size:34});
say('電場的面積，就是電壓。這塊面積，正好是 V_s。',.3);
const e5=eq(394,'V_s = ½ · W_D · qN_A W_D/ε_s','red',{size:26});
say('底和高都跟著 W_D 變，所以面積是 W_D 的平方。',.3);
aha('根號，是因為三角形');
say('反過來解出 W_D，再乘上 qN_A，就是全部的離子。',.2);
const e6=eq(450,'|Q_s| = √2ε_s q N_A(2V_p)','blue',{size:27,ol:1});wait(2.4);

erase(q1,e1,e2,e3,e4,e5,e6,c1,c2,c3,t1,t2,t3,t4,t5);show(pot,.8);
NAME=now();say('全部放回第一行。');
const r0=eq(140,'V_{th} =','ink',{size:36}),r1=eq(200,'　2V_p','red',{size:34}),n1=write(R+30,234,'把能帶彎到底','dim',{size:25}),r2=eq(300,'+ √2ε_s q N_A(2V_p) / C_{ox}','blue',{size:28,ol:1}),n2=write(R+30,334,'養空乏區的離子','dim',{size:25});
say('還差一筆。真實的 MOS，不加電壓時能帶就已經彎了。');
say('得先付 V_{fb} 把它拉平，才輪到後面這兩筆。');
const r3=eq(400,'+ V_{fb}','green',{size:34}),n3=write(R+30,434,'先拉平（圖裡當作 0）','dim',{size:25});
say('和開頭那一長串，一模一樣。而你剛剛，沒有背任何東西。',.8);
aha('V_{th} 不是公式，是收據');

erase(r0,r1,n1,r2,n2,r3,n3);
say('但是，這還沒完。',.2);
say('V_G 繼續加大。彎能帶、養離子，兩筆都付清了。多的給誰？',.2);
during(()=>say('全部給電子。',.6),()=>move('el',.8,2.2));
const q2=eq(150,'|Q_n| = C_{ox}(V_G − V_{th})','blue',{size:28});
aha('電子拿到的，是付完帳剩下的錢');
say('現在走進 MOSFET。汲極加電壓，通道裡就多了 V_c(x)。',.3);
say('帳單多一筆 V_c。但 V_G 沒有變，總預算是固定的。',.3);
ask('V_c 一直加，會被擠掉的是誰？',[['離子','離子反而更花錢：空乏區被拉得更寬了。被擠掉的是另一個。'],['電子','對。因為它拿的，是剩下的錢。']]);
during(()=>say('看左邊的帳單。V_c 往上推，電子越來越少。',.4),()=>move('vc',.33,3));
const q3=eq(206,'|Q_n| = C_{ox}(V_G−V_{th}−mV_c)','blue',{size:26});
say('離子那筆也偷偷跟著漲，所以 V_c 前面要乘 m，比 1 大一點。',.4);
during(()=>say('再加，再加……',1),()=>move('vc',.641,2.8));
aha('夾止，就是錢花光了');
say('那一刻的 V_c，就是飽和電壓。把剩下的錢設成零：',.2);
const q4=write(R,300,'V_G−V_{th}−mV_{D(sat)} = 0','ink',{size:27});wait(.5);
write(R,372,'V_{D(sat)} = (V_G−V_{th})/m','red',{size:30});wait(.6);
say('又一個公式。你還是沒有背。',.8);
say('臨界電壓、通道電荷、去偏壓、夾止、飽和電壓。',.6);
say('你以為是五個主題。其實，是同一張帳單。',2);
});
