import html,os
OUT="/tmp/pst/"
PAWI='<svg viewBox="0 0 64 64" fill="currentColor" aria-hidden="true"><path d="M32 33c9 0 18 9 18 18 0 7-6 9-10 8-3-1-5-2-8-2s-5 1-8 2c-4 1-10-1-10-8 0-9 9-18 18-18z"/><ellipse cx="11" cy="31" rx="6" ry="8.500" transform="rotate(-24 11 31)"/><ellipse cx="24" cy="15" rx="6.500" ry="9.500" transform="rotate(-8 24 15)"/><ellipse cx="41" cy="15" rx="6.500" ry="9.500" transform="rotate(8 41 15)"/><ellipse cx="53" cy="31" rx="6" ry="8.500" transform="rotate(24 53 31)"/></svg>'
BALL='<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="16" fill="#dcf14a"/><path d="M4.5 5c5.500 5.500 5.500 16.500 0 22M27.500 5c-5.500 5.500-5.500 16.500 0 22" fill="none" stroke="#fff" stroke-width="2.600"/></svg>'
WA="https://wa.me/37065814219?text=Hi%20Povilas!%20I%27d%20like%20a%20free%20preview%20for%20my%20salon"
import math,random
def paws(seed,n=16,x0=8,x1=92,col=None,op=None,turns=1.6):
    """a dog walked across this section: left and right prints along a wandering line"""
    r=random.Random(seed);o="";ph=r.random()*6
    f=lambda t:(x0+(x1-x0)*(.5+.5*math.sin(ph+t*turns*math.pi)),4+92*t)
    for i in range(n):
        t=(i+.5)/n;x,y=f(t);x2,y2=f(t+.01);dx=(x2-x)*13;dy=(y2-y)*8;a=math.degrees(math.atan2(dx,-dy));m=math.hypot(dx,dy) or 1;sd=1 if i%2 else -1
        o+=f'<i style="left:{x+sd*(-dy/m)*1.5:.1f}%;top:{y+sd*(dx/m)*1.8:.1f}%;--r:{a+r.uniform(-9,9):.0f}deg"></i>'
    st=(f"--pc:{col};" if col else "")+(f"--po:{op}" if op else "")
    return f'<div class="paws" aria-hidden="true"{f" style={chr(34)}{st}{chr(34)}" if st else ""}>{o}</div>'
def page(path,title,desc,body,og,js=True):
    url="https://www.povsstudio.com/"+path
    s=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Pov's Studio"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://www.povsstudio.com/img/{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#cdb8ff"><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/pov-bagel.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/site.css">
