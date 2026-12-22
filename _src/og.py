import re
from playwright.sync_api import sync_playwright
exec(open('build.py').read().split("MOM=[")[0].split("def salon")[0])
base='<base href="http://127.0.0.1:8123/"><link rel="stylesheet" href="/site.css"><style>body{width:1200px;height:630px;overflow:hidden;position:relative;background:%s;color:%s}h1{position:absolute;left:64px;top:%s;width:600px;font-size:%s}.l{position:absolute;left:64px;bottom:56px;font:400 34px Bagel;display:flex;gap:14px;align-items:center}.l svg{width:40px}.phone{position:absolute;max-width:none;width:300px}.screen{position:absolute;right:-150px;top:90px;width:760px}</style>'
L=f'<div class="l">{PAWI}Pov\'s Studio</div>'
J=[("og-home",base%("#cdb8ff","#2a1250","64px","82px")+f'<h1 style="width:560px;font-size:74px">Your clients book online. You keep grooming.</h1>{L}<div style="position:absolute;right:30px;top:12px;width:570px"><canvas id="dog" style="width:100%;display:block"></canvas><ul id="pops" hidden></ul><p id="dog-say" hidden></p><button id="dog-btn" hidden></button></div><script src="/js/dog.js"></script>'),
("og-demo",base%("#5a30bd","#fff","64px","82px")+f'<h1>Your booking page, ready to try</h1>{L}<div class="phone" style="right:110px;top:56px;width:350px"><iframe src="/demo/groomer#book"></iframe></div>')]
J.append(("og-precious-paws",'<link rel="stylesheet" href="/site.css"><style>@font-face{font-family:J;src:url(/fonts/josefin-sans-latin.woff2);font-weight:100 700}body{width:1200px;height:630px;overflow:hidden;position:relative;background:#fff;color:#2b1319}h1{position:absolute;left:70px;top:150px;width:560px;font:400 76px/1.1 J;letter-spacing:.1em;text-transform:uppercase}p{position:absolute;left:74px;top:350px;font:500 34px/1.35 Figtree;width:480px}small{position:absolute;left:74px;bottom:50px;font:500 24px Figtree;opacity:.65}.b{position:absolute;right:60px;top:20px;width:560px;height:560px}canvas{position:absolute;right:70px;top:30px;width:540px;height:540px}</style><svg class="b" viewBox="0 0 300 300"><path fill="#bfe2f1" d="M150 26C205 18 262 62 266 118S232 214 170 214 66 190 62 126 95 34 150 26Z"/><path fill="#f6b9c4" d="M78 158C118 140 168 164 166 212S128 282 82 280 18 250 20 214 44 172 78 158Z"/><path fill="#fbe58c" d="M222 152C262 150 290 184 286 224S248 284 208 280 156 250 160 212 186 154 222 152Z"/></svg><canvas id="p"></canvas><h1>Precious Paws</h1><p>Booked online, without the back and forth</p><small>Sample by Pov&#39;s Studio</small><script src="/js/pet.js"></script><script>const P=Pet(document.getElementById("p"));P.set({kind:"dog",trim:1,color:"#a8475f"})</script>'))
for s in SAL:
    im=f'<div class="screen">{img(s["shot"],1372,889,"",False)}</div>'
    J.append((f"og-{s['k']}",base%(s["b"],s["f"],"64px","64px")+f'<h1 style="width:400px">{s["name"]}</h1>{L}{im}'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");g=b.new_page(viewport={"width":1200,"height":630})
    g.route("**/*",lambda r:r.continue_() if "127.0.0.1" in r.request.url else r.abort())
    for n,h in J:
        open("/tmp/pst/_og.html","w").write("<!doctype html><meta charset=utf-8>"+h);g.goto("http://127.0.0.1:8123/_og.html",wait_until="load");g.wait_for_timeout(2600 if "precious" in n else 900);g.screenshot(path=f"/tmp/pst/img/{n}.jpg",type="jpeg",quality=84)
    b.close()
import os;os.remove("/tmp/pst/_og.html")
