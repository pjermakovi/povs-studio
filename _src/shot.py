import sys
from playwright.sync_api import sync_playwright
from PIL import Image
w,h,url,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
ys=[a for a in sys.argv[5:]]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");c=b.new_context(viewport={"width":w,"height":h});g=c.new_page()
    g.route("**/*",lambda r:r.continue_() if "127.0.0.1" in r.request.url else r.abort())
    er=[];g.on("pageerror",lambda e:er.append(str(e)))
    g.goto("http://127.0.0.1:8123"+url,wait_until="load");g.wait_for_timeout(600)
    print("H",g.evaluate("document.documentElement.scrollHeight"),"overflow",g.evaluate("document.documentElement.scrollWidth-innerWidth"),er)
    ims=[]
    for y in ys:
        if y.startswith("#"): g.evaluate("s=>{const e=document.querySelector(s.split('+')[0]);scrollTo({top:e.getBoundingClientRect().top+scrollY+(+s.split('+')[1]||0),behavior:'instant'})}",y)
        else: g.evaluate("y=>scrollTo({top:y,behavior:'instant'})",int(y))
        g.wait_for_timeout(1300);g.screenshot(path="/tmp/s.png");ims.append(Image.open("/tmp/s.png").convert("RGB"))
    n=len(ims);cols=min(n,4 if w<500 else 2);rows=-(-n//cols);k=.8 if w<500 else .62
    W=Image.new("RGB",(int(cols*(w*k+8)),int(rows*(h*k+8))),"red")
    for i,m in enumerate(ims):W.paste(m.resize((int(w*k),int(h*k))),(int(i%cols*(w*k+8)),int(i//cols*(h*k+8))))
    W.save(out);b.close()