<script src="/js/gsap.min.js" defer></script><script src="/js/ScrollTrigger.min.js" defer></script><script src="/js/site.js" defer></script>{"<script src=/js/dog.js defer></script>" if not path else ""}</head><body>
{body}
</body></html>'''
    f=OUT+(path or "index")+".html"; os.makedirs(os.path.dirname(f),exist_ok=True); open(f,"w").write(s)
def nav(): return f'<nav class="wrap" aria-label="Main"><a class="logo" href="/">{PAWI}Pov\'s Studio</a><a class="hide-s" href="/#work">Salons</a><a class="hide-s" href="/#side">Your side</a><a class="hide-s" href="/#price">Price</a><a href="/#try">Try it</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></nav>'
FOOT='<footer><div class="wrap"><span>© 2026 Pov\'s Studio, Vilnius, Lithuania</span><a href="https://www.instagram.com/povs_studio/" target="_blank" rel="noopener">Instagram</a><a href="https://wa.me/37065814219" target="_blank" rel="noopener">WhatsApp +370 658 14219</a><a href="/privacy">Privacy</a></div></footer>'
def img(n,w,h,alt,lazy=True): return f'<img src="/img/{n}.webp" width="{w}" height="{h}" alt="{html.escape(alt)}"{" loading=lazy" if lazy else ""}>'
def phone(n,alt,cls="",w=439,h=899,lazy=True): return f'<div class="phone {cls}">{img(n,w,h,alt,lazy)}</div>'
D=lambda n,alt:f'<div class="screen">{img(n,1372,889,alt)}</div>'

SAL=[
 dict(k="purpi",name="PURPI",where="Vilnius, Lithuania",b="#221136",f="#fff",a="#cdb4f5",ab="#221136",url="https://purpigrooming.com",dom="purpigrooming.com",
  short="A busy salon with more than one groomer, where a poodle takes far longer than a pug. Clients pick the breed, the groomer and the time, and each groomer has their own length for every breed.",
  quote="Thank you, it was so nice how quickly and efficiently everything got done.",by="Greta, owner",shot="purpi-booking",ph="purpi-phone"),
 dict(k="fetching",name="Fetching Dog Grooming",where="Wexford, Ireland",b="#26121f",f="#fff",a="#ff8fc4",ab="#26121f",url="https://www.fetchingdoggrooming.com",dom="fetchingdoggrooming.com",
  short="Edie grooms on Saturdays only, so every slot counts. Clients choose the service, the dog's size and any spa extras, and only see the Saturdays that still have room.",
  quote="I can’t tell you how much this has made my life easier! Thank you so much",by="Edie, owner",shot="fetching-booking",ph="fetching-phone"),
 dict(k="per-visa-uodega",name="Per Visą Uodegą",where="Vilnius, Lithuania",b="#fbe3b4",f="#17213a",a="#17213a",ab="#fff",url="https://pervisauodega.lt",dom="pervisauodega.lt",
  short="Eglė's grooming studio. Prices sorted by breed, twelve common questions already answered, and a button on every service that opens her Salonradar calendar.",
  quote="",by="",shot="pvu-home",ph="pvu-phone"),
 dict(k="trys-taskiukai",name="Trys Taškiukai",where="Avižieniai, Lithuania",b="#ffd9e8",f="#3d0a22",a="#c4005a",ab="#fff",url="https://trystaskiukai.lt",dom="trystaskiukai.lt",
  short="My first salon, made for a groomer who works with my mum. Dogs, cats and spa treatments, with her own photos doing most of the talking.",
  quote="",by="",shot="tt-gallery",ph=None),
]
def salon(s):
    q=f'<blockquote>“{s["quote"]}”<cite>{s["by"]}</cite></blockquote>' if s["quote"] else ""
    if s["ph"]: sh=f'<div class="shots">{D(s["shot"],s["name"]+" website on a computer")}{phone(s["ph"],s["name"]+" website on a phone")}</div>'
    else: sh=f'<div class="screen">{img(s["shot"],1168,600,s["name"]+" website, photo gallery")}</div>'
    return f'''<article class="salon" style="--b:{s['b']};--f:{s['f']};--a:{s['a']};--ab:{s['ab']}"><div class="wrap"><div class="salon-t"><h3>{s['name']}</h3><span class="where">{s['where']}</span><p>{s['short']}</p>{q}<div class="btns"><a class="btn" href="/work/{s['k']}">What I built</a><a class="btn line" href="{s['url']}" target="_blank" rel="noopener">Open the site</a></div></div>{sh}</div></article>'''

MOM=[("09:20",9,"Bella is in the bath.","Sarah books Luna in for Thursday at 9:00."),
("10:45",11,"You're drying a doodle and can't hear a thing.","Mark books Max in for Thursday at 11:00."),
("12:30",12.5,"Lunch. A real one.","Aoife books Teddy in for Thursday at 12:30."),
("14:10",12.5,"You're scissoring around a wriggly Shih Tzu's eyes.","Aoife can't make Thursday after all. She cancels with the link in her email, and 12:30 is free again."),
("14:25",12.5,"Still scissoring.","John sees Thursday 12:30 is free and books Rocky in."),
("16:00",14.5,"Last nail trim of the day.","Lisa books Coco in for Thursday at 14:30."),
("22:40",15.5,"You're on the sofa.","Niamh books Milo in for 15:30. Thursday is full, and your phone never rang.")]
MOM[0]=("09:20",9,"Bella is in the bath.","Sarah books Luna from her desk.")
BK=[("Luna","Cavapoo, full groom",9,2,0,None),("Max","Labrador, bath and tidy",11,1,1,None),("Teddy","Cockapoo, full groom",12.5,2,2,3),("Rocky","Westie, took Teddy's cancelled time",12.5,2,4,None),("Coco","Pug, bath and tidy",14.5,1,5,None),("Milo","Shih Tzu, full groom",15.5,1.5,6,None)]
def t(x): return f"{int(x):02d}:{int(x%1*60):02d}"
mom="".join(f'<li data-at="{at}"><time>{c}</time><p><b>{a}</b> {b}</p></li>' for c,at,a,b in MOM)
bks="".join(f'<div class="bk{" alt" if i%2 else ""}{" gone" if o else ""}{" one" if l<=1 else ""}" data-in="{n}"{f" data-out={o} aria-hidden=true" if o else ""} data-len="{l}" style="top:{(s-9)/8*100}%;height:{l/8*100}%">{f'<div data-t="{t(s)} {nm}|{d}"></div>' if o else f"<div><b>{t(s)} {nm}</b>{d}</div>"}</div>' for i,(nm,d,s,l,n,o) in enumerate(BK))
hrs="".join(f'<i style="top:{i*12.5}%">{9+i}:00</i>' for i in range(9))

SW=[("5b3a5e","Plum"),("c2185b","Pink"),("0f766e","Teal"),("1d4ed8","Blue"),("b45309","Amber"),("1f2937","Charcoal")]
sw="".join(f'<label title="{n}"><input type="radio" name="c" value="{c}" aria-label="{n}"{" checked" if i==0 else ""}><span style="--c:#{c}"></span></label>' for i,(c,n) in enumerate(SW))
TAB=[("day","Today at a glance","Every dog in order, with the owner's number one tap away. Move or cancel a booking and the client gets an email."),
("add","Phone bookings go in too","Someone rings anyway? Add them yourself in a few taps. That time then disappears from the website, so nobody books over it."),
("days","You choose the days","Tap a day and type your hours. Any day you leave empty is closed. Taking two weeks off means doing nothing at all."),
("prices","Change prices yourself","New price, new service, longer groom. Change it on your phone and the website shows it straight away."),
("month","Every groomer in one calendar","Each groomer has a colour and their own hours, so you can see the whole month without asking anyone.")]
tabs="".join(f'<button role="tab" id="t{i}" aria-controls="side-panel" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" data-img="/img/admin-{k}.webp" data-alt="{a}, shown on a phone"><strong>{a}</strong><span>{b}</span></button>' for i,(k,a,b) in enumerate(TAB))
AN=[("The phone rings while a dog is on the table","They get a text with your booking link within seconds, so you don't lose them to the next salon.",[("ev","Missed call, 14:05"),("","Hi, it's The Happy Hound! There's a dog on my table right now. You can see free times and book here: yoursalon.ie/book"),("me","Oh handy, booked for Friday. Thanks!")]),
("“How much for a cockapoo?” at 11pm","An AI receptionist answers on WhatsApp and Instagram from your price list, and offers times that are really free. Anything unusual goes to you.",[("ev","Yesterday, 23:12"),("me","hiya how much for a cockapoo"),("","Hi! A full groom for a cockapoo is €55 to €65, depending on the coat. I have Thursday at 10:00 or Friday at 13:30. Want one of those?"),("me","friday pls"),("","Done! See you Friday at 13:30. What's your dog's name?")]),
("People forget to turn up","A text the day before and another on the morning. If they miss it anyway, they get a friendly message to pick a new time.",[("ev","Wednesday, 18:00"),("","Luna's groom is tomorrow at 10:00. Can't make it? Tap here to cancel, so another dog can have the time."),("me","Thanks, nearly forgot!")]),
("Someone cancels last minute","Everyone on your waiting list hears about it at once. The first to say yes gets it.",[("ev","Today, 11:20"),("","A time just opened up: today at 14:00. Reply YES if you want it."),("me","YES"),("","It's yours! See you and Teddy at 14:00.")]),
("Regulars forget to rebook","After six or seven weeks they get a nudge with their dog's name in it.",[("ev","7 weeks after the last groom"),("","Bella must be getting fluffy by now! Want to book her in? Here are the free times: yoursalon.ie/book"),("me","She looks like a mop haha. Booked!")]),
("Everyone comments “price?”","They comment, and your price list lands in their messages by itself.",[("ev","Comment on your photo: “price?”"),("","Hi! Here's the full price list, and you can book from the same page: yoursalon.ie/prices"),("me","Perfect, thank you")]),
("You never have time to ask for reviews","A short thank-you after each groom, with a link to your Google page.",[("ev","Today, 17:30"),("","Thanks for bringing Max in today! If you have a minute, a Google review really helps a small salon like mine: yoursalon.ie/review"),("me","Of course, he looks great!")]),
("New dogs turn up and you know nothing","They answer a few questions before the first visit, and you read it before the dog walks in.",[("ev","Before the first visit"),("","Rocky's first visit is on Friday! How old is he, are his vaccinations done, and is there anything he hates?"),("me","3, all done, and the hairdryer")])]
antabs="".join(f'<button role="tab" id="a{i}" aria-controls="an-panel" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}"><strong>{a}</strong><span>{b}</span></button>' for i,(a,b,_) in enumerate(AN))
chats="".join(f'<div class="chat"{"" if i==0 else " hidden"}><header>The Happy Hound</header><div>'+"".join(f'<p{f" class={k}" if k else ""}>{t}</p>' for k,t in m)+"</div></div>" for i,(_,_,m) in enumerate(AN))
FAQ=[("My dogs all take different lengths of time. Does that work?","Yes, that's the main thing I built it around. You set how long each service takes for each size or breed, and clients only see times where the whole groom fits. If you know a dog needs longer, you can change that one booking."),
("I like talking to new clients first.","Keep doing it. New dogs can still ring you, and you add them yourself. You can also send the booking link only to your regulars."),
("Do I need a website already?","No. The booking page works on its own, and you can link it from Facebook, Instagram, Google or a WhatsApp message. If you do have a website, I add the booking to it."),
("Do my clients have to download an app?","No. It opens like any web page. They pick a time and get an email with the details and a link to cancel."),
("Is there really no monthly fee?","Really. You pay me once, and I cover the hosting and the emails from then on. The only yearly bill you could get is for your own web address, around €15, and only if you want one. Extras like text messages or an AI receptionist do cost something to run. That's paid to the company behind them, and only if you want them."),
("Who pays for the hosting?","I do, it's part of the price. That covers keeping your page online, storing your bookings and sending the emails. You won't get a bill for any of it."),
("What's mine, and what if we stop working together?","Your photos, your texts, your client list and your bookings are yours. Ask any time and I'll send you the bookings and clients as a file you can open in Excel. If I ever had to stop running the booking pages, I'd tell you well ahead, send you everything and help you move."),
("What if I need something changed later?","Message me on WhatsApp. Fixes are always free, and so are small changes like a price, a photo, a sentence or new opening hours. If you'd like something new built, you get a price from me first.")]
faq="".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ)

home=f'''<header class="top fur">{nav()}
<div class="wrap hero"><div class="hero-t"><h1>Your clients book online. You keep grooming.</h1><p class="lead">I build booking pages and websites for dog groomers in Ireland, the UK and Lithuania. You see yours before you pay anything.</p><div class="btns"><a class="btn" href="#try">See it with your name</a><a class="btn line" href="#work">Look at real salons</a></div>
<div class="sign"><img src="/me.webp" width="58" height="58" alt=""><span>I'm Povilas. I build every one myself,<br>and you talk to me, not a support desk.</span></div></div>
<div class="dog"><canvas id="dog" width="640" height="680" role="img" aria-label="Biscuit, a very shaggy dog on a grooming table"></canvas><ul class="pops" id="pops" aria-live="polite"></ul><div class="dog-c"><p id="dog-say">Go on, give Biscuit a trim. Drag the clippers over him.</p><button id="dog-btn" type="button">Groom him for me</button></div></div></div></header>
<main>
<section class="day" id="day"><div class="day-run"><div class="day-pin has-paws">{paws(3,18,op=".13",col="#ff5b9c")}<div class="wrap day-grid"><div class="day-t"><h2>While you groom on Wednesday, Thursday fills up</h2><ol class="mom">{mom}</ol></div>
<div class="diary"><h3>Thursday <span id="free">Full</span></h3><div class="hours">{hrs}{bks}<div class="ball" aria-hidden="true">{BALL}</div></div></div></div></div></div></section>
<section id="work"><div class="wrap pad" style="padding-bottom:clamp(40px,6vw,72px)"><h2>Four salons, four different problems</h2><p class="lead mut" style="margin-top:20px">All four are live. Open them on your phone and poke around.</p></div>{"".join(salon(s) for s in SAL)}</section>
<section class="try pad fur has-paws" id="try">{paws(8,16,op=".2",col="#fff")}<div class="wrap try-g"><div class="try-t"><h2>Now try it with your name on it</h2><form id="try-f"><label class="fld">Salon name<input name="s" maxlength="60" placeholder="The Happy Hound" autocomplete="organization"></label><label class="fld">Town<input name="a" maxlength="40" placeholder="Kinsale" autocomplete="address-level2"></label><fieldset class="sw"><legend>Your colour</legend>{sw}</fieldset><div class="btns"><a class="btn" id="try-wa" href="{WA}" target="_blank" rel="noopener">Send this to Povilas</a><a class="btn line" id="try-full" href="/demo/groomer#book">Open full screen</a></div></form><small>This is a demo with example prices and hours, so nothing gets booked. Yours would have your own services, photos and working days.</small></div>
<div class="phone"><iframe id="try-frame" data-src="/demo/groomer#book" title="Booking page demo with your salon name"></iframe></div></div></section>
<section class="pad has-paws" id="side">{paws(5,16)}<div class="wrap"><h2>And this is your side of it</h2><div class="side-g"><div class="tabs" role="tablist" aria-orientation="vertical" aria-label="What the groomer sees">{tabs}</div><div role="tabpanel" id="side-panel" aria-labelledby="t0"><div class="phone"><img id="side-img" src="/img/admin-day.webp" width="600" height="1231" alt="Today at a glance, shown on a phone" loading="lazy"></div><p class="cap" style="text-align:center;margin-top:16px">Example salon with made-up clients</p></div></div></div></section>
<section class="annoy pad fur has-paws" id="extras">{paws(17,18,op=".5",col="#ffc21f")}<div class="wrap"><h2>What annoys you most?</h2><p class="lead opt"><strong>Optional extras.</strong> Not part of the €300 or €650, added only if you ask.</p><div class="side-g"><div class="tabs" role="tablist" aria-orientation="vertical" aria-label="Things that can run by themselves">{antabs}</div><div role="tabpanel" id="an-panel" aria-labelledby="a0"><div class="phone">{chats}</div></div></div><p class="note">Online booking and email reminders are already in the price. The extras here are built for your salon when you ask, so pick the one that would save you the most time and I'll give you a price before I start.</p></div></section>
<section class="pad"><div class="wrap"><h2>How it goes</h2><ol class="steps"><li><h3>You send me your prices</h3><p class="mut">A photo of your price list is enough.</p></li><li><h3>I make your preview</h3><p class="mut">It takes a couple of days and costs nothing.</p></li><li><h3>You pick it apart</h3><p class="mut">Colours, wording, times. Tell me on WhatsApp and I change it.</p></li><li><h3>You pay and it goes live</h3><p class="mut">If you don't like it, you don't pay.</p></li></ol><div class="after" id="after"><h3>After you pay</h3><ul><li>Your page goes live, on your own web address if you want one.</li><li>I show you how to add, move and cancel bookings on your phone.</li><li>We put the link on your Facebook, Instagram and Google.</li><li>Something breaks or needs changing? Message me. Fixes and small changes are free, bigger new things get a price first.</li></ul></div></div></section>
<section class="price pad fur has-paws" id="price">{paws(21,16,op=".3",col="#ff7fb2")}<div class="wrap"><h2>Pay once. No monthly fee.</h2><div class="plans"><div class="plan"><h3>Online booking</h3><span class="n">€300 <small>one time</small></span><ul><li>Booking page with your name, colours and prices</li><li>Your own calendar on your phone</li><li>Several groomers, each with their own hours</li><li>Emails to clients: booked, moved, cancelled and a reminder the day before</li><li>Link it from Facebook, Instagram, Google or your website</li><li>Hosting and all the booking emails included</li><li>Fixes and small changes free: prices, texts, photos, opening hours</li></ul></div>
<div class="plan"><h3>Website with booking</h3><span class="n">€650 <small>and up, one time</small></span><ul><li>Everything in online booking</li><li>A full website with your photos and price list</li><li>Reviews, common questions, map and opening hours</li><li>Set up so Google can find you</li><li>More than one language if you need it</li></ul></div></div>
<div class="extra"><div><h3>Things I can add</h3><p>Card deposits when someone books, text reminders, an AI receptionist, a waiting list and <a href="#extras">the rest of the list above</a>. You get a price before I start.</p></div><div><h3>What it doesn't include</h3><p>Your own web address costs around €15 a year. Card payments and text messages have small fees that go to the card or text company, and an AI receptionist has a running cost too. I'll tell you exactly how much before you say yes.</p></div></div></div></section>
<section class="pad" id="about"><div class="wrap about"><img src="/me-hero.webp" width="512" height="640" alt="Povilas" loading="lazy"><div><h2>Hi, I'm Povilas</h2><p>I'm from Vilnius, Lithuania, and I build booking pages and websites for dog groomers. My first salon website was for a groomer who works with my mum, and I've made more since.</p><p>What I learned from them: nobody wants more software. They want the phone to stop ringing while there's a wet dog on the table.</p><p>It's just me, so when you write, I'm the one who answers. If you'd like to check I'm real, ask any of the salons above.</p><a class="btn dark" href="{WA}" target="_blank" rel="noopener">Message me on WhatsApp</a></div></div></section>
<section class="faq pad fur has-paws">{paws(13,14,op=".13")}<div class="wrap"><h2>Things groomers ask me</h2><div>{faq}</div></div></section>
<section class="end pad has-paws" id="contact">{paws(30,14,op=".28",col="#8a63e6",turns=1)}<div class="wrap"><h2>Send me your salon's name. I'll make you a preview.</h2><p class="lead">It's free, and if it's not for you, just say so.</p><a class="btn" href="{WA}" target="_blank" rel="noopener">Message Povilas on WhatsApp</a></div></section>
</main>{FOOT}'''
page("","Online booking for dog groomers | Pov's Studio","Your clients book online while you groom. Try it with your own salon name, see it before you pay, and pay once with no monthly fee.",home,"og-home.jpg")

def row(h,ps,im,flip=False,ph=False,cap=""):
    return f'<div class="rowx{" ph" if ph else ""}{" flip" if flip else ""}"><div><h2>{h}</h2>{"".join(f"<p>{p}</p>" for p in ps)}</div><figure>{im}{f"<figcaption class=cap style=margin-top:14px;text-align:center>{cap}</figcaption>" if cap else ""}</figure></div>'
adm=lambda n,a:phone("admin-"+n,a,"",600,1231)
EX="Same calendar, shown with made-up clients"
CASE={
"purpi":dict(lead="A salon with several groomers and more than 46 breeds on the price list. The booking had to know who does what, and how long it takes them.",
 facts=[("Where","Vilnius, Lithuania"),("Made","Website, booking system, price finder"),("Languages","Lithuanian and English"),("Live at","purpigrooming.com")],
 rows=[row("Every groomer is faster at something",["One groomer might need two hours for a poodle while another needs three. So the length isn't set per service, it's set per groomer and per breed.","If a groomer doesn't do a certain breed, clients simply can't pick them for it."],phone("purpi-phone","PURPI booking form on a phone"),ph=True),
 row("No awkward gaps in the day",["Let clients choose any time they like and you end up with empty minutes between dogs that nobody can use. Here, once a day has a booking, the next times offered sit right next to it.","The day fills up in one block, the way you'd plan it yourself in a paper diary."],phone("admin-day","Day view of the calendar","",600,1231),flip=True,ph=True,cap=EX),
 row("“How much for my dog?”",["Every groomer knows that message. PURPI has a search box for it: type the breed, see the price, book.","It covers more than 46 breeds, plus mixed breeds by weight."],phone("purpi-phone-prices","Price search by breed on a phone"),ph=True),
 row("The dogs sell the salon",["The salon's photos are great, so the gallery is big and the text around it is short. Right after it comes a button to book."],D("purpi-gallery","Gallery of groomed dogs on the PURPI website"),flip=True)],
 quote=("Thank you, it was so nice how quickly and efficiently everything got done. Happy to write a proper recommendation any time :)","Greta, owner of PURPI")),
"fetching":dict(lead="Edie grooms in Wexford on Saturdays only. With so few slots, the booking page has to be quick and hard to get wrong.",
 facts=[("Where","Wexford, Ireland"),("Made","Website, booking system, spa extras"),("Open","Saturdays, 9 to 5"),("Live at","fetchingdoggrooming.com")],
 rows=[row("Size first, then the price",["Clients tap the service and the dog's size, and see the price and how long it takes before they pick a day.","Spa extras like a milk bath or nail polish are one tap each, and the price adds up as you go."],phone("fetching-phone-form","Choosing service, size and extras on a phone","",444,912),ph=True),
 row("Only Saturdays, and only free ones",["The calendar doesn't show a wall of greyed-out weekdays. It shows the next Saturdays with room, and that's it."],D("fetching-booking","Fetching Dog Grooming booking form with the next free Saturdays"),flip=True),
 row("Her prices, changed by her",["Edie can change a price, add a service or close a day from her phone. The website updates straight away."],phone("admin-prices","Prices and services screen on a phone","",600,1231),ph=True),
 row("Pink, because the salon is",["There's a neon “So Fetch” sign on Edie's wall. The website borrows it, along with the pink and her own photos, so it looks like the place you're about to walk into."],D("fetching-services","Services with photos of dogs under the neon sign"),flip=True)],
 quote=("Thank you for being so helpful and clear, this was the best investment for my business in years!","Edie, owner of Fetching Dog Grooming"),
 msgs=f'<figure class="msgs">{img("edie-messages",1104,236,"WhatsApp messages from Edie: You’re a superstar. I can’t tell you how much this has made my life easier! Thank you so much. I really love the website so much it is the beginning of something amazing!")}<figcaption>Edie on WhatsApp, 22 December</figcaption></figure>'),
"per-visa-uodega":dict(lead="Eglė worked in three other salons before opening her own. The website is warm, simple and easy to find your way around, like a small studio should be.",
 facts=[("Where","Vilnius, Lithuania"),("Made","Website, price list, common questions"),("Language","Lithuanian"),("Live at","pervisauodega.lt")],
 rows=[row("Prices you can find in five seconds",["Everything is grouped by breed: shepherds, bichons, poodles, terriers. Find your dog, see the number."],f'<div class="screen">{img("pvu-prices",1280,750,"Price list grouped by breed")}</div>'),
 row("Twelve questions, already answered",["Can I stay with my dog? What if he's nervous? What if I'm late? Clients can read the answers before they ever ring."],phone("pvu-phone","Per Visą Uodegą website on a phone","",445,912),flip=True,ph=True),
 row("Straight to her booking calendar",["The salon takes bookings through Salonradar, so the website works with that. The button sits at the top of the page and on every service, and goes straight there."],D("pvu-home","Per Visą Uodegą home page with a booking button"))],quote=None),
"trys-taskiukai":dict(lead="The first salon website I ever made, for a groomer who works with my mum. It's a few years old now and still doing its job.",
 facts=[("Where","Avižieniai, near Vilnius"),("Made","Website, price list, gallery"),("Salon since","2018"),("Live at","trystaskiukai.lt")],
 rows=[row("Dogs, cats and a spa",["The salon also grooms cats without sedation and does ozone baths and teeth cleaning. Each has its own section, so nobody has to guess whether it's possible."],f'<div class="screen">{img("tt-home",1168,750,"Trys Taškiukai home page")}</div>'),
 row("Real dogs from the real table",["No stock photos in the gallery. Every dog here was groomed on that table.","Instagram, Facebook and TikTok sit in the menu, one tap away."],f'<div class="screen">{img("tt-gallery",1168,600,"Gallery of groomed dogs")}</div>',flip=True)],quote=None)}
for i,s in enumerate(SAL):
    c=CASE[s["k"]]; n=SAL[(i+1)%4]
    fx="".join(f"<div><dt>{a}</dt><dd>{f'<a href={s[chr(117)+chr(114)+chr(108)]} target=_blank rel=noopener>{b}</a>' if a=='Live at' else b}</dd></div>" for a,b in c["facts"])
    q=f'<section class="saying pad"><div class="wrap"><blockquote>“{c["quote"][0]}”<cite>{c["quote"][1]}</cite></blockquote>{c.get("msgs","")}</div></section>' if c["quote"] else ""
    body=f'''<header class="case-top fur" style="--b:{s['b']};--f:{s['f']};--a:{s['a']};--ab:{s['ab']}">{nav()}<div class="wrap case-h"><div><h1>{s['name']}</h1><p class="lead">{c['lead']}</p><a class="btn" href="{s['url']}" target="_blank" rel="noopener">Open the site</a></div><dl class="facts">{fx}</dl></div></header>
