import subprocess
from playwright.sync_api import sync_playwright
tok=subprocess.check_output(["node","-e","const {SignJWT}=require('jose');new SignJWT({sid:3}).setProtectedHeader({alg:'HS256'}).setIssuedAt().setExpirationTime('30d').sign(new TextEncoder().encode('local-dev-secret-local-dev-secret')).then(t=>process.stdout.write(t))"],cwd="/tmp/fetch").decode()
B="http://localhost:3111/admin"
fix="""()=>{const bb=[...document.querySelectorAll('button')].find(b=>/Turn on notif/.test(b.innerText));if(bb){let e=bb;while(!/Get a pop-up/.test(e.innerText))e=e.parentElement;while(e.parentElement&&e.parentElement.innerText.trim()===e.innerText.trim())e=e.parentElement;e.remove()}const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){if(n.data.trim()==='FETCHING')n.data='YOUR SALON';} [...document.querySelectorAll('button')].filter(b=>/Turn on notif/.test(b.innerText)).forEach(b=>{let e=b;while(e.parentElement&&e.parentElement.tagName!=='MAIN'&&!/Get a pop-up/.test(e.innerText))e=e.parentElement;e.style.display='none'});document.querySelectorAll('nextjs-portal').forEach(e=>e.remove())}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for name,w,h in(("m",390,800),):
        c=b.new_context(viewport={"width":w,"height":h},device_scale_factor=2 if w<500 else 1.2,locale="en-IE",timezone_id="Europe/Dublin")
        c.add_cookies([{"name":"purpi_staff","value":tok,"url":"http://localhost:3111"}])
        g=c.new_page()
        for n,u in(("day","?d=2027-01-13"),("prices","/services")):
            g.goto(B+u,wait_until="load",timeout=60000); g.wait_for_timeout(1500); g.evaluate(fix)
            g.screenshot(path=f"/home/claude/site/raw/admin_{n}_{name}.png")
        if name=="m":
            g.goto(B+"?d=2027-01-13",wait_until="load"); g.wait_for_timeout(1000)
            g.get_by_text("Add booking").first.click(); g.wait_for_timeout(700); g.evaluate(fix); g.screenshot(path="/home/claude/site/raw/admin_add_m.png")
    b.close()
