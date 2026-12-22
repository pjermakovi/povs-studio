from playwright.sync_api import sync_playwright
open('/tmp/pst/_f.html','w').write('<meta charset=utf-8><style>@font-face{font-family:P;src:url(/fonts/pov-bagel.woff2)}body{font:110px/1.35 P;margin:20px;background:#fbe3b4;color:#17213a}</style>Per Visą Uodegą<br>Trys Taškiukai<br>aąeęėiįuųūsšzžcč<br>AĄEĘĖIĮUŲŪSŠZŽCČ<br>Ačiū, šuniukų kirpėja')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome");g=b.new_page(viewport={"width":1250,"height":800});g.goto("http://127.0.0.1:8123/_f.html");g.wait_for_timeout(500);g.screenshot(path="/tmp/f.png");b.close()
import os;os.remove('/tmp/pst/_f.html')
