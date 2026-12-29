// 兩根彈簧＝C_ox 與 C_s 串聯。p 型矽、N_A=1e17、d_ox=10 nm、V_fb=0；Q_s(V_s) 用講義的完整解（含堆積、空乏、反轉）
const P1={vg:[],vc:[],push:[],cd:[],sh:[],hf:[],neg:[],ex:[],soft:[],tr:[]};
film(P1,({val,line,draw,write,say,aha,move,during,erase,ask,show,wait,now,yours})=>{
const VT=.0259,UP=.4175/VT,CX=3.45e-7,K0=Math.sqrt(2*1.036e-12*1.602e-19*1e17*VT);
const Q=v=>{const u=v/VT;return Math.sign(v)*K0*Math.sqrt(Math.max(0,Math.exp(-u)+u-1+Math.exp(-2*UP)*(Math.exp(u)-u-1)))},CS=v=>(Q(v+5e-4)-Q(v-5e-4))/1e-3/CX,CD=v=>Math.sqrt(1.036e-12*1.602e-19*1e17/2/Math.max(.02,Math.min(v,.95)))/CX;
const VS=g=>{let a=-.4,b=1.2;for(let i=0;i<34;i++){const c=(a+b)/2;c+Q(c)/CX<g?a=c:b=c}return(a+b)/2};
const K={red:'#e5352b',blue:'#1f5fe0',orange:'#d97700',ink:'#17181c',dim:'#6b6f78'};
const X=160,B=586,S=126,R0=56,ky=v=>B-R0-v*S,hy=g=>B-R0-116-g*S;
const spring=(x1,y1,x2,y2,w,c,wd=22)=>{const n=16,dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L;let d=`M${x1} ${y1}`;for(let i=0;i<=n;i++){const f=.08+.84*i/n,s=i===0||i===n?0:(i%2?wd:-wd);d+=`L${(x1+dx*f+nx*s).toFixed(1)} ${(y1+dy*f+ny*s).toFixed(1)}`}return`<path d="${d}L${x2} ${y2}" fill="none" stroke="${c}" stroke-width="${w.toFixed(1)}" stroke-linejoin="round" stroke-linecap="round"/>`};
const st=t=>{const g0=val('vg',t),sh=val('sh',t),hf=val('hf',t),d=sh*.07*Math.sin(t*(hf?26:6)),push=val('push',t),cd=val('cd',t);let v=VS(hf?g0:g0+d);if(hf)v+=d/(1+CD(v));if(cd)v+=val('vc',t)*cd;else v+=val('vc',t);v+=val('soft',t)+val('ex',t);const c0=val('ex',t)||cd?VS(g0):v;return{g:g0+d,v,cs:hf||push?CD(v):Math.max(.05,CS(c0)),push,cd}};
let NAME=1e9;const tx=(x,y,s,c,z=26,a='start')=>`<text x="${x}" y="${y}" font-size="${z}" fill="${c}" text-anchor="${a}">${s.replace(/_(\w+)/g,`<tspan dy="6" font-size="${z*.68}">$1</tspan><tspan dy="-6">\u200b</tspan>`)}</text>`;
const rig=(t,p)=>{const s=st(t),h=hy(s.g),k=ky(s.v),soft=val('soft',t),neg=val('neg',t);let o=`<g opacity="${p}"><path d="M96 ${B}H224" stroke="${K.ink}" stroke-width="6" stroke-linecap="round"/>`;for(let i=0;i<8;i++)o+=`<path d="M${100+i*16} ${B+14}l12 -12" stroke="${K.ink}" stroke-width="2.5"/>`;
 const wb=soft?1.4:2+Math.min(12,s.cs*5.4);o+=spring(X,B,X,k,wb,K.blue,soft?15:22)+spring(X,k,X,h,neg?5:7.4,neg?K.red:K.orange);
 if(s.cd){o+=spring(X,k,330,Math.min(k-20,470-val('vc',t)*70),3.4,K.red,14);const y=Math.min(k-20,470-val('vc',t)*70);o+=`<circle cx="330" cy="${y}" r="9" fill="${K.red}"/>`+tx(346,y+8,'V_D',K.red)}
 if(s.push&&val('vc',t)>.01){o+=`<path d="M236 ${k}H184m14 -10l-14 10l14 10" fill="none" stroke="${K.red}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`+tx(244,k+8,'推上去 V_c',K.red,24)}
 if(val('tr',t))for(let i=0;i<4;i++)o+=`<circle cx="${X-27+i*18}" cy="${(k+h)/2}" r="7.5" fill="${K.blue}"/>`;
 o+=`<circle cx="${X}" cy="${k}" r="11" fill="${K.ink}"/><path d="M112 ${h}H208" stroke="${K.ink}" stroke-width="13" stroke-linecap="round"/>`;
 if(t>NAME){o+=tx(100,h+8,'V_G',K.ink,28,'end')+tx(126,k+8,'V_s',K.ink,28,'end');if(!s.cd&&!s.push){o+=tx(200,(k+h)/2+8,'氧化層 C_ox',K.orange,24)+tx(200,(k+B)/2+8,'矽 C_s',K.blue,24)}else o+=tx(200,(k+h)/2+4,'C_ox',K.orange,24)+tx(200,(k+B)/2+14,'C_s',K.blue,24)}
 return o+'</g>'};
// 六件事的收集列
const SIX=['m','屏蔽','C–V','SS','V_Dsat','短通道'],GOT=[];let ROW=1e9,ROWEND=1e9;
const row=(t,p)=>t>ROWEND?'':SIX.map((s,i)=>{const on=GOT[i]&&t>GOT[i],x=[342,402,474,546,616,712][i];return(on?`<path d="M${x-26} 74H${x+(i>3?38:26)}" stroke="#ffcf33" stroke-width="15" opacity=".95"/>`:'')+tx(x,80,s,on?K.ink:'#9a9da5',24,'middle')}).join('');
const R=430,eq=(y,s,c='ink',o={})=>write(R,y,s,c,{size:30,...o}),got=i=>{GOT[i]=now()};

// ── 開場
say('期末考前，你的筆記上有六件事。');
const six=[['電場屏蔽：ΔV_s ≈ 0',90,150],['C–V 曲線：掉下去，又回來',420,130],['m = 1 + C_s/C_{ox}',150,250],['SS ≥ 60 mV/dec',470,235],['V_{D(sat)} = (V_G−V_{th})/m',90,350],['通道短，V_{th} 就變低',450,340]].map(([s,x,y])=>write(x,y,s,'ink',{size:29}));wait(.6);
say('六頁講義，六次硬背。',.4);
ask('你覺得，它們之間有關係嗎？',[['沒有吧','記住這個答案。等一下再問你一次。'],['有，但說不出來','說不出來，就還不算懂。我們讓它說得出來。']]);
erase(...six);say('先全部忘掉。看兩根彈簧。',.4);

// ── 1　m
const b1=now();move('vg',.72,.01);const rg=show(rig,1);
say('上下串在一起。你只能拉最上面的把手。',.5);
ask('用力一拉，哪一根伸長比較多？',[['軟的那根','對。兩根受的力一樣，軟的就伸得長。'],['硬的那根','兩根串在一起，受的力一樣。同樣的力，軟的才伸得長。']]);
during(()=>say('看中間那個黑色的結。它只跟著走了一部分。',.8),()=>move('vg',1.25,3));
NAME=now();say('現在把名字寫上去。把手是 V_G，結是表面電位 V_s。',.6);
say('電容就是彈簧。力是電荷，伸長是電壓。電容越大，彈簧越硬。',.9);
const a0=eq(150,'Q = C · V','dim',{size:28});
yours('分壓','把手多拉 ΔV_G，結多升 ΔV_s。兩根受力相等，寫成式子。',['下面那根伸長 ΔV_s，上面那根伸長 ΔV_G − ΔV_s。','力等於硬度乘伸長。上面的力，等於下面的力。'],{back:b1});
const a1=eq(215,'C_{ox}(ΔV_G − ΔV_s) = C_s ΔV_s','ink',{size:28});wait(1);
yours('m','想讓結升一格，把手要拉幾格？解出 ΔV_G/ΔV_s。',['把有 ΔV_s 的項搬到同一邊。','C_{ox} ΔV_G = (C_{ox} + C_s) ΔV_s'],{back:b1});
const a2=eq(280,'ΔV_G / ΔV_s = 1 + C_s/C_{ox}','red',{size:30});wait(.8);
aha('m，就是把手要多拉幾倍');
ROW=now();show(row,.6);got(0);say('收下第一件。剩下五件，用同一張圖收。',.5);erase(a0,a1,a2);

// ── 2　屏蔽
const b2=now();say('繼續拉。過了臨界，電子指數般湧進來。',.4);
ask('下面那根彈簧，會變硬還是變軟？',[['變硬','對。電壓只多一點點，就塞進一大堆電荷。這就是硬。'],['變軟','硬度是 ΔQ/ΔV。電壓只多一點點，就塞進一大堆電荷，所以是變硬。']]);
during(()=>say('盯著中間的結。',2.4),()=>move('vg',2.4,4.6));
say('它不動了。手還在拉，伸長的全是上面那根。',.8);
yours('屏蔽','用 m 的式子說明：結為什麼停住？',['ΔV_s = ΔV_G/m。C_s 變得很大時，m 會怎樣？'],{back:b2});
const c1=eq(150,'C_s 很大 → m 很大','ink',{size:28}),c2=eq(205,'ΔV_s = ΔV_G / m → 0','red',{size:30});wait(.8);
got(1);aha('屏蔽，是下面變成鋼條');erase(c1,c2);

// ── 3　C–V
const b3=now();during(()=>say('換個玩法。不用力拉，只輕輕抖動把手。',.4),()=>move('vg',-.55,2.2));
move('sh',1,.3);say('你的手感覺到的硬度，就是儀器量到的電容 C。',.8);move('sh',0,.3);
const px=g=>470+(g+.55)/2.95*290,py=c=>548-c*190,g0=-.55,pts=hf=>Array.from({length:141},(_,i)=>{const g=g0+i*2.95/140,v=VS(g),c=hf&&v>.6?Math.min(CS(v),CD(v)):CS(v);return[px(g),py(c/(1+c))]});
const ax=draw([[462,330],[462,548],[770,548]],'ink',.8),l1=write(452,346,'C','ink',{an:'end',size:26}),l2=write(772,580,'V_G','ink',{an:'end',size:26}),l3=draw(line(462,py(1),770,py(1),2),'dim',.5,{w:2,dash:1}),l4=write(770,py(1)-10,'C_{ox}','dim',{an:'end',size:22});
say('最左邊是堆積。表面擠滿電洞，下面那根是鋼條。你只摸到上面那根。',.5);
ask('往右拉，空乏區越來越寬。下面那根會？',[['越來越軟','對。電荷躲得越深，C_s = ε_s/W_D 越小，彈簧越軟。'],['越來越硬','電荷躲得越深，C_s = ε_s/W_D 越小。越小就是越軟。']]);
const LF=pts(0),HF=pts(1);
const T0=now();const tr=show((t,p)=>{const g=val('vg',t),s=t<MARK?LF:LF,n=s.filter(q=>q[0]<=px(t<MARK?g:2.4)+.01);if(!n.length)return'';const e=n.at(-1);return`<path d="M${n.map(q=>q[0].toFixed(1)+' '+q[1].toFixed(1)).join('L')}" fill="none" stroke="${K.blue}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`+(t<MARK?`<circle cx="${e[0]}" cy="${e[1]}" r="8" fill="${K.ink}"/>`:'')},.1);let MARK=1e9;
during(()=>say('手感變軟，曲線往下掉。',2.6),()=>move('vg',1.25,5));
during(()=>say('電子來了，下面又變鋼條。曲線回到 C_{ox}。',1.4),()=>move('vg',2.4,4));MARK=now();
const lf=write(764,py(1)+50,'慢慢抖','blue',{an:'end',size:24});
move('hf',1,.01);during(()=>say('現在抖得很快，快到電子來不及生出來。',.8),()=>{move('sh',1,.3);wait(3);move('sh',0,.3)});
ask('這時候，你摸到的下面那根，是硬是軟？',[['軟的','對。鋼條是電子做的。電子沒跟上，只剩空乏區那根軟的。'],['還是鋼條','鋼條是電子做的。電子來不及跟上，就只剩空乏區那根軟的。']]);
const hi=HF.findIndex((q,i)=>LF[i][1]<q[1]-1.5),h1=draw(HF.slice(Math.max(0,hi-1)).filter((_,i)=>i%3===0),'red',1.4),h2=write(764,py(.34)+2,'快快抖','red',{an:'end',size:24});wait(.8);
got(2);aha('C–V 曲線，是你摸到的硬度');erase(ax,l1,l2,l3,l4,tr,lf,h1,h2);move('hf',0,.01);

// ── 4　SS
const b4=now();during(()=>say('回到臨界以下。這時的電流很小，只看結升得多高。',.6),()=>move('vg',1.0,2));
say('結每升 60 mV，翻得過去的電子就多 10 倍。這是室溫決定的。',.9);
yours('SS','電流要多 10 倍，把手得拉多少？',['結要升 60 mV。把手要多拉幾倍？'],{back:b4});
const d1=eq(150,'SS = 60 mV × m','red',{size:34}),d2=eq(205,'= 60 (1 + C_s/C_{ox})','ink',{size:28});wait(.8);
ask('想讓 SS 更小，要怎麼做？',[['氧化層做薄','對。上面那根變硬，手的力氣才傳得到結。'],['矽摻雜加濃','反了。摻濃以後空乏區變窄，下面那根變硬，結更難動。'],['兩個都可以','只有一個。摻濃會讓空乏區變窄，下面變硬，結更難動。要做薄的是氧化層。']]);
got(3);aha('60 是溫度給的，m 是你多付的');erase(d1,d2);

// ── 5　V_D(sat)
const b5=now();during(()=>say('回到強反轉。這次把手固定，汲極從旁邊把結往上推。',.6),()=>move('vg',2.1,2));
move('push',1,.01);during(()=>say('結被推高 V_c。看兩根彈簧，各自怎麼變。',1.2),()=>move('vc',.4,3.4));
say('上面鬆了，少掉 C_{ox}V_c。下面更緊，多出 C_sV_c。',.9);
say('上面的力，扣掉空乏區那根的力，剩下的就是電子。',.9);
yours('去偏壓','所以電子總共少了多少？',['上面少一份，下面又多搶一份。兩份加起來。','(C_{ox} + C_s)V_c。把 C_{ox} 提出來，會看到誰？'],{back:b5});
const f1=eq(150,'少掉 (C_{ox} + C_s)V_c','blue',{size:29}),f2=eq(205,'= C_{ox} · mV_c','blue',{size:31});wait(1);
say('又是 m。原本的電子有 C_{ox}(V_G − V_{th})。',.6);
yours('V_{D(sat)}','推到電子剛好一個不剩。這時的 V_c 是多少？',['少掉的，等於原本全部的。','C_{ox} · mV_c = C_{ox}(V_G − V_{th})'],{back:b5});
const f3=eq(280,'V_{D(sat)} = (V_G − V_{th})/m','red',{size:31});during(()=>wait(2.6),()=>move('vc',.62,2.4));
got(4);aha('同一個 m，換一隻手來推');erase(f1,f2,f3);

// ── 6　短通道
const b6=now();move('vc',0,1);move('push',0,.01);move('vg',1.0,1.4);
say('最後一件。這件請你自己來。',.5);
move('cd',.3,.01);say('通道做短，汲極靠得很近。它也有一根彈簧，勾住了那個結。',.9);
ask('V_D 一拉高，會發生什麼事？',[['結被拉高，V_{th} 變低','對。把手還沒出力，結已經升了一段。所以更早打開。'],['結被拉高，V_{th} 變高','結已經先升了一段，把手可以少拉。所以 V_{th} 是變低。'],['沒有影響','彈簧勾著呢。V_D 往上，結也會被帶上去。']]);
during(()=>say('把手沒動，結自己升上來了。',1.6),()=>move('vc',.7,3));
yours('DIBL','結升了多少？把手不動，只有 V_D 在拉。',['結上面連著三根彈簧。V_D 的力，要同時拉動另外兩根。','C_d(V_D − ΔV_s) = (C_{ox} + C_s)ΔV_s'],{back:b6});
const g1=eq(205,'ΔV_s = C_d V_D / (C_{ox}+C_s+C_d)','red',{size:27});wait(1);
say('這就是講義上的 DIBL 公式。你剛剛自己推出來的。',.8);
got(5);aha('汲極，是第二隻拉結的手');
say('六件事，收齊了。',1.4);erase(g1);

// ── 7　沒學過的
const b7=now();move('vc',0,.8);move('cd',0,.01);
say('接下來三題，考的不是你記得什麼。',.5);
say('第一題。你是工程師，想讓 SS 回到 60。',.4);
ask('下面那根彈簧，你想對它做什麼？',[['剪掉它','對。把矽做到很薄，下面幾乎沒有東西拉住結。這就是 FinFET 和 GAA 的想法。'],['換成鋼條','換成鋼條，結就被釘死了。你要的是相反：讓它幾乎不出力。這就是 FinFET 的想法。']]);
during(()=>say('沒有人拉住它，結就完全跟著手走。m 回到 1。',1.2),()=>{move('soft',.12,1.6)});move('soft',0,.8);
say('第二題。SS 能不能比 60 還小？那 m 要小於 1。',.6);
yours('負電容','m = 1 + C_s/C_{ox} < 1。誰必須變成什麼樣子？',['C_s 是正的，1 也動不了。剩下誰？','C_{ox} 那一根，得是負的。'],{back:b7});
const h3=eq(150,'C_{ox} < 0','red',{size:40});move('neg',1,.01);wait(.8);
during(()=>say('一根你往上拉，它反而幫你推的彈簧。聽起來很荒謬。',.9),()=>{during(()=>move('vg',1.2,2.4),()=>move('ex',.18,2.4))});
say('2008 年，Salahuddin 和 Datta 提出，用鐵電材料來做。',.8);
say('它叫負電容，講義也提過。怎麼穩定做進元件，還在研究。',.9);
aha('兩根彈簧，推到研究前沿');erase(h3);move('neg',0,.01);move('ex',0,.5);
say('第三題。在氧化層中間，關進一些電子，不讓它們走。',.3);move('tr',1,.01);wait(.8);
ask('要打開這顆電晶體，把手得拉得更多，還是更少？',[['更多','對。V_{th} 變高了。關了電子是 0，沒關是 1。這就是快閃記憶體。'],['更少','被關住的負電，先抵掉一部分你的力。所以要拉更多，V_{th} 變高。這就是快閃記憶體。']]);
move('tr',0,.01);say('這三題，沒有一題需要背。',1);

// ── 8　講給別人聽
move('vg',1.25,1);ROWEND=now();P1.jump=now();
say('現在，假裝對面坐著一個沒學過的大一新生。',.6);
say('你只准用這兩根彈簧。先說出聲，再對答案。',.6);
const Y=i=>132+i*62,W=[],me=(i,s,c='ink')=>{W.push(write(R-42,Y(i),s,c,{size:25}));wait(1.4)};
yours('m','m 是什麼？',['把手和結，誰走得多？'],{back:b1,test:1});me(0,'m：結升一格，把手要拉幾格');
yours('電場屏蔽','為什麼強反轉以後，V_s 停住了？',['下面那根變成什麼？'],{back:b2,test:1});me(1,'屏蔽：電子讓下面變鋼條');
yours('C–V','高頻和低頻的 C–V，為什麼右邊不一樣？',['鋼條是誰做的？抖太快時，它在嗎？'],{back:b3,test:1});me(2,'C–V：抖太快，摸不到鋼條');
yours('SS','為什麼一般電晶體的 SS 不會小於 60？',['60 是結的事，m 是把手的事。m 最小是多少？'],{back:b4,test:1});me(3,'SS：結要 60，把手只會更多');
yours('V_{D(sat)}','V_{D(sat)} 的分母，為什麼有 m？',['結被推高時，上面和下面各發生什麼事？'],{back:b5,test:1});me(4,'V_{D(sat)}：上面鬆，下面又搶');
yours('短通道','通道變短，V_{th} 為什麼會降？',['誰也勾住了那個結？'],{back:b6,test:1});me(5,'短通道：汲極也在拉那個結');
wait(1);ask('再問一次：這六件事，有關係嗎？',[['有，我說得出來','那就是你的了。忘了公式，也推得回來。'],['還差一點','沒關係。結尾會告訴你，要回去看哪一段。']]);
erase(...W);say('以後遇到沒看過的東西，先問三個問題。',.5);
write(R-20,190,'誰和誰串在一起？','ink',{size:33});wait(.8);write(R-20,270,'誰比較軟？','ink',{size:33});wait(.8);write(R-20,350,'推到極端，會怎樣？','red',{size:33});wait(1.2);
say('大師不是背得比較多。他手上的圖，比較少，也比較好用。',3);
});
