import re
from playwright.sync_api import sync_playwright
exec(open('build.py').read().split("MOM=[")[0].split("def salon")[0])
base='<base href="http://127.0.0.1:8123/"><link rel="stylesheet" href="/site.css"><style>body{width:1200px;height:630px;overflow:hidden;position:relative;background:%s;color:%s}h1{position:absolute;left:64px;top:%s;width:600px;font-size:%s}.l{position:absolute;left:64px;bottom:56px;font:400 34px Bagel;display:flex;gap:14px;align-items:center}.l svg{width:40px}.phone{position:absolute;max-width:none;width:300px}.screen{position:absolute;right:-150px;top:90px;width:760px}</style>'
L=f'<div class="l">{PAWI}Pov\'s Studio</div>'
J=[("og-home",base%("#1f1533","#efeaf8","64px","82px")+f'<h1 style="width:560px;font-size:74px">Your clients book online. You keep grooming.</h1>{L}<div style="position:absolute;right:30px;top:12px;width:570px"><canvas id="dog" style="width:100%;display:block"></canvas><ul id="pops" hidden></ul><p id="dog-say" hidden></p><button id="dog-btn" hidden></button></div><script src="/js/dog.js"></script>'),
("og-demo",base%("#1f1533","#efeaf8","64px","82px")+f'<h1>Your booking page, ready to try</h1>{L}<div class="phone" style="right:110px;top:56px;width:350px"><iframe src="/demo/groomer#book"></iframe></div>')]
J.append(("og-precious-paws",'<link rel="stylesheet" href="/site.css"><style>@font-face{font-family:J;src:url(/fonts/josefin-sans-latin.woff2);font-weight:100 700}body{width:1200px;height:630px;overflow:hidden;position:relative;background:#fff;color:#2b1319}h1{position:absolute;left:70px;top:170px;width:600px;font:400 74px/1.1 J;letter-spacing:.12em;text-transform:uppercase}p{position:absolute;left:74px;top:360px;font:500 34px/1.35 Figtree;width:430px}small{position:absolute;left:74px;bottom:50px;font:500 24px Figtree;opacity:.7}svg{position:absolute;right:-110px;top:-60px;width:960px}.phone{position:absolute;right:120px;top:52px;width:340px;max-width:none;border-color:#2b1319;background:#2b1319}</style><svg viewBox="0 0 900 760"><path fill="#dceff7" d="M420 40C590 -10 800 60 850 230S760 520 600 540 330 470 300 310 300 80 420 40Z"/><path fill="#fbdde2" d="M190 400C300 330 460 390 470 520S380 730 240 730 60 660 60 560 110 450 190 400Z"/><path fill="#fdf2c4" d="M640 430C760 400 880 470 890 590S800 750 680 750 510 690 520 580 550 455 640 430Z"/></svg><h1>Precious Paws</h1><p>Book your visit online</p><small>Sample by Pov&#39;s Studio</small><div class="phone"><iframe src="/demo/precious-paws"></iframe></div>'))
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
