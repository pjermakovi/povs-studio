import json
t=open('/home/claude/site/demo.tpl.html').read()
def out(f,title,ogt,og,cfg):
    s=t
    for a,b in (("%%TITLE%%",title),("%%OGT%%",ogt),("%%OG%%",og),("%%CFG%%",json.dumps(cfg,ensure_ascii=False))):s=s.replace(a,b)
    open('/tmp/pst/demo/'+f,'w').write(s)
out('groomer.html','Your salon | Booking sample','Your booking page, ready to try','og-demo.jpg',{})
out('precious-paws.html','Precious Paws | Booking sample','Precious Paws, booked online','og-precious-paws.jpg',dict(
 name="Precious Paws",area="Żejtun",owner="Jessica",tag="Pet grooming parlour by Jessica",phone="+356 7943 4831",
 css={"--ink":"#2b1319","--go":"#2b1319","--st":"#2b1319","--sb":"#2b1319","--s1":"#f8c6cf","--s2":"#c6e5f2","--s3":"#fbe796","--w1":"#fbdde2","--w2":"#dceff7","--w3":"#fdf2c4","--line":"#eadfe1","--mut":"#6f5a60","--hd":"Josefin","--hw":"500","--mw":"400","--ls":".14em","--tt":"uppercase"},
 h1="Book your pet's groom",lead="Pick a service and a time that suits you. Jessica has it in her calendar straight away.",szl="Your pet",sizes=["Small dog","Medium dog","Large dog","Cat"],
 svc=[["Full groom","Bath, dry, cut, nails and ears",120,[45,55,70,60]],["Bath and brush","Bath, dry and a good brush",75,[30,38,48,42]],["Deshedding","Gets the loose undercoat out",90,[35,45,60,45]],["Nail trim","In and out",15,[10,10,12,10]]],
 open=[8,19],sat=[8,18],closed=[0],hol=['12-25','1-1'],
 rule="Please come on time. We hold your visit for 10 minutes.",mail="Please come on time, or 10 minutes early if you can. We hold your visit for 10 minutes, after that it's cancelled."))
