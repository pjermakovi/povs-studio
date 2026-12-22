/* Biscuit: a shaggy dog you can groom. Every tuft is drawn, and cutting one makes it short. */
(function(){
const cv=document.getElementById('dog');if(!cv)return;
const box=cv.parentElement,x=cv.getContext('2d'),W=640,H=680;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
let seed=11;const R=()=>(seed=(seed*16807)%2147483647)/2147483647;
const mix=(a,b,t)=>a.map((v,i)=>Math.round(v+(b[i]-v)*t)),rgb=c=>'rgb('+c+')';
const LIGHT=[250,206,150],MID=[226,155,92],DARK=[176,100,50],CREAM=[255,232,200];
/* parts, back to front: centre, radii, long hair, short hair, colour, how much hair falls down */
const P=[
 {n:'tail',c:[462,418],r:[34,40],L:46,s:9,k:MID,g:.2,q:70},
 {n:'hl',c:[212,512],r:[56,64],L:44,s:8,k:MID,g:.5,q:130},
 {n:'hr',c:[428,512],r:[56,64],L:44,s:8,k:MID,g:.5,q:130},
 {n:'body',c:[320,452],r:[104,122],L:54,s:8,k:MID,g:.7,q:330},
 {n:'ll',c:[270,536],r:[33,62],L:40,s:7,k:LIGHT,g:.8,q:120},
 {n:'lr',c:[370,536],r:[33,62],L:40,s:7,k:LIGHT,g:.8,q:120},
 {n:'chest',c:[320,424],r:[66,66],L:58,s:9,k:CREAM,g:.9,q:150},
 {n:'el',c:[196,262],r:[40,82],L:58,s:8,k:DARK,g:.9,q:190},
 {n:'er',c:[444,262],r:[40,82],L:58,s:8,k:DARK,g:.9,q:190},
 {n:'head',c:[320,232],r:[116,106],L:52,s:8,k:MID,g:.35,q:330},
 {n:'muz',c:[320,284],r:[60,46],L:50,s:6,k:CREAM,g:1,q:130},
 {n:'FACE'},
 {n:'top',c:[320,152],r:[88,42],L:92,s:15,k:LIGHT,g:1.05,q:210}
];
const HA=[];
function tufts(){
  HA.length=0;seed=11;
  P.forEach((p,pi)=>{if(!p.q)return;const list=[];
    for(let i=0;i<p.q;i++){
      const a=i*2.39996+R()*.5,d=Math.sqrt((i+.5)/p.q),px=p.c[0]+Math.cos(a)*p.r[0]*d,py=p.c[1]+Math.sin(a)*p.r[1]*d;
      let ux=Math.cos(a)*d,uy=Math.sin(a)*d+p.g*(1.05-d*.35);
      if(p.n==='top')ux*=.75;
      const m=Math.hypot(ux,uy)||1,j=(R()-.5)*.7;ux/=m;uy/=m;
      const cs=Math.cos(j),sn=Math.sin(j),lit=Math.max(0,Math.min(1,.5-(py-p.c[1])/p.r[1]*.32-(px-p.c[0])/p.r[0]*.16+(R()-.5)*.42));
      list.push({pi,x:px,y:py,ux:ux*cs-uy*sn,uy:ux*sn+uy*cs,L:p.L*(.62+R()*.6),s:p.s*(.8+R()*.5),w:5.5+R()*4,b:(R()-.5)*.9,col:rgb(lit>.5?mix(p.k,[255,240,215],(lit-.5)*.85):mix(p.k,[120,58,26],(.5-lit)*.75)),cut:false,l:0,t:R()*6});
    }
    list.sort((a,b)=>b.y-a.y);list.forEach(h=>h.l=h.L);HA.push(...list);
  });
}
tufts();
let fall=[],toy=0,cutN=0,done=false,happy=0,blink=0,clip=null,tm=0,run=false,vis=true,last=0,auto=null,band=0;
const E=(cx,cy,rx,ry,f)=>{x.beginPath();x.ellipse(cx,cy,rx,ry,0,0,7);x.fillStyle=f;x.fill()};
function table(){
  x.strokeStyle='#4b2a86';x.lineWidth=11;x.lineCap='round';x.lineJoin='round';
  x.beginPath();x.moveTo(566,606);x.lineTo(566,60);x.quadraticCurveTo(566,34,540,34);x.lineTo(330,34);x.stroke();
  x.strokeStyle='#ff5b9c';x.lineWidth=6;x.beginPath();x.moveTo(336,40);x.bezierCurveTo(330,150,300,250,262,352);x.stroke();
  x.beginPath();x.moveTo(336,40);x.bezierCurveTo(344,150,356,250,380,352);x.stroke();
}
function slab(){
  x.fillStyle='#4b2a86';x.fillRect(296,626,48,60);
  x.fillStyle='#ff8dbb';x.beginPath();x.roundRect(48,598,544,34,12);x.fill();
  x.fillStyle='#e85c95';x.beginPath();x.roundRect(48,618,544,14,[0,0,12,12]);x.fill();
}
function face(){
  const ey=228,o=blink>0?Math.max(.08,Math.abs(blink-.5)*2):1;
  for(const s of[-1,1]){
    x.save();x.translate(320+s*43,ey);x.scale(1,o);E(0,0,14,16,'#2a1408');E(-4,-5,5,5.500,'#fff');E(4,6,2.500,2.500,'rgba(255,255,255,.6)');x.restore();
  }
  if(happy>0){x.fillStyle='#ff7f9f';x.beginPath();x.moveTo(306,300);x.quadraticCurveTo(306,300+34*happy,320,300+36*happy);x.quadraticCurveTo(334,300+34*happy,334,300);x.fill();
    x.strokeStyle='#e0567c';x.lineWidth=2;x.beginPath();x.moveTo(320,303);x.lineTo(320,300+20*happy);x.stroke()}
  x.strokeStyle='#4a2410';x.lineWidth=4.500;x.lineCap='round';x.beginPath();x.moveTo(320,276);x.lineTo(320,292);x.moveTo(292,292);x.quadraticCurveTo(306,308,320,294);x.quadraticCurveTo(334,308,348,292);x.stroke();
  x.fillStyle='#2a1408';x.beginPath();x.moveTo(298,262);x.quadraticCurveTo(298,250,320,250);x.quadraticCurveTo(342,250,342,262);x.quadraticCurveTo(340,280,320,282);x.quadraticCurveTo(300,280,298,262);x.fill();
  E(311,258,6,3.500,'rgba(255,255,255,.55)');
}
function bandana(){
  if(band<=0)return;x.save();x.translate(320,350);x.scale(band,band);
  x.fillStyle='#6b3fd1';x.beginPath();x.moveTo(-88,-20);x.quadraticCurveTo(0,26,88,-20);x.quadraticCurveTo(60,30,4,84);x.quadraticCurveTo(-4,86,-10,80);x.quadraticCurveTo(-62,30,-88,-20);x.fill();
  x.fillStyle='#ffcf3f';[[-34,12],[0,22],[34,12],[-14,44],[16,46],[2,66]].forEach(q=>{x.beginPath();x.arc(q[0],q[1],5,0,7);x.fill()});x.restore();
}
function hair(h){
  const sw=calm?0:Math.sin(tm*1.6+h.t+h.x*.02)*h.l*.035,l=h.l,tx=h.x+h.ux*l+sw,ty=h.y+h.uy*l,nx=-h.uy,ny=h.ux,mx=h.x+h.ux*l*.55+nx*h.b*l*.28,my=h.y+h.uy*l*.55+ny*h.b*l*.28,w=h.w*(h.cut?.95:1);
  x.fillStyle=h.col;x.beginPath();x.moveTo(h.x+nx*w,h.y+ny*w);x.quadraticCurveTo(mx+nx*w*.8,my+ny*w*.8,tx,ty);x.quadraticCurveTo(mx-nx*w*.8,my-ny*w*.8,h.x-nx*w,h.y-ny*w);x.fill();
}
function clipper(){
  if(!clip)return;x.save();x.translate(clip.x,clip.y);x.rotate(-.62+(clip.on?Math.sin(tm*70)*.02:0));
  x.fillStyle='#d9d3e8';x.beginPath();x.roundRect(-20,-10,40,20,4);x.fill();x.fillStyle='#8f86a8';for(let i=-17;i<18;i+=6)x.fillRect(i,-16,3,9);
  x.fillStyle='#2a1250';x.beginPath();x.roundRect(-22,6,44,104,[8,8,20,20]);x.fill();x.fillStyle='#ffcf3f';x.beginPath();x.roundRect(-7,34,14,30,7);x.fill();
  x.strokeStyle='#2a1250';x.lineWidth=6;x.lineCap='round';x.beginPath();x.moveTo(0,108);x.bezierCurveTo(0,150,40,140,46,190);x.stroke();x.restore();
}
function draw(){
  const k=cv.width/W;x.setTransform(k,0,0,k,0,0);x.clearRect(0,0,W,H);
  table();let i=0;
  P.forEach((p,pi)=>{
    if(p.n==='FACE'){face();return}
    E(p.c[0],p.c[1],p.r[0],p.r[1],rgb(mix(p.k,DARK,.12)));
    if(p.n==='ll'||p.n==='lr'){E(p.c[0],590,40,18,rgb(CREAM));}
    for(;i<HA.length&&HA[i].pi===pi;i++)hair(HA[i]);
    if(p.n==='chest')bandana();
  });
  slab();
  for(const f of fall){x.save();x.translate(f.x,f.y);x.rotate(f.r);x.fillStyle=f.c;x.beginPath();x.moveTo(-f.l/2,0);x.quadraticCurveTo(0,-6,f.l/2,0);x.quadraticCurveTo(0,5,-f.l/2,0);x.fill();x.restore()}
  clipper();
}
const names=['Luna, Thursday 9:00','Max, Thursday 11:00','Rocky, Thursday 12:30','Coco, Thursday 14:30','Milo, Thursday 15:30'],at=[.12,.3,.48,.66,.84];
const list=document.getElementById('pops'),hint=document.getElementById('dog-say'),btn=document.getElementById('dog-btn');
function pop(t){const e=document.createElement('li');e.innerHTML='<b>New booking</b>'+t;list.prepend(e);if(window.gsap&&!calm)gsap.from(e,{x:60,opacity:0,rotation:4,duration:.5,ease:'back.out(1.7)'});}
function progress(){
  const p=cutN/HA.length;while(toy<at.length&&p>=at[toy])pop(names[toy++]);
  if(p>.86&&!done){done=true;HA.forEach(h=>{if(!h.cut)snip(h,R()<.3)});clip=null;auto=null;hint.textContent='Biscuit is done, and five clients booked while your hands were full.';btn.textContent='Let it grow back';box.classList.add('done')}
}
function snip(h,drop){h.cut=true;cutN++;if(drop!==false&&fall.length<260)fall.push({x:h.x+h.ux*h.L*.6,y:h.y+h.uy*h.L*.6,vx:(R()-.5)*90,vy:-40-R()*70,r:R()*6,vr:(R()-.5)*8,l:14+R()*18,c:h.col,f:566+R()*34})}
function mow(ax,ay,bx,by,rad){
  const dx=bx-ax,dy=by-ay,q=dx*dx+dy*dy||1;let hit=0;
  for(const h of HA){if(h.cut)continue;const hx=h.x+h.ux*h.l*.3,hy=h.y+h.uy*h.l*.3,t=Math.max(0,Math.min(1,((hx-ax)*dx+(hy-ay)*dy)/q)),ex=hx-ax-dx*t,ey=hy-ay-dy*t;if(ex*ex+ey*ey<rad*rad){snip(h,R()<.55);hit++}}
  if(hit)progress();return hit;
}
function tick(now){
  if(!run)return;const dt=Math.min(.04,(now-last)/1000||.016);last=now;tm+=dt;let busy=false;
  for(const h of HA)if(h.cut&&h.l>h.s){h.l=Math.max(h.s,h.l-dt*340);busy=true}else if(!h.cut&&h.l<h.L){h.l=Math.min(h.L,h.l+dt*70);busy=true}
  for(const f of fall)if(f.y<f.f){f.vy+=520*dt;f.x+=f.vx*dt;f.y=Math.min(f.f,f.y+f.vy*dt);f.r+=f.vr*dt}
  if(done){happy=Math.min(1,happy+dt*3);if(happy>=1)band=Math.min(1,band+dt*4)}else{happy=Math.max(0,happy-dt*4);band=Math.max(0,band-dt*5)}
  if(blink>0)blink=Math.max(0,blink-dt*5);else if(R()<dt*.35)blink=1;
  if(auto)auto(dt);
  draw();requestAnimationFrame(tick);
}
const go=()=>{if(run||!vis)return;run=true;last=performance.now();requestAnimationFrame(tick)};
function size(){const w=box.clientWidth,d=Math.min(2,devicePixelRatio||1);cv.width=Math.round(w*d);cv.height=Math.round(w*H/W*d);draw()}
const pt=e=>{const r=cv.getBoundingClientRect();return[(e.clientX-r.left)*W/r.width,(e.clientY-r.top)*H/r.height]};
let prev=null,touched=false;
function move(e,touch){const[a,b]=pt(e);if(auto&&!auto.all)auto=null;touched=true;if(done){clip=null;return}if(a<-30||b<-30||a>W+30||b>H+30){prev=null;return}mow(...(prev||[a,b]),a,b,touch?46:36);prev=[a,b];clip={x:a,y:b,on:true};go()}
cv.addEventListener('pointermove',e=>{if(e.pointerType!=='touch')move(e)});
cv.addEventListener('pointerleave',()=>{prev=null;clip=null});
cv.addEventListener('touchstart',e=>{prev=null;move(e.touches[0],1)},{passive:true});
cv.addEventListener('touchmove',e=>move(e.touches[0],1),{passive:true});
cv.addEventListener('touchend',()=>{prev=null;clip=null});
/* a path over the whole dog, for the button and for the short demo at the start */
const ROUTE=[[210,130],[430,130],[430,165],[210,165],[190,205],[450,205],[450,245],[180,245],[180,290],[460,290],[450,335],[190,335],[210,380],[440,380],[480,420],[200,420],[200,460],[440,460],[450,500],[180,500],[180,540],[460,540],[440,575],[200,575]];
function drive(route,speed,all){let i=0,p=route[0].slice();clip={x:p[0],y:p[1],on:true};auto=dt=>{let left=speed*dt;const o=p.slice();while(left>0&&i<route.length-1){const n=route[i+1],d=Math.hypot(n[0]-p[0],n[1]-p[1]);if(d<=left){p=n.slice();i++;left-=d}else{p=[p[0]+(n[0]-p[0])*left/d,p[1]+(n[1]-p[1])*left/d];left=0}}mow(o[0],o[1],p[0],p[1],all?44:30);if(auto){clip={x:p[0],y:p[1],on:true};if(i>=route.length-1){auto=null;clip=null}}};auto.all=all;go()}
btn.addEventListener('click',()=>{
  if(done){done=false;cutN=0;toy=0;fall=[];list.innerHTML='';HA.forEach(h=>h.cut=false);box.classList.remove('done');hint.textContent='Go again. Drag the clippers over him.';btn.textContent='Groom him for me';go();return}
  if(calm){HA.forEach(h=>{if(!h.cut){snip(h,false);h.l=h.s}});at.forEach(()=>{});progress();happy=band=1;draw();return}
  touched=true;drive(ROUTE,900,true);
});
if('IntersectionObserver'in window)new IntersectionObserver(e=>{vis=e[0].isIntersecting;if(vis){if(!calm)go()}else run=false}).observe(cv);
addEventListener('resize',size);size();
if(!calm)setTimeout(()=>{if(!touched&&vis)drive([[236,150],[330,128],[400,150]],260,false)},1100);
})();
