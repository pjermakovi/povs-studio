/* The pet in the booking demo. It arrives shaggy and gets groomed a bit more with every step. */
window.Pet=function(cv){
  const x=cv.getContext('2d'),W=640,H=640,BASE=606,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
  let seed=11;const R=()=>(seed=(seed*16807)%2147483647)/2147483647;
  const mix=(a,b,t)=>a.map((v,i)=>Math.round(v+(b[i]-v)*t)),rgb=c=>'rgb('+c+')';
  const KIND={
    dog:{L:[250,206,150],M:[226,155,92],D:[176,100,50],C:[255,232,200],eye:228,iris:null},
    cat:{L:[190,192,208],M:[146,148,170],D:[104,106,130],C:[244,240,244],eye:236,iris:'#e2b13c'}
  };
  /* name, centre, radii, long, short, colour, fall, tufts, order in which it is trimmed */
  const PARTS={
    dog:[['tail',462,418,34,40,46,9,'M',.2,60,1],['hl',212,512,56,64,44,8,'M',.5,110,1],['hr',428,512,56,64,44,8,'M',.5,110,1],['body',320,452,104,122,54,8,'M',.7,280,1],['ll',270,536,33,62,40,7,'L',.8,100,2],['lr',370,536,33,62,40,7,'L',.8,100,2],['chest',320,424,66,66,58,9,'C',.9,130,2],['el',196,262,40,82,58,8,'D',.9,160,3],['er',444,262,40,82,58,8,'D',.9,160,3],['head',320,232,116,106,52,8,'M',.35,290,4],['muz',320,284,60,46,50,6,'C',1,120,4],['FACE'],['top',320,152,88,42,92,15,'L',1.05,190,5]],
    cat:[['tail',470,560,74,26,34,8,'D',.1,90,1],['tip',532,508,28,46,34,8,'D',.1,80,1],['hl',222,528,56,58,38,7,'M',.5,110,1],['hr',418,528,56,58,38,7,'M',.5,110,1],['body',320,456,92,122,48,7,'M',.7,280,1],['ll',280,550,27,50,30,6,'C',.8,80,2],['lr',360,550,27,50,30,6,'C',.8,80,2],['chest',320,420,62,66,62,9,'C',.9,140,2],['EARS'],['head',320,236,126,98,44,7,'M',.3,300,4],['cl',222,270,34,40,50,9,'L',.7,70,3],['cr',418,270,34,40,50,9,'L',.7,70,3],['muz',320,282,52,34,30,5,'C',.9,100,4],['FACE'],['top',320,160,60,26,40,9,'D',-.2,80,5]]
  };
  let kind='dog',HA=[],fall=[],size=1,want=1,trim=0,tm=0,last=0,run=false,happy=0,band=0,blink=0,color='#b5546e',dots='#fff',idle=0;
  function build(){
    HA=[];seed=11;const K=KIND[kind];
    PARTS[kind].forEach((p,pi)=>{if(p.length<2)return;const[n,cx,cy,rx,ry,Lo,Sh,k,g,q,ord]=p,col=K[k],list=[];
      for(let i=0;i<q;i++){const a=i*2.39996+R()*.5,d=Math.sqrt((i+.5)/q),px=cx+Math.cos(a)*rx*d,py=cy+Math.sin(a)*ry*d;let ux=Math.cos(a)*d,uy=Math.sin(a)*d+g*(1.05-d*.35);if(n==='top')ux*=.75;
        const m=Math.hypot(ux,uy)||1,j=(R()-.5)*.7;ux/=m;uy/=m;const cs=Math.cos(j),sn=Math.sin(j),lit=Math.max(0,Math.min(1,.5-(py-cy)/ry*.32-(px-cx)/rx*.16+(R()-.5)*.42));
        const dark=kind==='cat'?[70,70,96]:[120,58,26],light=kind==='cat'?[236,236,246]:[255,240,215];
        const L=Lo*(.62+R()*.6),t=(ord-1+R()*.9)/5,cut=t<trim;
        list.push({pi,x:px,y:py,ux:ux*cs-uy*sn,uy:ux*sn+uy*cs,L,s:Sh*(.8+R()*.5),w:5.5+R()*4,b:(R()-.5)*.9,col:rgb(lit>.5?mix(col,light,(lit-.5)*.85):mix(col,dark,(.5-lit)*.75)),l:0,t:R()*6,at:t,cut})}
      list.sort((a,b)=>b.y-a.y);list.forEach(h=>h.l=h.cut?h.s:h.L);HA.push(...list)});
  }
  const E=(cx,cy,rx,ry,f)=>{x.beginPath();x.ellipse(cx,cy,rx,ry,0,0,7);x.fillStyle=f;x.fill()};
  function face(){
    const K=KIND[kind],ey=K.eye,o=blink>0?Math.max(.08,Math.abs(blink-.5)*2):1,cat=kind==='cat';
    for(const s of[-1,1]){x.save();x.translate(320+s*(cat?50:43),ey);x.scale(1,o);
      if(cat){E(0,0,19,18,'#2a1a30');E(0,0,16,15.5,K.iris);E(0,0,6.5,14,'#1c1020');E(-5,-6,4.5,4.5,'#fff')}
      else{E(0,0,14,16,'#2a1408');E(-4,-5,5,5.5,'#fff');E(4,6,2.5,2.5,'rgba(255,255,255,.6)')}x.restore()}
    x.lineCap='round';
    if(cat){x.strokeStyle='rgba(255,255,255,.9)';x.lineWidth=3;for(const s of[-1,1])for(const a of[-14,0,14]){x.beginPath();x.moveTo(320+s*46,284+a*.3);x.quadraticCurveTo(320+s*92,280+a*.6,320+s*136,284+a*1.5);x.stroke()}}
    if(happy>0&&!cat){x.fillStyle='#ff7f9f';x.beginPath();x.moveTo(306,300);x.quadraticCurveTo(306,300+34*happy,320,300+36*happy);x.quadraticCurveTo(334,300+34*happy,334,300);x.fill()}
    x.strokeStyle=cat?'#4a3a50':'#4a2410';x.lineWidth=4.5;const my=cat?276:292,mw=cat?20:28;
    x.beginPath();x.moveTo(320,my-14);x.lineTo(320,my);x.moveTo(320-mw,my);x.quadraticCurveTo(320-mw/2,my+15,320,my+2);x.quadraticCurveTo(320+mw/2,my+15,320+mw,my);x.stroke();
    if(cat){x.fillStyle='#e88aa0';x.beginPath();x.moveTo(306,255);x.quadraticCurveTo(320,249,334,255);x.quadraticCurveTo(330,268,320,270);x.quadraticCurveTo(310,268,306,255);x.fill()}
    else{x.fillStyle='#2a1408';x.beginPath();x.moveTo(298,262);x.quadraticCurveTo(298,250,320,250);x.quadraticCurveTo(342,250,342,262);x.quadraticCurveTo(340,280,320,282);x.quadraticCurveTo(300,280,298,262);x.fill();E(311,258,6,3.5,'rgba(255,255,255,.55)')}
  }
  function ears(){const K=KIND[kind];for(const s of[-1,1]){const X=v=>320+s*v;
    x.fillStyle=rgb(K.D);x.beginPath();x.moveTo(X(120),222);x.quadraticCurveTo(X(136),130,X(112),82);x.quadraticCurveTo(X(104),70,X(92),80);x.quadraticCurveTo(X(52),112,X(24),160);x.closePath();x.fill();
    x.fillStyle='#f0b4c2';x.beginPath();x.moveTo(X(106),200);x.quadraticCurveTo(X(116),136,X(102),104);x.quadraticCurveTo(X(70),130,X(54),164);x.closePath();x.fill()}}
  function bandana(){if(band<=0)return;x.save();x.translate(320,kind==='cat'?346:350);x.scale(band,band);x.fillStyle=color;x.beginPath();x.moveTo(-88,-20);x.quadraticCurveTo(0,26,88,-20);x.quadraticCurveTo(60,30,4,84);x.quadraticCurveTo(-4,86,-10,80);x.quadraticCurveTo(-62,30,-88,-20);x.fill();x.fillStyle=dots;[[-34,12],[0,22],[34,12],[-14,44],[16,46],[2,66]].forEach(q=>{x.beginPath();x.arc(q[0],q[1],5,0,7);x.fill()});x.restore()}
  function hair(h){const sw=calm?0:Math.sin(tm*1.6+h.t+h.x*.02)*h.l*.035,l=h.l,tx=h.x+h.ux*l+sw,ty=h.y+h.uy*l,nx=-h.uy,ny=h.ux,mx=h.x+h.ux*l*.55+nx*h.b*l*.28,my=h.y+h.uy*l*.55+ny*h.b*l*.28,w=h.w;
    x.fillStyle=h.col;x.beginPath();x.moveTo(h.x+nx*w,h.y+ny*w);x.quadraticCurveTo(mx+nx*w*.8,my+ny*w*.8,tx,ty);x.quadraticCurveTo(mx-nx*w*.8,my-ny*w*.8,h.x-nx*w,h.y-ny*w);x.fill()}
  function draw(){
    const k=cv.width/W,K=KIND[kind];x.setTransform(k,0,0,k,0,0);x.clearRect(0,0,W,H);
    x.save();x.translate(320,BASE);x.scale(size,size);x.translate(-320,-BASE);E(320,BASE-4,190,13,'rgba(40,20,40,.12)');
    let i=0;PARTS[kind].forEach((p,pi)=>{if(p[0]==='FACE')return face();if(p[0]==='EARS')return ears();const col=K[p[7]];E(p[1],p[2],p[3],p[4],rgb(mix(col,K.D,.12)));if(p[0]==='ll'||p[0]==='lr')E(p[1],590,kind==='cat'?30:40,kind==='cat'?14:18,rgb(K.C));for(;i<HA.length&&HA[i].pi===pi;i++)hair(HA[i]);if(p[0]==='chest')bandana()});
    for(const f of fall){x.save();x.globalAlpha=Math.max(0,Math.min(1,f.a));x.translate(f.x,f.y);x.rotate(f.r);x.fillStyle=f.c;x.beginPath();x.moveTo(-f.l/2,0);x.quadraticCurveTo(0,-6,f.l/2,0);x.quadraticCurveTo(0,5,-f.l/2,0);x.fill();x.restore()}
    x.restore();
  }
  function step(now){
    if(!run)return;const dt=Math.min(.04,(now-last)/1000||.016);last=now;tm+=dt;let busy=Math.abs(size-want)>.002;size+=(want-size)*Math.min(1,dt*9);
    for(const h of HA){const to=h.at<trim?h.s:h.L;if(h.at<trim&&!h.cut){h.wait=(h.wait||0)+dt;if(h.wait>(h.t/6)*.7){h.cut=true;if(fall.length<140&&h.t>3)fall.push({x:h.x+h.ux*h.L*.6,y:h.y+h.uy*h.L*.6,vx:(h.b)*120,vy:-50-h.t*8,r:h.t,vr:h.b*8,l:14+h.w*2,c:h.col,a:1.6})}busy=true}
      if(h.at>=trim){h.cut=false;h.wait=0}
      const t=h.cut?h.s:h.L;if(h.l>t){h.l=Math.max(t,h.l-dt*300);busy=true}else if(h.l<t){h.l=Math.min(t,h.l+dt*160);busy=true}}
    for(const f of fall){if(f.y<BASE-6){f.vy+=560*dt;f.x+=f.vx*dt;f.y=Math.min(BASE-6,f.y+f.vy*dt);f.r+=f.vr*dt}else f.a-=dt*1.4;busy=true}fall=fall.filter(f=>f.a>0);
    const done=trim>=1&&!busy;if(trim>=1){band=Math.min(1,band+dt*4);happy=Math.min(1,happy+dt*3);if(band<1)busy=true}else{band=Math.max(0,band-dt*6);happy=Math.max(0,happy-dt*4);if(band>0)busy=true}
    if(blink>0){blink=Math.max(0,blink-dt*5);busy=true}else if(Math.random()<dt*.3)blink=1;
    draw();idle=busy?0:idle+dt;
    if(idle>20){run=false;return}requestAnimationFrame(step)}
  const go=()=>{idle=0;if(calm){size=want;HA.forEach(h=>{h.cut=h.at<trim;h.l=h.cut?h.s:h.L});band=happy=trim>=1?1:0;draw();return}if(!run){run=true;last=performance.now();requestAnimationFrame(step)}};
  function fit(){const w=cv.clientWidth||200,d=Math.min(2,devicePixelRatio||1);cv.width=Math.round(w*d);cv.height=Math.round(w*d*H/W);draw()}
  build();addEventListener('resize',fit);
  return{set(o){if(o.kind&&o.kind!==kind){kind=o.kind;build()}if(o.size)want=o.size;if(o.trim!=null)trim=o.trim;if(o.color)color=o.color;if(o.dots)dots=o.dots;fit();go()},fit};
};
