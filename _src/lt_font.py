"""adds Lithuanian letters to Bagel Fat One (OFL) from its own parts"""
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
import copy
S='/home/claude/site/node_modules/@fontsource/bagel-fat-one/files/bagel-fat-one-latin-400-normal.woff2'
f=TTFont(S);c=f.getBestCmap();gs=f.getGlyphSet()
def B(n):
    b=BoundsPen(gs);gs[n].draw(b);return b.bounds
print({k:(B(c[ord(k)]),gs[c[ord(k)]].width) for k in "aceiuszACEIUSZ.ˆ¯éÉâ" if ord(k) in c})
new={}
def make(ch,base,parts,name):
    p=TTGlyphPen(None);q=Cu2QuPen(p,1.0,reverse_direction=False)
    r=DecomposingRecordingPen(gs);gs[base].draw(r);r.replay(p)
    for fn in parts:fn(p,q)
    new[ch]=(name,p.glyph(),gs[base].width)
def comp(src,m):
    def d(p,q):
        r=DecomposingRecordingPen(gs);gs[src].draw(r);r.replay(TransformPen(p,m))
    return d
def flat(src,cx,bottom,w=None,h=None,flip=False):
    b=B(src);sx=(w/(b[2]-b[0])) if w else 1;sy=(h/(b[3]-b[1])) if h else 1
    if flip:sy=-sy
    ox=cx-sx*(b[0]+b[2])/2;oy=bottom-(sy*b[3] if flip else sy*b[1])
    return comp(src,(sx,0,0,sy,ox,oy))
def ogonek(rx,k=1.0):
    # a fat hook hanging from the right foot of the letter, clockwise like the font's outer contours
    def d(p,q):
        X=lambda x:rx+x*k;Y=lambda y:y*k
        q.moveTo((X(-150),Y(40)));q.lineTo((X(-10),Y(40)))
        q.curveTo((X(-62),Y(-8)),(X(-92),Y(-52)),(X(-84),Y(-82)))
        q.curveTo((X(-78),Y(-108)),(X(-42),Y(-106)),(X(-14),Y(-98)))
        q.curveTo((X(14),Y(-90)),(X(26),Y(-122)),(X(20),Y(-152)))
        q.curveTo((X(14),Y(-182)),(X(-30),Y(-204)),(X(-84),Y(-202)))
        q.curveTo((X(-158),Y(-198)),(X(-204),Y(-152)),(X(-204),Y(-92)))
        q.curveTo((X(-204),Y(-36)),(X(-180),Y(6)),(X(-150),Y(40)));q.closePath()
    return d
dot=c[ord('.')];cir=c.get(0x2c6) or 'circumflex';mac=c[0xaf]
print('signs',B(dot),B(cir),B(mac))
top={ch:B(c[ord(ch)])[3] for ch in "eEsScCzZuU"}
mid=lambda ch:(B(c[ord(ch)])[0]+B(c[ord(ch)])[2])/2
gap=36
for ch,b,n in (("š","s","scaron"),("č","c","ccaron"),("ž","z","zcaron"),("Š","S","Scaron"),("Č","C","Ccaron"),("Ž","Z","Zcaron")):
    make(ch,c[ord(b)],[flat(cir,mid(b),top[b]+gap,flip=True)],n)
for ch,b,n in (("ė","e","edotaccent"),("Ė","E","Edotaccent")):make(ch,c[ord(b)],[flat(dot,mid(b),top[b]+gap)],n)
for ch,b,n in (("ū","u","umacron"),("Ū","U","Umacron")):make(ch,c[ord(b)],[flat(mac,mid(b),top[b]+gap)],n)
for ch,b,n,dx in (("ą","a","aogonek",-6),("ę","e","eogonek",-70),("į","i","iogonek",10),("ų","u","uogonek",-6),("Ą","A","Aogonek",0),("Ę","E","Eogonek",-6),("Į","I","Iogonek",10),("Ų","U","Uogonek",-120)):
    make(ch,c[ord(b)],[ogonek(B(c[ord(b)])[2]+dx)],n)
order=f.getGlyphOrder()
for ch,(n,g,w) in new.items():
    if n in f['glyf'].glyphs:continue
    f['glyf'][n]=g;g.recalcBounds(f['glyf']);f['hmtx'][n]=(w,g.xMin)
    for t in f['cmap'].tables:
        if t.isUnicode():t.cmap[ord(ch)]=n
for r in f['name'].names:
    if r.nameID in(1,3,4,6,16):f['name'].setName('PovBagel-Regular' if r.nameID==6 else 'Pov Bagel',r.nameID,r.platformID,r.platEncID,r.langID)
f['hhea'].descent=min(f['hhea'].descent,-210) if False else f['hhea'].descent
for t in('fpgm','prep','cvt ','gasp'):
    if t in f:del f[t]
f['post'].formatType=3.0
f.flavor='woff2';f.save('/tmp/pst/fonts/pov-bagel.woff2')
