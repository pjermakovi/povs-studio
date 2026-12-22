import re
from playwright.sync_api import sync_playwright
exec(open('build.py').read().split("MOM=[")[0].split("def salon")[0])
base='<base href="http://127.0.0.1:8123/"><link rel="stylesheet" href="/site.css"><style>body{width:1200px;height:630px;overflow:hidden;position:relative;background:%s;color:%s}h1{position:absolute;left:64px;top:%s;width:600px;font-size:%s}.l{position:absolute;left:64px;bottom:56px;font:400 34px Bagel;display:flex;gap:14px;align-items:center}.l svg{width:40px}.phone{position:absolute;max-width:none;width:300px}.screen{position:absolute;right:-150px;top:90px;width:760px}</style>'
L=f'<div class="l">{PAWI}Pov\'s Studio</div>'
J=[("og-home",base%("#cdb8ff","#2a1250","64px","82px")+f'<h1 style="width:560px;font-size:74px">Your clients book online. You keep grooming.</h1>{L}<div style="position:absolute;right:30px;top:12px;width:570px"><canvas id="dog" style="width:100%;display:block"></canvas><ul id="pops" hidden></ul><p id="dog-say" hidden></p><button id="dog-btn" hidden></button></div><script src="/js/dog.js"></script>'),
("og-demo",base%("#5a30bd","#fff","64px","82px")+f'<h1>Your booking page, ready to try</h1>{L}<div class="phone" style="right:110px;top:56px;width:350px"><iframe src="/demo/groomer#book"></iframe></div>')]
for s in SAL:
    im=f'<div class="screen">{img(s["shot"],1372,889,"",False)}</div>'
    J.append((f"og-{s['k']}",base%(s["b"],s["f"],"64px","64px")+f'<h1 style="width:400px">{s["name"]}</h1>{L}{im}'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");g=b.new_page(viewport={"width":1200,"height":630})
    g.route("**/*",lambda r:r.continue_() if "127.0.0.1" in r.request.url else r.abort())
    for n,h in J:
        open("/tmp/pst/_og.html","w").write("<!doctype html><meta charset=utf-8>"+h);g.goto("http://127.0.0.1:8123/_og.html",wait_until="load");g.wait_for_timeout(700);g.screenshot(path=f"/tmp/pst/img/{n}.jpg",type="jpeg",quality=84)
    b.close()
import os;os.remove("/tmp/pst/_og.html")
