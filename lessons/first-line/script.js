// 數值：d_ox=10 nm、N_A=1e17、V_fb=0。180 px = 1 V
const P1={vs:[],vc:[],el:[],sw:[]};
film(P1,({val,line,box,draw,write,say,aha,move,during,erase,ask,show,wait,now,yours})=>{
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
let NAME=0,ACT3=1e9;const R=498,eq=(y,s,c='ink',o={})=>write(R,y,s,c,{size:30,...o});

say('考卷給你一張白紙：推導 V_{th}。');
const ans=write(425,290,'V_{th} = V_{fb} + 2V_p + √2ε_s q N_A(2V_p) / C_{ox}','dim',{size:34,an:'middle',ol:'2εs q NA(2Vp)'});
say('答案長這樣。可是第一行，要寫什麼？',.3);
ask('你現在會先寫什麼？',[['直接默寫這串','少記一項，後面就全錯，而且你不會發現。'],['先畫圖','好習慣。但畫完之後，式子的第一行還是要寫。'],['腦袋空白','沒關係。空白的時候，去找一件「一定不會錯」的事。']]);
erase(ans);say('擦掉。假裝世界上還沒有人推導過。',.2);

// ── 第一行
draw(box(XG,96,XO-XG,60,1),'ink',.5);draw(box(XO,96,XS-XO,60,3),'ink',.5);draw(box(XS,96,XE-XS,60,5),'ink',.6);
write(150,84,'閘極','ink',{an:'middle',size:24});write(216,84,'氧化層','ink',{an:'middle',size:24});write(372,84,'p 型矽','ink',{an:'middle',size:24});
const b1=now();
say('你手上只有一顆 MOS，和一個電壓 V_G。');
say('電壓不會憑空消失。你加了多少，路上就花掉多少。',.6);
const q1=eq(134,'電壓，花到哪了？','red',{size:34});
say('所以第一行之前，先問這個問題。',.4);
show(device,.5);move('vs',.5,1.4);
let plot=show(pot,2.4);say('從閘極走到矽的深處，電位一路降到零。',.4);
show(bill,1.2);say('把每一段花掉的，疊成一張帳單。',.4);
say('氧化層花掉 V_{ox}，矽花掉 V_s。沒有第三個地方了。',.4);
yours('第一行','把這張帳單寫成式子。寫在紙上，再對答案。',['左邊是總共加的電壓，右邊是花掉的每一筆。','V_G 等於兩筆相加，看左邊那條帳單。'],{back:b1});
const e1=eq(190,'V_G = V_{ox} + V_s','ink',{size:36});wait(1);
aha('第一行：電壓花到哪了');

// ── 第二行
const b2=now();
say('接下來問：臨界，是哪一刻？',.3);
ask('那一刻，哪一筆是你已經知道的？',[['V_s','對，就是上一段那面鏡子。'],['V_{ox}','它要靠電荷才算得出來。另一筆，你在上一段就知道了。']]);
during(()=>say('能帶彎到 2V_p，表面的電子，濃度追上原來的電洞。',.4),()=>move('vs',PH,2.4));
const e2=eq(240,'V_s = 2V_p','red');wait(.6);
say('兩筆裡，一筆知道了。只剩 V_{ox}。',.4);

// ── V_ox
const b3=now();
say('氧化層夾在兩片電荷中間，就是一個電容。',.4);
yours('V_{ox}','電容的電壓，和電荷有什麼關係？寫下 V_{ox}。',['電容的定義：C = Q / V。','電壓等於電荷除以電容。這裡的電荷，是矽裡的 |Q_s|。'],{back:b3});
const e3=eq(290,'V_{ox} = |Q_s| / C_{ox}');wait(1);
ask('臨界那一刻，矽裡的負電荷主要是誰？',[['反轉層的電子','濃度是追上了，但只有表面薄薄一層。算總量，不到 2%。'],['空乏區的離子','對。電子濃度雖然追上了，卻只有薄薄一層，總量不到 2%。']]);
const b4=now();
say('所以，只要數離子。每單位體積有 N_A 個，一直排到深度 W_D。',.4);
yours('|Q_s|','每單位面積，總共有多少離子電荷？',['一個離子帶 q，每單位體積 N_A 個。再乘上深度。'],{back:b4});
const e4=eq(340,'|Q_s| = qN_A W_D');wait(1);
say('帳單上只剩一個東西不知道：W_D。',.4);

// ── 為什麼是三角形
const b5=now();erase(plot);
const W=162,x0=XS,x1=XS+W,ly=i=>196+i*15,lx=i=>x0+W*(i+.5)/8;
say('這一段最容易跳過去。我們慢慢走。',.6);
const ln=show((t,p)=>{const sw=val('sw',t);let h='',n=0;for(let i=0;i<8;i++){const q=Math.max(0,Math.min(1,p*8-i));if(!q)continue;const cut=sw>0&&lx(i)<x0+W*sw;if(!cut)n++;h+=`<g opacity="${cut?.22:1}"><path d="M${XO} ${ly(i)}H${XO+(lx(i)-XO)*q}" stroke="${K.red}" stroke-width="3"/><circle cx="${lx(i)}" cy="${ly(i)}" r="7" fill="${K.sky}"/><path d="M${lx(i)-4} ${ly(i)}h8" stroke="${K.ink}" stroke-width="2.2"/></g>`}
 if(sw>0){const x=x0+W*sw;h+=`<path d="M${x} 188V540" stroke="${K.ink}" stroke-width="2.4" stroke-dasharray="6 6"/><text x="${x-10}" y="334" text-anchor="end" font-size="25" fill="${K.red}">剩 ${n} 條</text>`}return h},2.4);
say('閘極的正電，發出電力線。每一條，都要找到一顆離子才停。',.8);
const base=draw(line(x0,540,x1+14,540,1),'ink',.5),lab=write(x1+4,568,'W_D','ink',{an:'middle',size:26});
const tri=show((t,p)=>{const s=val('sw',t);return s>0?`<path d="M${x0} 370L${x0+W*s} ${370+170*s}" stroke="${K.ink}" stroke-width="4.5" stroke-linecap="round"/><path d="M${x0} 540V370" stroke="${K.ink}" stroke-width="4"/>`:''},.1);
say('站在表面，全部的電力線都從你身上穿過，電場最大。',.4);
during(()=>say('往裡走。每經過一顆離子，就少一條。電場跟著變弱。',1.6),()=>move('sw',.98,6));
say('離子排得均勻，所以少得也均勻。這條斜線，就是電場。',.8);
aha('電場，就是還沒停下來的電力線');
move('sw',0,.01);const tf=draw([...line(x0,540,x0,370,2),...line(x0,370,x1,540,3)],'ink',.5);
const pk=write(x0-6,360,'qN_A W_D/ε_s','ink',{size:25});say('最左邊的高度，是全部離子的電荷，除以 ε_s。',.5);

// ── 面積是電壓
const b6=now();
const fill=show((t,p)=>{let d='';for(let i=0;i<16*p;i++){const x=x0+6+i*10;d+=`M${x} 537V${540-170*(1-(x-x0)/W)+6}`}return`<path d="${d||'M0 0'}" stroke="${K.red}" stroke-width="6" opacity=".5"/>`},3);
say('電壓等於電場乘距離。每走一小步，付掉一條細長條。',.5);
const vsl=write(x0+12,512,'V_s','ink',{size:34});
say('全部加起來，就是這塊面積。它正好是 V_s。',.6);
yours('三角形面積','寫出這個三角形的面積。它等於 V_s。',['三角形面積：½ 乘底乘高。','底是 W_D，高是 qN_A W_D/ε_s。'],{back:b6});
const e5=eq(394,'V_s = ½ · W_D · qN_A W_D/ε_s','red',{size:26});wait(1.2);
say('底有一個 W_D，高也有一個 W_D。乘起來，是平方。',.8);
aha('根號，是因為三角形');

// ── 代數，一步都不跳
const b7=now();
yours('W_D','把 W_D 解出來。',['先兩邊乘 2ε_s，再除以 qN_A，讓 W_D 的平方單獨在一邊。','W_D 的平方等於 2ε_s V_s/(qN_A)。最後開根號。'],{back:b7});
const e6=eq(444,'W_D = √2ε_s V_s/(qN_A)','ink',{size:28,ol:'2εs Vs/(qNA)'});wait(1.2);
const b8=now();
say('最後，乘回 qN_A，變成電荷。',.4);
yours('離子電荷','qN_A 乘上這個根號，會變成什麼？',['把 qN_A 搬進根號裡，要先平方。','平方以後，和分母的 qN_A 約掉一個，剩一個 qN_A 在上面。'],{back:b8});
const e7=eq(494,'|Q_s| = √2ε_s qN_A V_s','blue',{size:28,ol:'2εs qNA Vs'});wait(2.4);

// ── 收據
erase(q1,e1,e2,e3,e4,e5,e6,e7,ln,base,lab,tri,tf,pk,fill,vsl);const b9=now();NAME=now();plot=show(pot,.8);
say('全部放回第一行，V_s 換成 2V_p。',.4);
const r0=eq(140,'V_{th} =','ink',{size:36}),r1=eq(200,'　2V_p','red',{size:34}),n1=write(R+30,234,'把能帶彎到底','dim',{size:25}),r2=eq(300,'+ √2ε_s q N_A(2V_p) / C_{ox}','blue',{size:28,ol:'2εs q NA(2Vp)'}),n2=write(R+30,334,'養空乏區的離子','dim',{size:25});wait(.8);
say('還差一筆。真實的 MOS，不加電壓時能帶就已經彎了。',.4);
say('得先付 V_{fb} 把它拉平，才輪到後面這兩筆。',.4);
const r3=eq(400,'+ V_{fb}','green',{size:34}),n3=write(R+30,434,'先拉平（圖裡當作 0）','dim',{size:25});
aha('V_{th} 不是公式，是收據');
ask('先想清楚再選：氧化層做薄一半，哪一筆會變便宜？',[['2V_p 那筆','能帶要彎多少，是矽自己決定的，跟氧化層無關。看哪一筆底下有 C_{ox}。'],['離子那筆','對。離子一樣多，但 C_{ox} 變兩倍，這筆電壓剩一半。'],['兩筆都會','只有一筆。能帶要彎多少，跟氧化層無關。看誰底下有 C_{ox}。']]);
wait(.5);

// ── 第二幕：自己推
erase(r0,r1,n1,r2,n2,r3,n3);
const SCR=now();show((t,p)=>t<ACT3?`<rect x="58" y="46" width="736" height="574" fill="#fff" opacity="${p}"/>`:'',.6);P1.jump=now();
const M=[],my=(i,s,c,o={})=>{M.push(write(170,130+i*78,s,c,{size:36,...o}));wait(.9)},num=i=>M.push(write(105,130+i*78,String(i+1),'dim',{size:32}));
say('白板擦乾淨了。這次換你，從頭推到 V_{th}。',.6);
say('寫不出來沒關係。想到卡住，才會真的記住。',.6);
num(0);yours('1　電壓花到哪','第一行。這次把 V_{fb} 也算進去。',['先問：電壓花到哪了？','三筆：拉平、氧化層、矽。'],{back:b1,test:1});my(0,'V_G = V_{fb} + V_{ox} + V_s','ink');
num(1);yours('2　臨界那一刻','第二行。臨界時，哪一筆已經知道？',['能帶要彎到哪裡，電子才追上原來的電洞？'],{back:b2,test:1});my(1,'V_s = 2V_p','red');
num(2);yours('3　V_{ox}','第三行。剩下那筆，怎麼用電荷表示？',['氧化層是電容。'],{back:b3,test:1});my(2,'V_{ox} = |Q_s| / C_{ox}','ink');
num(3);yours('4　W_D','第四行。離子排到多深？先畫三角形。',['電場是三角形，面積是 V_s。','V_s = ½ · W_D · qN_A W_D/ε_s，解出 W_D。'],{back:b5,test:1});my(3,'W_D = √2ε_s(2V_p)/(qN_A)','ink',{ol:'2εs(2Vp)/(qNA)'});
num(4);yours('5　離子電荷','第五行。從深度變成電荷。',['電荷是 qN_A 乘 W_D。qN_A 進根號要平方。'],{back:b8,test:1});my(4,'|Q_s| = √2ε_s qN_A(2V_p)','blue',{ol:'2εs qNA(2Vp)'});
num(5);yours('6　V_{th}','最後一行。全部放回第一行。',['三筆：V_{fb}、2V_p，還有電荷除以 C_{ox}。'],{back:b9,test:1});my(5,'V_{th} = V_{fb} + 2V_p + √2ε_s qN_A(2V_p) / C_{ox}','ink',{size:32,ol:'2εs qNA(2Vp)'});
say('對照你的紙。哪一行跟我不一樣？先找出來，再往下。',2.5);

// ── 第三幕：同一張帳單，多一筆
erase(...M);ACT3=now();
say('同一張帳單，現在用它推沒看過的東西。',.4);
say('V_G 繼續加大。彎能帶、養離子，兩筆都付清了。',.4);
during(()=>say('多的，全部給電子。',1),()=>move('el',.8,2.6));
const b10=now();
yours('7　通道電荷','多出來的電壓是 V_G − V_{th}。電子電荷 |Q_n| 是多少？',['這筆電壓落在氧化層上。氧化層是電容。','電荷等於電容乘電壓。'],{back:b10,test:1});
const q2=eq(150,'|Q_n| = C_{ox}(V_G − V_{th})','blue',{size:28});wait(.8);
aha('電子拿到的，是付完帳剩下的錢');
say('走進 MOSFET。汲極加電壓，通道裡就多了 V_c(x)。',.5);
say('帳單多一筆 V_c。但 V_G 沒有變，總預算是固定的。',.5);
ask('先在心裡推演：V_c 一直加，誰會被擠掉？',[['離子','離子反而更花錢：空乏區被拉得更寬了。被擠掉的是另一個。'],['電子','對。因為它拿的，是剩下的錢。']]);
during(()=>say('看左邊的帳單。V_c 往上推，電子越來越少。',1),()=>move('vc',.33,4));
const q3=eq(206,'|Q_n| = C_{ox}(V_G−V_{th}−mV_c)','blue',{size:26});
say('離子那筆也跟著漲，所以 V_c 前面要乘 m，比 1 大一點。',.8);
during(()=>say('再加，再加……',2),()=>move('vc',.641,3.6));
aha('夾止，就是錢花光了');
const b11=now();
yours('8　飽和電壓','錢剛好花光的那個 V_c，就是 V_{D(sat)}。把它推出來。',['花光，就是 |Q_n| = 0。','V_G − V_{th} − mV_{D(sat)} = 0，解出 V_{D(sat)}。'],{back:b11,test:1});
eq(300,'V_{D(sat)} = (V_G−V_{th})/m','red',{size:30});wait(1.4);
say('臨界電壓、通道電荷、去偏壓、夾止、飽和電壓。',.8);
say('你以為是五個主題。其實，是同一張帳單。',2.5);
});
