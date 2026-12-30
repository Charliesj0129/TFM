// 兩根彈簧＝C_ox 與 C_s 串聯。p 型矽、N_A=1e17、d_ox=10 nm、V_fb=0；Q_s(V_s) 用講義的完整解（含堆積、空乏、反轉）
const P1={vg:[],vc:[],push:[],cd:[],sh:[],hf:[],neg:[],ex:[],soft:[],tr:[]};
film(P1,({val,line,draw,write,say,aha,move,during,erase,ask,show,wait,now,yours,rest})=>{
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
 if(s.push){const n=Math.round(10-5*Math.min(2,val('vc',t)/.31));for(let i=0;i<n;i++)o+=`<circle cx="${64+(i%5)*15}" cy="${k+34+Math.floor(i/5)*15}" r="5.5" fill="${K.blue}"/>`}
 if(val('tr',t))for(let i=0;i<4;i++)o+=`<circle cx="${X-27+i*18}" cy="${(k+h)/2}" r="7.5" fill="${K.blue}"/>`;
 o+=`<circle cx="${X}" cy="${k}" r="11" fill="${K.ink}"/><path d="M112 ${h}H208" stroke="${K.ink}" stroke-width="13" stroke-linecap="round"/>`;
 if(t>NAME){o+=tx(100,h+8,'V_G',K.ink,28,'end')+tx(126,k+8,'V_s',K.ink,28,'end');if(!s.cd&&!s.push){o+=tx(200,(k+h)/2+8,'氧化層 C_ox',K.orange,24)+tx(200,(k+B)/2+8,'矽 C_s',K.blue,24)}else o+=tx(200,(k+h)/2+4,'C_ox',K.orange,24)+tx(200,(k+B)/2+14,'C_s',K.blue,24)}
 return o+'</g>'};
// 力的帳：上面的力＝空乏區＋電子。單位是小數字例子的「份」
const HIDE=[];const bars=(t,p)=>{const hid=HIDE.some(([a,b])=>t>=a&&t<b);const x=Math.min(2,val('vc',t)/.31),u=14,b=572,top=14-4*x,dep=4+x,el=Math.max(0,10-5*x),f=v=>String(Math.round(v*10)/10);const box=(X,y,h,c)=>h>.5?`<rect x="${X}" y="${y}" width="74" height="${h}" fill="${c}"/>`:'';
 return`<g opacity="${p}">`+box(440,b-top*u,top*u,K.orange)+box(540,b-dep*u,dep*u,'#a9c4fb')+box(540,b-(dep+el)*u,el*u,K.blue)+`<path d="M426 ${b}H630" stroke="${K.ink}" stroke-width="4" stroke-linecap="round"/>`+tx(477,b-top*u-10,'上面 '+f(top),K.orange,24,'middle')+tx(626,b-dep*u/2+8,'空乏區 '+f(dep),K.ink,24)+(el>.2?tx(626,b-(dep+el/2)*u+8,'電子 '+(hid?'？':f(el)),K.blue,24):tx(626,b-dep*u-8,'電子 0',K.red,24))+'</g>'};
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
got(2);aha('C–V 曲線，是你摸到的硬度');rest('一半了。這一段跟得上嗎？',b3);erase(ax,l1,l2,l3,l4,tr,lf,h1,h2);move('hf',0,.01);

// ── 4　SS
const b4=now();during(()=>say('回到臨界以下。這時的電流很小，只看結升得多高。',.6),()=>move('vg',1.0,2));
say('結每升 60 mV，翻得過去的電子就多 10 倍。這是室溫決定的。',.9);
yours('SS','電流要多 10 倍，把手得拉多少？',['結要升 60 mV。把手要多拉幾倍？'],{back:b4});
const d1=eq(150,'SS = 60 mV × m','red',{size:34}),d2=eq(205,'= 60 (1 + C_s/C_{ox})','ink',{size:28});wait(.8);
ask('想讓 SS 更小，要怎麼做？',[['氧化層做薄','對。上面那根變硬，手的力氣才傳得到結。'],['矽摻雜加濃','反了。摻濃以後空乏區變窄，下面那根變硬，結更難動。'],['兩個都可以','只有一個。摻濃會讓空乏區變窄，下面變硬，結更難動。要做薄的是氧化層。']]);
got(3);aha('60 是溫度給的，m 是你多付的');rest('先停一下。前四件，你能用自己的話講嗎？',b4);erase(d1,d2);

// ── 5　V_D(sat)：先算數字，再換符號
const b5=now();P1.half=b5;during(()=>say('下一件比較繞。我們分三小步，先用數字，不用符號。',.8),()=>move('vg',2.1,2));
say('第一步。先看清楚，是誰在往下拉這個結。',.6);
say('剛才的鋼條，其實是一大群電子。把它們和彈簧分開畫。',.6);move('push',1,.01);wait(1.2);
say('所以往下拉的有兩個：空乏區那根彈簧，和這群電子。',1);
const q0=now(),br=show(bars,1);say('上面拉多大力，下面兩個就合起來出多大力。',1);
ask('上面出 14 份力，空乏區出 4 份。電子出幾份？',[['10 份','對。上面的力扣掉空乏區，剩下的都是電子。'],['14 份','14 是下面兩個合起來的。空乏區已經出了 4，剩下 10 才是電子。']]);
HIDE.push([q0,now()]);rest('第一步完成：電子是「剩下的那一份」。跟得上嗎？',b5);
const b5b=now();say('第二步。把手不動，汲極把結往上推 1 格。',.6);
const q2=now();during(()=>say('兩根彈簧，一根變鬆，一根變緊。',1.6),()=>move('vc',.31,3));
const u1=eq(130,'上面硬度 4，鬆 1 格：少 4 份','ink',{size:25});say('上面那根硬度是 4。鬆了 1 格，力就少 4 份。',1);
const u2=eq(175,'空乏區硬度 1，緊 1 格：多 1 份','ink',{size:25});say('空乏區那根硬度是 1。緊了 1 格，力就多 1 份。',1);
ask('那麼，電子少了幾份？',[['5 份','對。上面少給 4，空乏區又多搶 1。'],['4 份','上面少給 4 沒錯，但空乏區同時又多搶了 1。一共少 5。'],['3 份','兩件事都在扣電子，要相加：上面少給 4，空乏區多搶 1。一共少 5。']]);
HIDE.push([q2,now()]);const u3=eq(220,'電子：少 4 + 1 = 5 份','blue',{size:27});wait(.6);
say('只看上面，該扣 4。實際扣了 5，是 4 的 1.25 倍。',1);
ask('這個 1.25，你今天見過嗎？',[['是 m','對。m = 1 + C_s/C_{ox} = 1 + 1/4 = 1.25。'],['沒印象','就是 m。1 + C_s/C_{ox} = 1 + 1/4 = 1.25。']]);
const u4=eq(265,'= 4 × 1.25，也就是 C_{ox} × m','red',{size:27});wait(.8);
rest('第二步完成：推 1 格，電子扣 C_{ox}·m。跟得上嗎？',b5b);
erase(u1,u2,u3,u4);const b5c=now();move('vc',0,1.2);
say('第三步。電子本來有 10 份，每推 1 格扣 5 份。',.6);
ask('推到第幾格，電子剛好扣光？',[['2 格','對。10 ÷ 5 = 2。'],['2.5 格','那是只算上面的：10 ÷ 4。空乏區也在搶，所以更早扣光：10 ÷ 5 = 2 格。']]);
during(()=>say('看著電子，一個一個消失。',2.4),()=>move('vc',.62,5));
aha('電子扣光，就是夾止');
say('現在把數字換成符號，步驟一模一樣。',.6);
const v1=eq(130,'每推 1 格扣：C_{ox} · m','ink',{size:27});wait(.8);
const v2=eq(180,'本來有：C_{ox}(V_G − V_{th})','ink',{size:27});wait(1);
yours('去偏壓','剛才是 10 ÷ 5。現在用上面兩行，寫出要推幾格。',['本來有的，除以每格扣的。','C_{ox}(V_G − V_{th}) ÷ (C_{ox} · m)。C_{ox} 可以約掉。'],{back:b5c});
const v3=eq(245,'V_{D(sat)} = (V_G − V_{th})/m','red',{size:31});wait(1.4);
got(4);aha('同一個 m，換一隻手來推');
rest('第五件收下了。要休息一下，還是再看一次？',b5c);erase(v1,v2,v3,br);

// ── 6　短通道
const b6=now();move('vc',0,1);move('push',0,.01);move('vg',1.0,1.4);
say('最後一件。回到臨界以下，電子很少，先不管它們。',.8);
move('cd',.3,.01);say('通道做短，汲極靠得很近。它也有一根彈簧，勾住了那個結。',1.2);
ask('V_D 一拉高，結會怎麼動？',[['往上','對。彈簧勾著它，會把它帶上去。'],['不動','彈簧勾著它呢。V_D 往上，結會被帶上去一點。']]);
during(()=>say('把手沒動，結自己升上來了。',2),()=>move('vc',.7,4));
ask('所以要打開電晶體，把手可以少拉，還是要多拉？',[['少拉，V_{th} 變低','對。結已經先升了一段，剩下的路變短了。'],['多拉，V_{th} 變高','結已經先升了一段，剩下的路變短。所以把手可以少拉，V_{th} 變低。']]);
rest('短通道讓 V_{th} 變低的原因，就是這個。跟得上嗎？',b6);
const b6b=now();say('再來算升多少。一樣先用小數字。',.6);
const w0=eq(130,'C_{ox} = 4，C_s = 1，C_d = 1','dim',{size:26});wait(.8);
say('汲極那頭往上拉 6 格。假設結升了 1 格，看力平不平衡。',1);
const w1=eq(185,'汲極那根伸長 6 − 1 = 5，出力 5','red',{size:25});wait(1.2);
const w2=eq(230,'另外兩根升 1 格，出力 4 + 1 = 5','ink',{size:23});wait(1.4);
say('兩邊都是 5，剛好平衡。所以結就停在升 1 格的地方。',1.2);
say('換成符號，就是同一句話：汲極的力，等於另外兩根的力。',.8);
const w3=eq(295,'C_d(V_D − ΔV_s) = (C_{ox} + C_s)ΔV_s','ink',{size:26});wait(1.4);
yours('DIBL','把 ΔV_s 解出來。',['左邊乘開，把有 ΔV_s 的都搬到右邊。','C_dV_D = (C_{ox} + C_s + C_d)ΔV_s'],{back:b6b});
const w4=eq(355,'ΔV_s = C_dV_D / (C_{ox}+C_s+C_d)','red',{size:27});wait(1);
say('代回小數字檢查：1 × 6 ÷ (4 + 1 + 1) = 1。對了。',1.2);
say('這就是講義上的 DIBL 公式。',.6);
got(5);aha('汲極，是第二隻拉結的手');
rest('六件事收齊了。喘口氣，再看三題新的。',b6b);erase(w0,w1,w2,w3,w4);

// ── 7　沒學過的
const b7=now();move('vc',0,.8);move('cd',0,.01);
say('接下來三題是延伸，考試不一定會考。用同一張圖想就好。',.8);
say('第一題。SS = 60 × m。你想讓 SS 降到 60。',.8);
ask('m 要變成多少？',[['1','對。m = 1 + C_s/C_{ox}，所以 C_s 要接近 0。'],['0','m = 1 + C_s/C_{ox}，最小就是 1。要到 1，C_s 得接近 0。']]);
ask('C_s 接近 0，等於對下面那根彈簧做什麼？',[['剪掉它','對。把矽做到很薄，下面幾乎沒有東西拉住結。'],['換成鋼條','鋼條是 C_s 很大，正好相反。C_s 接近 0，是把它剪掉。']]);
during(()=>say('沒有人拉住它，結就完全跟著手走。',1.4),()=>{move('soft',.12,2)});move('soft',0,.8);
say('把矽做薄、讓閘極包住它，就是 FinFET 和 GAA 的想法。',1.2);
const b7b=now();say('第二題。SS 能不能比 60 還小？那 m 就要小於 1。',.8);
const z0=eq(130,'m = 1 + C_s/C_{ox}','ink',{size:30});wait(.6);
yours('負電容','C_s 是正的。要讓 m 小於 1，C_{ox} 必須怎麼樣？',['1 加上某個東西，結果比 1 小。那個東西是正的還是負的？','C_s/C_{ox} 要是負的。C_s 是正的，所以 C_{ox} 是負的。'],{back:b7b});
const z1=eq(185,'C_{ox} < 0','red',{size:34});move('neg',1,.01);wait(1);
const z2=eq(240,'C_{ox} = −4 時，m = 0.75','ink',{size:27});wait(1);
during(()=>say('把手拉 3 格，結升 4 格。結跑得比手還快。',1.6),()=>{during(()=>move('vg',1.2,3.4),()=>move('ex',.18,3.4))});
say('2008 年，Salahuddin 和 Datta 提出，用鐵電材料來做。',1);
say('它叫負電容，講義也提過。怎麼穩定做進元件，還在研究。',1.2);
aha('兩根彈簧，推到研究前沿');erase(z0,z1,z2);move('neg',0,.01);move('ex',0,.5);
say('第三題。在氧化層中間，關進一些電子，不讓它們走。',.4);move('tr',1,.01);wait(1.2);
ask('這些負電，會幫把手的忙，還是抵掉把手的力？',[['抵掉','對。把手的一部分力，花在它們身上了。'],['幫忙','把手靠正電出力，負電會抵掉一部分。']]);
ask('那要打開這顆電晶體，把手得拉更多還是更少？',[['更多','對。V_{th} 變高了。'],['更少','力被抵掉一部分，所以要拉更多。V_{th} 變高。']]);
say('關了電子，V_{th} 高，讀成 0。沒關，讀成 1。這就是快閃記憶體。',1.4);
move('tr',0,.01);rest('三題都沒有要你背。準備好講給別人聽了嗎？',b7);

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
