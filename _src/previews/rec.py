import sys,subprocess,os,time
from playwright.sync_api import sync_playwright
from data import S
JS='''
()=>{const T=document.querySelector.bind(document),Q=s=>[...document.querySelectorAll(s)];const y=e=>e.getBoundingClientRect().top+scrollY;
const H=T('.top').offsetHeight,vh=innerHeight;const g=y(T('#work'))-H+26,gh=T('#work').offsetHeight;const rv=T('#rev');
const y1=g,y2=Math.max(g,g+gh-(vh-H)+10),y3=y(rv)-H-Math.max(40,(vh-H-rv.offsetHeight)/2),bk=T('#book'),y4=y(bk)-H-Math.max(0,(vh-H-bk.offsetHeight)/2);
const S=[[0,0],[1.25,0],[2.35,y1],[2.95,y1],[4.0,y2],[4.55,y2],[5.45,y3],[6.75,y3],[7.55,y4]];
const E=x=>{x=Math.min(1,Math.max(0,x));const s=x*x*(3-2*x);return 1-Math.pow(1-s,1.7)},L=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
const tr=(K,t,e)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<=K[i][0]){const a=K[i-1],b=K[i];return a[1]+(b[1]-a[1])*e((t-a[0])/(b[0]-a[0]))}return K[K.length-1][1]};
const el=[Q('#sv button')[0],Q('#dy button')[2],Q('#tm button')[2],T('#sub')],tt=[8.05,8.85,9.6,10.55];
const c=el.map(e=>{const r=e.getBoundingClientRect();return[r.left+r.width*.56,r.top+scrollY-y4+r.height*.6]});
const X=[[7.6,300],[tt[0]-.06,c[0][0]],[tt[0]+.14,c[0][0]],[tt[1]-.06,c[1][0]],[tt[1]+.14,c[1][0]],[tt[2]-.06,c[2][0]],[tt[2]+.14,c[2][0]],[tt[3]-.06,c[3][0]]],
      Y=[[7.6,vh-60],[tt[0]-.06,c[0][1]],[tt[0]+.14,c[0][1]],[tt[1]-.06,c[1][1]],[tt[1]+.14,c[1][1]],[tt[2]-.06,c[2][1]],[tt[2]+.14,c[2][1]],[tt[3]-.06,c[3][1]]];
let n=0,done=0,yb=0;const fg=T('#fg'),pu=T('#push'),ok=T('#ok'),tk=T('#tick');
window.__end=16.2;
window.__seek=t=>{
 while(n<3&&t>=tt[n]){el[n].click();n++}
 if(!done&&t>=tt[3]+.1){done=1;fin();const k=y(ok)-H-(vh-H-ok.offsetHeight)*.5;yb=k}
 let sy=tr(S,t,E);
 if(done){const e=document.documentElement.scrollHeight-vh;sy=y4+(yb-y4)*L((t-tt[3]-.1)/.45);if(t>14.35)sy=yb+(e-yb)*E((t-14.35)/1.05)
  const o=L((t-tt[3]-.1)/.3);ok.style.opacity=o;ok.style.transform='scale('+(.95+.05*o)+')';tk.style.strokeDashoffset=1-L((t-tt[3]-.3)/.4)}
 scrollTo(0,sy);
 const op=t<7.6?0:t<7.8?(t-7.6)/.2:t>tt[3]+.3?Math.max(0,1-(t-tt[3]-.3)/.2):1;let pr=0;tt.forEach(a=>{const d=Math.abs(t-a-.02);if(d<.13)pr=Math.max(pr,1-d/.13)});
 fg.style.opacity=op*.92;fg.style.transform=`translate(${tr(X,t,L)}px,${tr(Y,t,L)}px) scale(${1-.24*pr})`;
 const a=(t-11.75)/.5,b=(t-14.1)/.3;const back=x=>{x=Math.min(1,Math.max(0,x));const q=x-1;return 1+2.2*q*q*q+1.2*q*q};
 pu.style.transition='none';pu.style.transform='translateY('+(a<=0?-190:b>0?-190*L(b):-190*(1-back(a)))+'%)';
}}'''
def run(k):
    d=S[k];out=f'out/{d["slug"]}.mp4';os.makedirs('out',exist_ok=True);t0=time.time()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--hide-scrollbars'])
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=720/390);g=c.new_page()
        g.goto(f'http://127.0.0.1:8123/p/{d["slug"]}.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.evaluate(JS)
        N=int(g.evaluate('__end')*30)
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=720:1558:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','medium','-crf','21','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-movflags','+faststart',out],stdin=subprocess.PIPE)
        for i in range(N):
            g.evaluate('t=>__seek(t)',i/30);f.stdin.write(g.screenshot(type='jpeg',quality=93))
        f.stdin.close();f.wait();b.close()
    print(k,out,os.path.getsize(out)//1024,'KB',round(time.time()-t0),'s',flush=True)
for k in sys.argv[1:]:run(k)
