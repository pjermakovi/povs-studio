from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    def ctx(**k):
        c=b.new_context(**k);g=c.new_page();g.er=[]
        g.route("**/*",lambda r:r.continue_() if "127.0.0.1" in r.request.url else r.abort())
        g.on("pageerror",lambda e:g.er.append(str(e)));return g
    g=ctx(viewport={"width":390,"height":800},has_touch=True)
    g.goto("http://127.0.0.1:8123/");g.fill("[name=s]","Bark & Bath's");g.fill("[name=a]","Cork");g.locator("[aria-label=Teal]").check(force=True);g.wait_for_timeout(1500)
    print(g.get_attribute("#try-full","href"));print(g.get_attribute("#try-wa","href")[:260])
    fr=g.frame_locator("#try-frame");print("frame:",fr.locator(".nm").first.inner_text(),fr.locator("html").get_attribute("style"))
    g.locator("#try-frame").scroll_into_view_if_needed();g.wait_for_timeout(500);g.screenshot(path="/tmp/t1.png")
    # demo booking inside frame
    fr.locator("[data-z='1']").click();fr.locator("#go").click();fr.locator("[data-s='0']").click();fr.locator("#go").click();print("demo step:",fr.locator("h1").inner_text())
    g.locator("#t3").scroll_into_view_if_needed();g.locator("#t3").click();g.wait_for_timeout(900);g.evaluate("document.querySelector('#t3').scrollIntoView({block:'start',behavior:'instant'})");g.wait_for_timeout(400);g.screenshot(path="/tmp/t2.png")
    g.goto("http://127.0.0.1:8123"+"/#try");g.wait_for_timeout(1200);print("anchor top",g.evaluate("document.querySelector('#try').getBoundingClientRect().top"),g.er)
    g=ctx(viewport={"width":390,"height":800},java_script_enabled=False);g.goto("http://127.0.0.1:8123/");g.screenshot(path="/tmp/t3f.png",full_page=True)
    g=ctx(viewport={"width":1280,"height":720},reduced_motion="reduce");g.goto("http://127.0.0.1:8123/");g.evaluate("document.querySelector('#day').scrollIntoView({behavior:'instant'})");g.wait_for_timeout(400);g.screenshot(path="/tmp/t4.png");print(g.er)
    for w,h in((320,640),(768,1024),(844,390),(1024,768),(1920,1000)):
        g=ctx(viewport={"width":w,"height":h})
        for u in("/","/work/fetching"):
            g.goto("http://127.0.0.1:8123"+u);print(w,u,"overflow",g.evaluate("document.documentElement.scrollWidth-innerWidth"),g.er)
        if w in(320,1024): 
            g.goto("http://127.0.0.1:8123/");g.evaluate("scrollTo({top:document.querySelector('#day').offsetTop+1700,behavior:'instant'})");g.wait_for_timeout(1200);g.screenshot(path=f"/tmp/t5_{w}.png")
            print("day pin fits:",g.evaluate("[document.querySelector('.day-pin').clientHeight,document.querySelector('.day-pin .wrap').offsetHeight]"))
    g=ctx(viewport={"width":390,"height":800},has_touch=True,is_mobile=True);g.goto("http://127.0.0.1:8123/");g.locator("#dog-btn").scroll_into_view_if_needed();g.locator("#dog-btn").tap();g.wait_for_timeout(9000);print("groomed:",g.inner_text("#dog-say"),g.locator("#pops li").count(),g.er);g.screenshot(path="/tmp/t6.png")
    g.locator("#dog-btn").tap();g.wait_for_timeout(400);print("again:",g.inner_text("#dog-btn"),g.locator("#pops li").count())
    y=g.evaluate("scrollY");c=g.context.new_cdp_session(g);c.send("Input.synthesizeScrollGesture",{"x":195,"y":400,"yDistance":-300});print("swipe over dog scrolls:",g.evaluate("scrollY")-y)
    for i in range(8):
        g.locator(f"#a{i}").tap();g.wait_for_timeout(250);assert g.locator(".annoy .chat:visible").count()==1
    print("chats ok",g.er)
    b.close()
from PIL import Image
f=Image.open("/tmp/t3f.png").convert("RGB")
W=Image.new("RGB",(390*3+20+900+330,1100),"red")
for i,x in enumerate(["/tmp/t1.png","/tmp/t2.png"]):W.paste(Image.open(x).convert("RGB"),(i*400,0))
W.paste(f.crop((0,900,390,2000)),(800,0));W.paste(Image.open("/tmp/t4.png").convert("RGB").resize((896,504)),(1200,0));W.paste(Image.open("/tmp/t5_1024.png").convert("RGB").resize((640,480)),(1200,510));W.paste(Image.open("/tmp/t5_320.png").convert("RGB"),(2100,0))
W.save("/tmp/t.png")
