import json
t=open('/home/claude/site/demo.tpl.html').read()
def out(f,title,ogt,og,cfg):
    s=t
    for a,b in (("%%TITLE%%",title),("%%OGT%%",ogt),("%%OG%%",og),("%%CFG%%",json.dumps(cfg,ensure_ascii=False))):s=s.replace(a,b)
    open('/tmp/pst/demo/'+f,'w').write(s)
out('groomer.html','Your salon | Booking sample','Your booking page, ready to try','og-demo.jpg',{})
out('precious-paws.html','Precious Paws | Booking sample','Precious Paws, booked online','og-precious-paws.jpg',dict(
 name="Precious Paws",area="Żejtun",owner="Jessica",cats=True,color="a8475f",tel="7900 0000",
 css={"--ink":"#2b1319","--b1":"#f6b9c4","--b2":"#bfe2f1","--b3":"#fbe58c","--acc2":"#fdeef1","--line":"#f1e2e5","--mut":"#74585f","--hd":"Josefin","--hw":"500","--mw":"400","--ls":".12em","--tt":"uppercase"},
 h1="Your pet's next groom, booked in a minute",intro="Dogs and cats, from the smallest to the large breeds. Pick a time that suits you and Jessica has it in her calendar straight away.",
 open=[8,19],sat=[8,18],closed=[0],hol=['12-25','1-1'],
 rule="Please come on time. We can hold your visit for 10 minutes, after that it's cancelled.",mail="We can hold your visit for 10 minutes, so come a little early if you can.",
 t2="Your 10-minute rule, on every email",p2="It's on the last step before booking, in the confirmation and in the reminder the day before. You don't have to say it again."))
