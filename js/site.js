(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const G=window.gsap;
if(G&&window.ScrollTrigger)G.registerPlugin(ScrollTrigger);

/* the day: scrolling moves the clock, bookings land in Thursday's diary */
const run=$('.day-run');
if(run&&G&&!calm&&innerHeight>=560){
  document.documentElement.classList.add('live');
  $$('.bk [data-t]').forEach(e=>{const[x,y]=e.dataset.t.split('|');e.innerHTML='<b>'+x+'</b>'+y});
  const mom=$$('.mom li'),bk=$$('.bk'),ball=$('.ball'),hours=$('.hours'),left=$('#free'),N=mom.length;
  let cur=-1;
  const shown=(b,i)=>+b.dataset.in<=i&&!(b.dataset.out&&+b.dataset.out<=i);
  const go=i=>{
    if(i===cur)return;const back=i<cur;cur=i;
    mom.forEach((m,j)=>m.classList.toggle('on',j===i));
    let hours_booked=0;
    bk.forEach(b=>{
      const s=shown(b,i),was=b._s;b._s=s;
      if(s)hours_booked+=+b.dataset.len;
      if(s===was)return;
      G.killTweensOf(b);
      if(s)G.fromTo(b,{visibility:'visible',opacity:1,scaleY:back?1:.1},{scaleY:1,duration:back?0:.5,ease:'back.out(1.6)',delay:back?0:.28});
      else G.to(b,{opacity:0,duration:.25,onComplete:()=>{b.style.visibility='hidden'}});
    });
    left.textContent=hours_booked>=7.5?'Full':(7.5-hours_booked)+' h free';
    const at=+mom[i].dataset.at;
    G.to(ball,{y:()=>hours.clientHeight*(at-9)/8,duration:.7,ease:'bounce.out',overwrite:true});
    G.fromTo(ball,{rotation:0},{rotation:back?-200:200,duration:.7,ease:'power1.out'});
  };
  go(0);
  ScrollTrigger.create({trigger:run,start:'top top',end:'bottom bottom',onUpdate:s=>go(Math.min(N-1,Math.floor(s.progress*N)))});
}
/* paw prints appear one after another as you scroll */
if(G&&!calm)$$('.paws').forEach(p=>{
  const pin=p.closest('.live .day-pin'),t=pin?pin.parentElement:p.parentElement;
  G.from([...p.children],{scale:.2,opacity:0,duration:.25,stagger:.5,ease:'back.out(2)',scrollTrigger:{trigger:t,start:pin?'top top':'top 75%',end:pin?'bottom bottom':'bottom 85%',scrub:.4}});
});
/* salon panels: phone rises over the desktop view */
if(G&&!calm)$$('.salon .shots .phone').forEach(p=>G.from(p,{yPercent:22,ease:'none',scrollTrigger:{trigger:p.closest('.salon'),start:'top 85%',end:'top 10%',scrub:true}}));

/* try it with your own name */
const f=$('#try-f');
if(f){
  const fr=$('#try-frame'),full=$('#try-full'),wa=$('#try-wa');
  const link=()=>{const p=new URLSearchParams();const s=f.s.value.trim(),a=f.a.value.trim(),c=f.c.value;if(s)p.set('s',s);if(a)p.set('a',a);if(c)p.set('c',c);return '/demo/groomer?'+p+'#book'};
  const paint=()=>{
    const s=f.s.value.trim(),a=f.a.value.trim(),c=f.c.value;full.href=link();
    wa.href='https://wa.me/37065814219?text='+encodeURIComponent("Hi Povilas! I tried the booking preview"+(s?" for "+s:"")+(a?" in "+a:"")+". Can you make me a proper one?\n"+location.origin+link());
    try{const d=fr.contentDocument;if(!d||!d.querySelector('.nm'))return;
      d.querySelectorAll('.nm').forEach(e=>e.textContent=s||(e.tagName==='H1'?'Your Salon':'your salon'));
      d.getElementById('area').textContent='Dog grooming'+(a?' in '+a:'');
      const r=d.documentElement.style,n=parseInt(c,16),m=v=>Math.round(v+(255-v)*.88);
      r.setProperty('--acc','#'+c);r.setProperty('--acc2','rgb('+m(n>>16)+','+m(n>>8&255)+','+m(n&255)+')');
    }catch(e){}
  };
  fr.addEventListener('load',()=>{try{const d=fr.contentDocument,e=d.createElement('style');e.textContent='*{scrollbar-width:none!important}';d.head.append(e)}catch(e){}paint()});f.addEventListener('input',paint);f.addEventListener('submit',e=>{e.preventDefault();location.href=link()});
  const load=()=>{if(!fr.src)fr.src=fr.dataset.src};
  if('IntersectionObserver'in window){const o=new IntersectionObserver(e=>{if(e.some(x=>x.isIntersecting)){load();o.disconnect()}},{rootMargin:'900px'});o.observe(fr)}else load();
  paint();
}

/* lists that change the phone next to them */
const small=matchMedia('(max-width:860px)');
$$('.tabs').forEach(root=>{
  const tabs=$$('[role=tab]',root),panel=document.getElementById(tabs[0].getAttribute('aria-controls')),home=panel.parentElement,im=$('#side-img',panel),chats=$$('.chat',panel);
  const place=()=>{const t=tabs.find(x=>x.getAttribute('aria-selected')==='true');small.matches?t.after(panel):home.append(panel)};
  const pick=(t,foc)=>{
    tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1});panel.setAttribute('aria-labelledby',t.id);
    if(im){im.src=t.dataset.img;im.alt=t.dataset.alt}
    chats.forEach((c,i)=>c.hidden=tabs[i]!==t);
    if(small.matches)place();if(foc)t.focus();
    if(G&&!calm&&chats.length)G.from(chats[tabs.indexOf(t)].querySelectorAll('p'),{y:18,opacity:0,duration:.35,stagger:.45,ease:'back.out(1.6)',clearProps:'all'});
    if(small.matches){const top=t.getBoundingClientRect().top;if(top<0)scrollBy({top:top-16,behavior:'instant'})}
    if(window.ScrollTrigger)ScrollTrigger.refresh();
  };
  small.addEventListener('change',place);place();
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>pick(t));t.addEventListener('keydown',e=>{const d={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();pick(tabs[(i+d+tabs.length)%tabs.length],1)}})});
});
addEventListener('load',()=>window.ScrollTrigger&&ScrollTrigger.refresh());
})();
