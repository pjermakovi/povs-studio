import re,html,os,sys
from PIL import Image,ImageFilter
from data import S
OUT='/tmp/pst/p';os.makedirs(OUT+'/img',exist_ok=True)
D='/tmp/claude-tool-results/402cf089-019d-5872-9ebc-b62a427151db/mcp-claude-in-chrome-blob-'
a=Image.open(D+'1798058324717-m5n7cw-3317bd9c.png').convert('RGB').crop((60,30,1400,712));a.save('img/improve_logo.png')
b=Image.open(D+'1798058324719-a8rmdt-f61e18fc.png').convert('RGB');b.crop((8,6,680,742)).save('img/improve_ba1.png');b.crop((790,2,1562,716)).save('img/improve_ba2.png')
T=open('tpl.html').read()
DN=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];FN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
def im(k,i,slug,w=None):
    n=i if isinstance(i,str) else f'{k}{i}';p=Image.open(f'img/{n}.png').convert('RGB');o=f'{slug}-{n}.webp';p.save(f'{OUT}/img/{o}',quality=86,method=5);return '/p/img/'+o
import datetime
for k,d in S.items():
    c=d['c'];dark=k=='kiss';v={'bg':c['bg'],'ink':c['ink'],'pn':c['pn'],'on':c['on'],'cta':c['cta'],'cton':c['cton'],'acc':c['acc'],'acon':c['acon'],'soft':c['soft'],'mut':c['mut'],'hs':d['hs'],'lh':d['lh'],
      'card':'#fff','cink':'#17140a' if dark else c['ink'],'smut':c['mut'],'cta2':c['acc'],'cton2':c['acon'],'ft':c['pn'] if dark else c['ink'],'ftc':c['on'] if dark else c['bg']}
    for x in('sign','signon','line'):
        if x in c:v[x]=c[x]
    if k=='dhc':v['tt']='uppercase'
    hero=im(k,d['hero'],d['slug']);logo=d.get('logo') and im(k,d['logo'],d['slug'])
    rate=f'<div class="rt"><b>{d["rt"]}</b> ★<br>{d["rc"]} Google reviews</div>'
    go=f'<p>{d["sub"]}</p><div class="go"><button class="bt" type="button" data-go id="hb">Book a visit</button>{rate}</div>'
    if d['kind']=='poster':
        h1=f'<h1><img src="{logo}" alt="{d["n"]}"></h1>' if logo else f'<h1>{d["h"]}</h1>'
        H=f'<div class="hero poster"><div class="ph"><img src="{hero}" alt="" style="object-position:{d["hp"]}"></div><div class="in"><div class="edge e-{d["edge"]}"></div>{h1}{go}</div></div>'
    else:
        sm=f'<small>{d["small"]}</small>' if d.get('small') else ''
        H=f'<div class="hero shop"><div class="cor"></div><div class="sign"><h1>{d["h"]}{sm}</h1></div><div class="win"><div><img src="{hero}" alt="" style="object-position:{d["hp"]}"></div></div><div class="in">{go}</div></div>'
    gal=''.join(f'<div><img src="{im(k,g[0],d["slug"])}" alt="" style="object-position:50% {g[1]}%"></div>' for g in [x if isinstance(x,tuple) else (x,50) for x in d['gal']])
    days=[];x=datetime.date(2027,1,4)
    while len(days)<4:
        x+=datetime.timedelta(1);w=(x.weekday()+1)%7
        if w in d['days']:days.append(x)
    dy=''.join(f'<button type="button" data-d="{FN[(x.weekday()+1)%7]} {x.day}">{DN[(x.weekday()+1)%7]}<b>{x.day}</b></button>' for x in days)
    tm=''.join(f'<button type="button"{" disabled" if i==1 else ""}>{t}</button>' for i,t in enumerate(d['t']))
    hrs='<dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in d['hours'])+'</dl>' if d['hours'] else ''
    r={'N':d['n'],'SLUG':d['slug'],'F':d['f'],'FW':'200 800' if 'bricolage' in d['f'] else str(d['w']),'W':str(d['w']),'VARS':';'.join(f'--{a}:{b}' for a,b in v.items()),'R':str(d['r']),'MK':f'<img src="{logo}" alt="{d["n"]}">' if logo else d['n'],
       'HERO':H,'GT':d['gt'],'GAL':gal,'G1':'672/736' if k=='improve' else '5/4','G2':'1/1' if k=='improve' else '4/5','FU':'Mayara comes to you' if k=='besties' else 'Find us','Q':d['q'],'QN':d['qn'],'RT':d['rt'],'RC':str(d['rc']),'SV':''.join(f'<button type="button">{s}</button>' for s in d['sv']),'DY':dy,'TM':tm,'HRS':hrs,'AD':d['ad'],'PH':d['ph']}
    t=T
    for a,b in r.items():t=t.replace('%%'+a+'%%',b)
    assert '%%' not in t,re.findall('%%.{0,12}',t)
    open(f'{OUT}/{d["slug"]}.html','w').write(t)
print(len(S),sum(os.path.getsize(f'{OUT}/img/{f}') for f in os.listdir(OUT+'/img'))//1024,'KB')
