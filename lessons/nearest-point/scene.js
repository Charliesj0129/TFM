// 一個點代表兩次讀數。兩軸必須同尺度，否則螢幕上的直角會說謊。
function illustrate(view, pen) {
  const {draw, line, write, show} = pen;
  const x = a => 196 + 58*a, y = b => 328 - 58*b;
  const label = (a,b,s,c='ink',size=25) => write(a,b,s,c,{size});
  const point = (a,b,c) => show((t,p) =>
      '<circle cx="'+x(a)+'" cy="'+y(b)+'" r="'+8*p+'" fill="'+c+'"/>',.22);
  if (view === 'dial' || view === 'compare') {
    label(96,62,'輸入','dim'); label(298,62,'實測','dim'); label(498,62,'預測','dim');
    draw(line(75,83,648,83),'ink',.45);
    [1,2].forEach((v,i)=>{
      label(108,151+91*i,String(v),'ink',34);
      label(310,151+91*i,String([4,3][i]),'red',34);
      label(494,151+91*i,view==='compare'?['2','4'][i]:v+' × ？','blue',32);
    });
    label(124,319,view==='compare'?'同一個倍率 2，兩筆都沒對準。':'兩次都只能用同一個倍率。','ink',27);
    return;
  }
  if (view === 'cost') {
    const px=g=>90+130*g, py=s=>322-12*s;
    draw([[90,35],[90,322],[655,322]],'ink',.45);
    label(25,52,'代價','dim',23); label(634,351,'倍率','dim',22);
    draw(Array.from({length:81},(_,i)=>{const g=i/20;return[px(g),py(loss(g))]}),'blue',1.4);
    for(const g of [1,2,3]) {
      draw([[px(g),322],[px(g),py(loss(g))]],'dim',.25,{dash:1,w:2});
      label(px(g)-9,351,String(g));
      label(px(g)-11,py(loss(g))-15,String(loss(g)),g===2?'red':'blue',29);
    }
    return;
  }
  if(view==='blank') { label(92,96,'兩次量測','dim',28);label(92,158,'輸入  1，2','ink',36);label(92,228,'實測  4，3','red',36);return; }
  draw([[x(0),25],[x(0),y(0)],[x(5),y(0)]],'ink',.45);
  label(55,50,'第二次','dim');label(x(5)+16,334,'第一次','dim');
  draw(line(x(0),y(0),x(2.58),y(5.16),2),'blue',.8);
  label(369,41,'能調到的點','blue');
  point(4,3,'#e5352b');label(x(4)+14,y(3)+6,'實測 (4, 3)','red');
  if(view==='track') {
    // 連續改同一個倍率。預測每一步都只能沿著直線跑。
    show((t,p)=>{
      const g=1+1.42*p;
      return '<circle cx="'+x(g)+'" cy="'+y(2*g)+'" r="9" fill="#1f5fe0"/>';
    },2.5);
    label(40,265,'每右 1','blue');label(40,300,'就上 2','blue');
    return;
  }
  const g=view==='guess'?1:2;
  const a=x(g), b=y(2*g);
  point(g,2*g,'#1f5fe0');
  label(g===1?93:a-92,b+6,'('+g+', '+2*g+')','blue');
  draw(line(a,b,x(4),y(3),4),'red',.75);
  if (view==='guess') {label(416,246,'還能更短嗎？','red');return;}
  if (view==='right' || view==='split' || view==='detour') {
    const d=7;
    draw([[a+2*d,b+d],[a+d,b+3*d],[a-d,b+2*d]],'ink',.35,{w:3});
    label(465,244,'右 2，下 1','red');
    if(view==='detour'){
      const v=.85;
      draw([[a,b],[x(v),y(2*v)],[x(4),y(3)]],'green',1.25,{w:3,dash:1});
      label(363,307,'繞過去會更遠','green',24);
    }
    if(view==='split'){
      draw([[a,b],[x(4),b],[x(4),y(3)]],'dim',.5,{w:2,dash:1});
      label(x(4)+20,b+6,'差 2 和 −1','dim');
    }
  }
}

function loss(g) { return (4-g)**2+(3-2*g)**2; }