<main><section class="pad has-paws">{paws(i+40,34,op=".11",turns=5)}<div class="wrap rows">{"".join(c['rows'])}</div></section>{q}
<section class="end pad has-paws">{paws(60,14,op=".28",col="#8a63e6",turns=1)}<div class="wrap"><h2>Want to see yours?</h2><p class="lead">Type in your salon's name and try the booking page with it.</p><div class="btns"><a class="btn" href="/#try">See it with your name</a><a class="btn line" href="/work/{n['k']}">Next: {n['name']}</a></div></div></section></main>{FOOT}'''
    page("work/"+s["k"],f"{s['name']} | Pov's Studio",html.escape(c["lead"]),body,f"og-{s['k']}.jpg")
PV=[("The short version",["This website has no tracking, no ads and no cookies. I only know about you if you message me, or if I messaged you first."]),
("If you message me",["I see your number or username and whatever you write. I use it to answer you, make your preview and build your booking page. WhatsApp and Instagram belong to Meta, so their privacy rules apply there too.","If nothing comes of it, ask me to delete the chat and I will."]),
("If I messaged you first",["I found your salon's number on your public Google or Facebook page, and I wrote because I build booking pages for groomers. Tell me you're not interested and I won't write again. Ask, and I'll delete your number too."]),
("When you try the demo",["Nothing gets booked and nothing you type into the demo booking form is sent or saved. The salon name, town and colour go into the link, so the page can show them. If you send me that link, I see them."]),
("Visiting the site",["The site is hosted by Vercel. Like any host, it keeps short technical logs, such as your IP address and which page was opened, to keep the site running and safe."]),
("Your salon's clients",["When a client books, the booking page asks for what the salon needs: usually a name, a phone number, an email, the dog and any notes. That information belongs to the salon, and the salon decides how it's used. I keep the system running for them, and I don't sell the details or use them for anything of my own.","Booked with one of these salons and want your details changed or deleted? Ask the salon. If you're not getting an answer, message me and I'll help them do it.","If you're a salon: before your page goes live, ask me for the list of companies that store or send the data, and we'll add a privacy note to your page."]),
("Your rights",["You can ask what I have about you, have it corrected or have it deleted. If you think I've handled it badly, you can complain to the data protection authority in your country. In Lithuania that's the State Data Protection Inspectorate, vdai.lrv.lt."]),
("Who I am",["Povilas, Pov's Studio, Vilnius, Lithuania. The quickest way to reach me is WhatsApp, +370 658 14219."])]
page("privacy","Privacy | Pov's Studio","What Pov's Studio knows about you, in plain English. No tracking, no ads, no cookies.",f'''<header class="case-top fur" style="--b:#cdb8ff;--f:#2a1250;--a:#2a1250;--ab:#fff">{nav()}<div class="wrap pv-h"><h1>Privacy, in plain English</h1><p class="lead">Last updated 22 December 2026</p></div></header>
<main><section class="pad has-paws">{paws(71,20,op=".1",turns=3)}<div class="wrap pv">{"".join(f"<div><h2>{h}</h2><div>"+"".join(f"<p>{p}</p>" for p in ps)+"</div></div>" for h,ps in PV)}</div></section></main>{FOOT}''',"og-home.jpg")
open(OUT+"favicon.svg","w").write(PAWI.replace("<svg ",'<svg xmlns="http://www.w3.org/2000/svg" ').replace("currentColor","#6b3fd1"))
