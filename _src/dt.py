import sys
from playwright.sync_api import sync_playwright
from PIL import Image
u=sys.argv[1];w,h=int(sys.argv[2]),int(sys.argv[3]);out=sys.argv[4];ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");g=b.new_page(viewport={"width":w,"height":h});er=[];g.on("pageerror",lambda e:er.append(str(e)))
    def s(full=False):
        g.wait_for_timeout(500);g.screenshot(path="/tmp/s.png",full_page=full);ims.append(Image.open("/tmp/s.png").convert("RGB"));o=g.evaluate("document.documentElement.scrollWidth-innerWidth");o>0 and print("OVERFLOW",o)
    g.goto("http://127.0.0.1:8123"+u);s(True)
    g.click("[data-s='0']");g.locator("[data-z]").last.click();g.click("[data-e='0']");g.locator("[data-d]").nth(1).click();g.locator("[data-t]").nth(1).click();g.fill("#fn","Maria");g.fill("#fd","Misty, Persian");g.fill("#fp","7900 0000");g.fill("#fo","Hates the dryer");g.evaluate("document.getElementById('book').scrollIntoView({behavior:'instant'})");s()
    g.click("#go");s();g.click("#see");s(True)
    g.click("[data-tab='1']");g.click("[data-o='4']");s();g.click("[data-tab='2']");g.fill("[data-p='0']","52");s();g.click("#vc");print("price now",g.inner_text("#pt tr:nth-child(2) td:nth-child(2)"),"days",g.locator("[data-d] small:first-child").all_inner_texts());print(er);b.close()
H=max(i.height for i in ims);W=Image.new("RGB",(sum(i.width+10 for i in ims),H),"#888");x=0
for i in ims:W.paste(i,(x,0));x+=i.width+10
k=min(1,2300/W.width);W.resize((int(W.width*k),int(H*k))).save(out)
