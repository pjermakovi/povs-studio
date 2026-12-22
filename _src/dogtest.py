from playwright.sync_api import sync_playwright
from PIL import Image
open("/tmp/pst/_d.html","w").write('<!doctype html><body style="margin:0;background:#cdb8ff"><div style="width:640px"><canvas id=dog style="width:100%;display:block"></canvas><ul id=pops></ul><p id=dog-say></p><button id=dog-btn>go</button></div><script src=/js/gsap.min.js></script><script src=/js/dog.js></script>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");g=b.new_page(viewport={"width":660,"height":900});er=[];g.on("pageerror",lambda e:er.append(str(e)))
    g.goto("http://127.0.0.1:8123/_d.html");g.wait_for_timeout(700);g.screenshot(path="/tmp/k0.png")
    g.mouse.move(200,150);
    for y in(150,190,230,270,310):
        g.mouse.move(190,y,steps=3);g.mouse.move(460,y,steps=14)
    g.wait_for_timeout(350);g.screenshot(path="/tmp/k1.png");g.click("#dog-btn");g.wait_for_timeout(7000);g.screenshot(path="/tmp/k2.png");print(er,g.inner_text("#dog-say"),g.locator("#pops li").count());b.close()
W=Image.new("RGB",(1980,700))
for i in range(3):W.paste(Image.open(f"/tmp/k{i}.png").convert("RGB"),(i*660,0))
W.save("/tmp/k.png")
import os;os.remove("/tmp/pst/_d.html")
