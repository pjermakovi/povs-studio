import sys
from playwright.sync_api import sync_playwright
from data import S
from PIL import Image
import io
ks=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else list(S)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':390,'height':844});er=[]
    g.on('console',lambda m:er.append(m.text) if m.type=='error' else None);ims=[]
    for k in ks:
        g.goto(f'http://127.0.0.1:8123/p/{S[k]["slug"]}.html');g.wait_for_timeout(250)
        ims.append(Image.open(io.BytesIO(g.screenshot(full_page=sys.argv[1]=='full'))))
        w=g.evaluate('document.documentElement.scrollWidth');
        if w>390:print(k,'overflow',w)
    b.close()
H=max(i.height for i in ims);W=Image.new('RGB',(400*len(ims),H),'#888')
for n,i in enumerate(ims):W.paste(i,(400*n,0))
W.save('/tmp/sheet.png');print(W.size,er[:3])
