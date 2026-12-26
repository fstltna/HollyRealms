#!/usr/bin/env python3
"""Draws every picture and synthesises every sound in data/ for HollyRealms.
Needs: pip install cairocffi    (only required if you want to change the art)"""
import cairocffi as C, math, random, os, wave, struct
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data'); os.makedirs(D,exist_ok=True)
SERIF='DejaVu Serif'; SANS='DejaVu Sans'
def rgb(h,a=1): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))+(a,)
def surf(w,h):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h); return s,C.Context(s)
def save(s,n): s.write_to_png(os.path.join(D,n))
def poly(c,p,col,a=1):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgba(*rgb(col,a)); c.fill()
def circ(c,x,y,r,col,a=1): c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgba(*rgb(col,a)); c.fill()
def rect(c,x,y,w,h,col,a=1): c.rectangle(x,y,w,h); c.set_source_rgba(*rgb(col,a)); c.fill()
def rr(c,x,y,w,h,r):
    c.new_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def grad(c,x,y,w,h,a,b):
    g=C.LinearGradient(0,y,0,y+h); g.add_color_stop_rgba(0,*rgb(a)); g.add_color_stop_rgba(1,*rgb(b)); c.rectangle(x,y,w,h); c.set_source(g); c.fill()
def line(c,p,col,w,a=1):
    c.new_path(); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*rgb(col,a)); c.stroke()
def text(c,s,x,y,size,col,face=SANS,bold=True,a=1):
    c.select_font_face(face,0,1 if bold else 0); c.set_font_size(size); e=c.text_extents(s)
    c.move_to(x-e[4]/2,y); c.set_source_rgba(*rgb(col,a)); c.show_text(s); return e[4]
def tw(c,s,size,face=SANS,bold=True):
    c.select_font_face(face,0,1 if bold else 0); c.set_font_size(size); return c.text_extents(s)[4]
def hill(c,w,h,base,amp,ph,col,f=1.0):
    p=[(0,h)]+[(x,base-amp*math.sin(ph+f*x*math.pi*2/w)) for x in range(0,int(w)+2,2)]+[(w,h)]; poly(c,p,col)
def castle(c,x,y,s,col,win='#ffd98a'):
    "castle standing on (x,y), unit s"
    for dx,ww,hh in((-1.5,.8,2.2),(1.5,.8,2.2),(0,1.1,3.2)):
        rect(c,x+(dx-ww/2)*s,y-hh*s,ww*s,hh*s,col); poly(c,[(x+(dx-ww*.72)*s,y-hh*s),(x+(dx+ww*.72)*s,y-hh*s),(x+dx*s,y-(hh+1.3)*s)],col)
    rect(c,x-1.6*s,y-1.3*s,3.2*s,1.3*s,col)
    for dx,yy in((-1.5,1.7),(1.5,1.7),(0,2.5)): rect(c,x+(dx-.12)*s,y-yy*s,.24*s,.45*s,win)
def dragon(c,x,y,s,col,eye='#ffd23c',wing=None):
    wing=wing or col; c.save(); c.translate(x,y); c.scale(s,s)
    for m in(-1,1):
        p=[(m*.12,-.05),(m*.45,-.62),(m*1.0,-.55),(m*.86,-.28),(m*.98,.02),(m*.66,-.06),(m*.6,.24),(m*.38,.06),(m*.2,.3)]
        poly(c,p,wing); line(c,[(m*.12,0),(m*.45,-.6),(m*.98,.0)],col,.035); line(c,[(m*.45,-.6),(m*.6,.22)],col,.03)
    c.move_to(-.17,-.1); c.curve_to(-.24,.3,-.1,.45,.02,.55); c.curve_to(.14,.72,.32,.62,.34,.5); c.line_to(.42,.56); c.line_to(.4,.38); c.line_to(.24,.44)
    c.curve_to(.2,.54,.16,.5,.12,.4); c.curve_to(.22,.2,.2,0,.17,-.1); c.close_path(); c.set_source_rgba(*rgb(col)); c.fill()
    poly(c,[(-.17,-.05),(-.13,-.4),(.13,-.4),(.17,-.05)],col)
    poly(c,[(-.17,-.42),(-.26,-.8),(-.07,-.58),(.07,-.58),(.26,-.8),(.17,-.42),(.08,-.2),(-.08,-.2)],col)
    for m in(-1,1): poly(c,[(m*.05,-.43),(m*.14,-.5),(m*.13,-.41)],eye)
    c.restore()

G=dict(A='#8c9a3c',B='#2f9460',C='#2a9dc4',D='#e0ab22',E='#dc4a1e',F='#9ad2f0',G='#8d52cc',H='#e65f9c')
def scene(c,w,h,k,v):
    R=random.Random(k+str(v))
    if k=='A':
        grad(c,0,0,w,h,'#c5c98a','#6f7a3a'); hill(c,w,h,h*.55,4,v,'#7f8a48'); hill(c,w,h,h*.75,3,v+2,'#535f2c')
        if v==0:
            for x,s in((.3,1),(.62,1.35)): 
                X=w*x; Y=h*.84; rect(c,X-3*s,Y-14*s,6*s,14*s,'#efe3c4'); c.save(); c.translate(X,Y-13*s); c.scale(11*s,9*s); c.new_path(); c.arc(0,0,1,math.pi,0); c.close_path(); c.restore(); c.set_source_rgba(*rgb('#b8432f')); c.fill()
                circ(c,X-4*s,Y-17*s,1.8*s,'#f6e9cd'); circ(c,X+4*s,Y-16*s,1.6*s,'#f6e9cd')
        else:
            c.save(); c.translate(w*.5,h*.82); c.scale(1,.3); circ(c,0,0,w*.42,'#4a7f78'); c.restore()
            circ(c,w*.5,h*.72,10,'#6da03c'); circ(c,w*.5-6,h*.72-9,4.5,'#6da03c'); circ(c,w*.5+6,h*.72-9,4.5,'#6da03c')
            for m in(-6,6): circ(c,w*.5+m,h*.72-9,2.4,'#fff3b0'); circ(c,w*.5+m,h*.72-9,1.2,'#1c2410')
    elif k=='B':
        grad(c,0,0,w,h,['#bfe3c0','#a6d8d0','#e6d9a4'][v],'#3b7a56'); hill(c,w,h,h*.6,4,v,'#5d9c70')
        if v==2:
            hill(c,w,h,h*.76,2,0,'#2c5f41')
            for x,t in((.2,.24),(.42,.36),(.64,.36),(.84,.24)): rect(c,w*x-5,h*(.86-t),10,h*t,'#8e958c'); rect(c,w*x-5,h*(.86-t),3,h*t,'#b5bbb0')
            rect(c,w*.36,h*.44,w*.36,6,'#a3aaa0')
        else:
            for i in range(7): 
                x=w*(.04+i*.155); y=h*(.74+.1*(i%2)); s=(15+R.random()*7)*(1 if v==0 else .9); col=['#1f5a3c','#2a7049','#174a33'][i%3]
                rect(c,x-1.5,y,3,6,'#4b3420')
                for q in range(3): poly(c,[(x-s*(.62-q*.13),y-q*s*.5),(x+s*(.62-q*.13),y-q*s*.5),(x,y-s*.85-q*s*.5)],col)
            if v==1:
                for i in range(7): circ(c,w*R.random(),h*(.3+.5*R.random()),1.7,'#fff6a6')
        hill(c,w,h,h*.93,2,1,'#1d4a32')
    elif k=='C':
        grad(c,0,0,w,h,['#f7dcae','#cfe9f0','#f3b48c'][v],'#5fb3cc')
        if v==0: poly(c,[(0,h*.75),(0,h*.35),(w*.22,h*.4),(w*.36,h*.75)],'#6b7b72'); circ(c,w*.72,h*.32,8,'#fff2c4')
        if v==1:
            for x,s in((.25,20),(.55,30),(.8,16)): poly(c,[(w*x-s*.5,h*.8),(w*x-s*.2,h*.8-s*.8),(w*x+s*.1,h*.8-s*1.1),(w*x+s*.5,h*.8)],'#4c5d6b')
        if v==2:
            for i,x in enumerate((.2,.5,.8)): line(c,[(w*x,h*.85),(w*x-5,h*.62),(w*x+5,h*.45),(w*x-1,h*.3),(w*x-6,h*.36)],'#a23c55',6)
        hill(c,w,h,h*.72,2.5,0,'#2a8db0',2); hill(c,w,h,h*.84,2.5,2,'#1d6d92',2)
        if v==0: poly(c,[(w*.5,h*.72),(w*.86,h*.72),(w*.78,h*.82),(w*.57,h*.82)],'#5a3820'); poly(c,[(w*.67,h*.36),(w*.67,h*.69),(w*.87,h*.69)],'#fbf3df'); poly(c,[(w*.65,h*.42),(w*.65,h*.69),(w*.52,h*.69)],'#e9dcc0')
    elif k=='D':
        grad(c,0,0,w,h,['#f7c46a','#fbe3a0'][v],'#e0a031'); circ(c,w*.74,h*.3,10,['#fff3cf','#fff9e0'][v]); hill(c,w,h,h*.6,5,1,'#d08f27')
        hill(c,w,h,h*.78,4,3,'#b06f1b')
        if v==0:
            poly(c,[(w*.3-7,h*.8),(w*.3+7,h*.8),(w*.3+4,h*.42),(w*.3-4,h*.42)],'#6b4424')
            for a in range(4):
                t=a*math.pi/2+.5; line(c,[(w*.3,h*.42),(w*.3+17*math.cos(t),h*.42+17*math.sin(t))],'#fff1d0',4)
        else:
            c.save(); c.translate(w*.45,h*.86); c.scale(1,.75); circ(c,0,0,24,'#6f8a35'); c.restore(); rect(c,0,h*.86,w,h*.2,'#8d5a18'); rr(c,w*.45-7,h*.86-16,14,20,6); c.set_source_rgba(*rgb('#2b1a0c')); c.fill(); circ(c,w*.45,h*.86-4,2.5,'#ffd76a')
    elif k=='E':
        grad(c,0,0,w,h,'#3a1a22','#a63a1c')
        if v==0:
            poly(c,[(0,h),(0,h*.4),(w*.22,h*.45),(w*.42,h)],'#241318'); poly(c,[(w,h),(w,h*.34),(w*.76,h*.42),(w*.58,h)],'#2d171b'); poly(c,[(w*.42,h),(w*.47,h*.55),(w*.53,h*.55),(w*.58,h)],'#ff9a2e')
            for i in range(8): circ(c,w*(.3+.4*R.random()),h*(.15+.5*R.random()),1.3,'#ffc860')
        else:
            poly(c,[(-4,h*.9),(w*.38,h*.3),(w*.6,h*.3),(w+4,h*.9)],'#2b171c'); poly(c,[(w*.38,h*.3),(w*.6,h*.3),(w*.56,h*.52),(w*.5,h*.42),(w*.45,h*.62)],'#ff8a24')
            for r,y in((7,.22),(9,.12),(6,.06)): circ(c,w*(.5+.6*(.2-y)),h*y,r,'#6a4a4c',.8)
        rect(c,0,h*.88,w,h*.12,'#1b0e12')
    elif k=='F':
        grad(c,0,0,w,h,['#bfe2f5','#8fbfe6','#46608f'][v],'#e9f6fc')
        for x,s,q in((.2,.5,'#7ba4c4'),(.8,.55,'#89b1cf'),(.5,.72,'#5f8bb0')):
            poly(c,[(w*x-w*.42*s*1.3,h*.86),(w*x+w*.42*s*1.3,h*.86),(w*x,h*(.86-s))],q); poly(c,[(w*x-w*.14*s*1.3,h*(.86-s*.67)),(w*x-2,h*(.86-s*.55)),(w*x+w*.14*s*1.3,h*(.86-s*.67)),(w*x,h*(.86-s))],'#ffffff')
        if v==1: castle(c,w*.5,h*.88,9,'#28486e','#cfefff')
        if v==2: poly(c,[(w*.5-7,h*.88),(w*.5+7,h*.88),(w*.5,h*.05)],'#d6f2ff'); poly(c,[(w*.5,h*.88),(w*.5+7,h*.88),(w*.5,h*.05)],'#8cc6ea')
        hill(c,w,h,h*.88,2,1,'#f7fcff')
    elif k=='G':
        grad(c,0,0,w,h,'#1f1636',['#6a4a8f','#4a3a80','#8f2f55'][v]); circ(c,w*.7,h*.28,11,['#e6dcff','#d3dcff','#ff8f7a'][v]); hill(c,w,h,h*.8,3,v,'#150e26')
        if v==0: 
            for x,q in((.25,1),(.6,.75)): line(c,[(w*x,h*.85),(w*x,h*.5),(w*x-10*q,h*.3)],'#0f0a1c',3); line(c,[(w*x,h*.6),(w*x+11*q,h*.38)],'#0f0a1c',2.4)
        if v==1: castle(c,w*.42,h*.84,8.5,'#0f0a1c'); [line(c,[(w*x-4,h*y-2),(w*x,h*y),(w*x+4,h*y-2)],'#0f0a1c',1.6) for x,y in((.75,.2),(.88,.36),(.62,.12))]
        if v==2: rect(c,w*.24,h*.5,w*.5,h*.35,'#12091a'); poly(c,[(w*.18,h*.5),(w*.8,h*.5),(w*.5,h*.24)],'#12091a'); [rect(c,w*x,h*.58,5,9,'#ffb648') for x in(.32,.46,.6)]
    elif k=='H':
        grad(c,0,0,w,h,'#ffe2b0','#f48fb1'); g=C.RadialGradient(w/2,h*.45,2,w/2,h*.45,w*.6); g.add_color_stop_rgba(0,1,1,.88,1); g.add_color_stop_rgba(1,1,1,.88,0); c.rectangle(0,0,w,h); c.set_source(g); c.fill()
        if v==0: castle(c,w*.5,h*.84,9.5,'#b0563f','#fff6cf')
        else:
            for a in range(12): t=a*math.pi/6; line(c,[(w/2+16*math.cos(t),h*.45+16*math.sin(t)),(w/2+30*math.cos(t),h*.45+30*math.sin(t))],'#fffbe6',2,.8)
            rr(c,w/2-11,h*.2,22,h*.62,8); c.set_source_rgba(*rgb('#c98a1c')); c.fill(); rr(c,w/2-7,h*.26,14,h*.3,5); c.set_source_rgba(*rgb('#a2264f')); c.fill(); rect(c,w/2-15,h*.6,30,7,'#e0a62c'); poly(c,[(w/2-10,h*.2),(w/2-10,h*.08),(w/2-4,h*.15),(w/2,h*.04),(w/2+4,h*.15),(w/2+10,h*.08),(w/2+10,h*.2)],'#f6c945')
        for x,r in((.08,11),(.28,9),(.5,12),(.74,10),(.95,11)): circ(c,w*x,h*.92,r,'#fff4ee')
    elif k=='P':
        col=['#ff7a2e','#36b6d8','#a98bff','#ffe07a'][v]; grad(c,0,0,w,h,'#12232e','#23414c')
        X,Y=w/2,h*.5; r=h*.32
        circ(c,X,Y,r+6,'#8a8f92'); circ(c,X,Y,r+2,'#4c5357'); g=C.RadialGradient(X,Y,1,X,Y,r); g.add_color_stop_rgba(0,1,1,1,1); g.add_color_stop_rgba(.5,*rgb(col)); g.add_color_stop_rgba(1,*rgb('#0d1b24')); c.new_path(); c.arc(X,Y,r,0,7); c.set_source(g); c.fill()
        for q in range(3): line(c,[(X+(2+t*r*.045)*math.cos(q*2.09+t*.25),Y+(2+t*r*.045)*math.sin(q*2.09+t*.25)) for t in range(20)],'#ffffff',1.4,.7)
        for a in range(8): circ(c,X+(r+4)*math.cos(a*.785),Y+(r+4)*math.sin(a*.785),1.8,col)
        rect(c,0,h*.9,w,h*.1,'#0e1a20')
    elif k=='U':
        grad(c,0,0,w,h,'#38283a','#6d4a3c'); rect(c,0,h*.8,w,h*.2,'#4a2f1f')
        if v==0:
            circ(c,w/2,h*.58,15,'#d6f0e4'); rect(c,w/2-5,h*.2,10,h*.2,'#d6f0e4'); circ(c,w/2,h*.6,12,'#45c08a'); circ(c,w/2-4,h*.55,2.5,'#ccffe4'); circ(c,w/2+3,h*.62,1.8,'#ccffe4'); rect(c,w/2-6,h*.15,12,5,'#a87742')
        else:
            poly(c,[(w/2-24,h*.42),(w/2+20,h*.42),(w/2+20,h*.55),(w/2+7,h*.6),(w/2+9,h*.72),(w/2+15,h*.8),(w/2-15,h*.8),(w/2-9,h*.72),(w/2-7,h*.6)],'#9aa3a8'); line(c,[(w/2-3,h*.17),(w/2-3,h*.36),(w/2+5,h*.26),(w/2-3,h*.2)],'#ffbf4d',2.6)
    elif k=='Q':
        grad(c,0,0,w,h,'#1f5663','#123640'); rr(c,w/2-16,h*.2,32,h*.6,3); c.set_source_rgba(*rgb('#f1dfb6')); c.fill()
        for y in(.2,.8): rr(c,w/2-20,h*y-4,40,8,4); c.set_source_rgba(*rgb('#c49a5a')); c.fill()
        for y in(.34,.44): line(c,[(w/2-10,h*y),(w/2+10,h*y)],'#8a6a3c',2)
        circ(c,w/2,h*.62,6,'#b8332c')
    elif k=='O':
        grad(c,0,0,w,h,'#4a2a5e','#231233'); g=C.RadialGradient(w/2-5,h*.42,1,w/2,h*.46,17); g.add_color_stop_rgba(0,1,.95,1,1); g.add_color_stop_rgba(.5,*rgb('#d07ae0')); g.add_color_stop_rgba(1,*rgb('#5a2a86')); c.new_path(); c.arc(w/2,h*.46,17,0,7); c.set_source(g); c.fill(); poly(c,[(w/2-13,h*.84),(w/2+13,h*.84),(w/2+8,h*.68),(w/2-8,h*.68)],'#c49a5a')
        circ(c,w/2,h*.46,4,'#1c0d28')
    elif k=='T':
        grad(c,0,0,w,h,['#4d5a2c','#6b2330'][v],['#2a3318','#38101a'][v])
        if v==0:
            circ(c,w/2,h*.6,15,'#a0703a'); poly(c,[(w/2-9,h*.3),(w/2+9,h*.3),(w/2+4,h*.44),(w/2-4,h*.44)],'#a0703a'); line(c,[(w/2-6,h*.43),(w/2+6,h*.43)],'#5a3a18',3); circ(c,w/2,h*.62,6.5,'#ffd24a'); [circ(c,w/2+d,h*.85,5,'#ffcf40') for d in(-15,-6,14)]
        else: poly(c,[(w/2-19,h*.7),(w/2-21,h*.3),(w/2-9,h*.5),(w/2,h*.22),(w/2+9,h*.5),(w/2+21,h*.3),(w/2+19,h*.7)],'#f1bd38'); [circ(c,w/2+d,h*.62,3,q) for d,q in((-11,'#4ac0e0'),(0,'#e04a5a'),(11,'#4ac0e0'))]

N=[('X','THE GATE',0,'Collect 200'),('A','Mudwick Hollow',60),('Q','Quest',0),('A','Toadmere',60),('P','Ember Portal',200),('T','Goblin Tithe',0,'Pay 150'),('B','Thornwood',100),('B','Whisper Glade',100),('B','Druid Ring',120),
('X','DUNGEON',0,'Just visiting'),('C','Saltwind Cove',140),('U','Alchemist Guild',150),('C','Siren Rocks',140),('C','Kraken Port',160),('P','Tide Portal',200),('D','Harvest Moon',180),('O','Omen',0),('D','Golden Barrow',200),
('X','MOONWELL',0,'Take the hoard'),('E','Cinder Gulch',220),('Q','Quest',0),('E','Ashen Forge',240),('P','Storm Portal',200),('F','Frostfang Pass',260),('F','Glacier Keep',260),('U','Runesmith Guild',150),('F','Winterspire',280),
('X',"DRAGON'S LAIR",0,'To the dungeon!'),('G','Dusk Hollow',300),('G','Raven Court',300),('O','Omen',0),('G','Crimson Manor',320),('P','Star Portal',200),('T','Crown Levy',0,'Pay 100'),('H','Sunspire',350),('H','Celestial Throne',400)]
S=112;W=72
def cell(i):
    if i==0: return 688,688,S,S
    if i<9: return 688-i*W,688,W,S
    if i==9: return 0,688,S,S
    if i<18: return 0,688-(i-9)*W,S,W
    if i==18: return 0,0,S,S
    if i<27: return S+(i-19)*W,0,W,S
    if i==27: return 688,0,S,S
    return 688,S+(i-28)*W,S,W
def corner(c,i):
    if i==0: 
        grad(c,0,0,S,S,'#f6c879','#7a5a86'); rect(c,20,34,18,62,'#5c5470'); rect(c,74,34,18,62,'#5c5470'); c.new_path(); c.arc(56,48,36,math.pi,0); c.close_path(); c.set_source_rgba(*rgb('#6d6484')); c.fill(); c.new_path(); c.arc(56,50,20,math.pi,0); c.line_to(76,96); c.line_to(36,96); c.close_path(); c.set_source_rgba(*rgb('#fff3c0')); c.fill()
        poly(c,[(46,96),(66,96),(60,52),(52,52)],'#d8a760')
    if i==9:
        grad(c,0,0,S,S,'#3b434c','#1b2026')
        for y in range(0,96,16):
            for x in range(-14,112,28): rr(c,x+(14 if (y//16)%2 else 0)+1,y+1,26,14,3); c.set_source_rgba(*rgb('#515b66')); c.fill()
        rr(c,28,18,56,66,14); c.set_source_rgba(*rgb('#0d1014')); c.fill(); circ(c,48,54,2.6,'#ffdf5a'); circ(c,62,54,2.6,'#ffdf5a')
        for x in(36,49,63,76): line(c,[(x,18),(x,84)],'#99a4ae',4)
        line(c,[(28,34),(84,34)],'#99a4ae',4)
    if i==18:
        grad(c,0,0,S,S,'#101b3c','#2c4b78'); R=random.Random(4); [circ(c,R.random()*S,R.random()*60,R.random()*1.3+.4,'#ffffff') for _ in range(30)]
        circ(c,56,28,17,'#f7f3d8'); circ(c,63,24,14,'#1a2a50')
        c.save(); c.translate(56,74); c.scale(1,.42); circ(c,0,0,42,'#7c8aa0'); circ(c,0,0,34,'#9fe0ff'); circ(c,0,0,22,'#d9f6ff'); c.restore()
    if i==27:
        grad(c,0,0,S,S,'#431318','#c2491f'); poly(c,[(0,112),(0,70),(28,84),(56,74),(86,86),(112,68),(112,112)],'#2a0c10'); dragon(c,56,48,46,'#1b0709','#ffd23c','#6a1a1a')
def board():
    s,c=surf(800,800)
    grad(c,0,0,800,800,'#12262c','#0c1a1f')
    c.save(); c.rectangle(S,S,576,576); c.clip(); c.translate(S,S); centre(c); c.restore()
    cnt={}
    for i,n in enumerate(N):
        x,y,w,h=cell(i); c.save(); c.translate(x,y); c.rectangle(0,0,w,h); c.clip()
        k=n[0]
        if k=='X':
            corner(c,i); rect(c,0,84,S,28,'#13272d',.88); text(c,n[1],56,97,11.5,'#ffe9b8',SERIF); text(c,n[3],56,108,8.5,'#e6ecec',SANS,False)
        else:
            v=cnt.get(k,0); cnt[k]=v+1; portrait=h==S; sh=66 if portrait else 72; sw=w if portrait else 52
            c.save(); 
            if not portrait and i>27: c.translate(60,0)
            c.rectangle(0,0,sw,sh); c.clip(); scene(c,sw,sh,k,v if k in'ABCDEFGHPUT' else 0); c.restore()
            px,py,pw,ph=(0,66,72,46) if portrait else ((52,0,60,72) if i<18 else (0,0,60,72))
            rect(c,px,py,pw,ph,'#efe2c4')
            col=G.get(k)
            if col:
                if portrait: rect(c,0,66,72,5,col)
                else: rect(c,52 if i<18 else 55,0,5,72,col)
            ws=n[1].split(' '); fs=9.5; tx=px+pw/2+(0 if portrait else (.5 if i<18 else -.5) if col else (-2 if i<18 else 2)); lim=pw-(12 if portrait else 13)
            fs=min([fs]+[fs*lim/tw(c,q,fs) for q in ws])
            if portrait and len(ws)==1: ty=[86]
            elif portrait: ty=[82,92]
            elif len(ws)==1: ty=[32]
            else: ty=[26,37]
            for q,yy in zip(ws,ty): text(c,q,tx,yy,fs,'#2a2118')
            sub=str(n[2]) if n[2] else (n[3] if len(n)>3 else 'Draw a card' if portrait else 'Draw')
            text(c,sub,tx,(105 if portrait else 58),9 if n[2] else 8,'#7a4a12' if n[2] else '#6b5c48',SANS,bool(n[2]))
        c.restore(); c.rectangle(x+.5,y+.5,w-1,h-1); c.set_line_width(1.6); c.set_source_rgba(*rgb('#0b161a')); c.stroke()
    c.rectangle(S+1,S+1,574,574); c.set_line_width(3); c.set_source_rgba(*rgb('#b7793f')); c.stroke(); save(s,'board.png')
def centre(c,logo=True):
    w=576; grad(c,0,0,w,240,'#14283f','#6d4a78'); grad(c,0,239,w,337,'#6d4a78','#f0a060'); R=random.Random(7)
    for _ in range(90): circ(c,R.random()*w,R.random()*230,R.random()*1.2+.3,'#fff4d6',.8)
    circ(c,440,250,46,'#ffe0a8'); circ(c,440,250,62,'#ffe0a8',.18)
    def ridge(base,amp,col,seed,step=36):
        Q=random.Random(seed); p=[(0,w)]; x=-10; up=True
        while x<w+step: p.append((x,base-(Q.random()*.6+.4)*amp if up else base-Q.random()*amp*.25)); x+=step*(.6+Q.random()*.8); up=not up
        poly(c,p+[(w+60,w)],col)
    ridge(370,120,'#a5626a',3,60); ridge(420,100,'#6d4660',5,50); ridge(455,60,'#43344f',8,40)
    castle(c,150,430,19,'#241f35'); hill(c,w,w,440,14,2.2,'#241f35',1.2); hill(c,w,w,485,10,0,'#182a30',1.5)
    for i in range(34):
        x=i*17.6; y=505+8*math.sin(i*1.7); s=17+R.random()*10
        for q in range(3): poly(c,[(x-s*(.6-q*.13),y-q*s*.5),(x+s*(.6-q*.13),y-q*s*.5),(x,y-s*.85-q*s*.5)],'#10201f')
    rect(c,0,500,w,80,'#10201f'); dragon(c,335,215,44,'#2a1a2c','#ffb43c','#4b2c42')
    if not logo: return
    c.select_font_face(SERIF,0,1); c.set_font_size(66); e=c.text_extents('HollyRealms'); c.move_to(288-e[4]/2,112); c.text_path('HollyRealms'); c.set_source_rgba(*rgb('#0b161a',.8)); c.set_line_width(9); c.set_line_join(1); c.stroke_preserve(); g=C.LinearGradient(0,60,0,115); g.add_color_stop_rgba(0,*rgb('#fff0c4')); g.add_color_stop_rgba(1,*rgb('#e09a45')); c.set_source(g); c.fill()
HC=['#d8453a','#3f73e6','#16a590','#e0861c','#4fae3e','#9b57da']
def emblem(c,k):
    "drawn in a 100x100 box"
    o='#fff7e6'
    if k==0: poly(c,[(50,14),(56,24),(56,60),(44,60),(44,24)],o); rect(c,32,60,36,7,o); rect(c,46,67,8,16,o); circ(c,50,85,5,o)
    if k==1:
        poly(c,[(56,16),(72,66),(28,66)],o); c.save(); c.translate(50,69); c.scale(1,.25); circ(c,0,0,34,o); c.restore(); poly(c,[(50+ (11 if j%2==0 else 4.5)*math.sin(j*math.pi/5),50-(11 if j%2==0 else 4.5)*math.cos(j*math.pi/5)) for j in range(10)],HC[1])
    if k==2:
        poly(c,[(50,18),(76,44),(72,82),(28,82),(24,44)],o); poly(c,[(50,34),(66,50),(62,74),(38,74),(34,50)],'#0c4a42'); circ(c,43,56,4,o); circ(c,57,56,4,o)
    if k==3: line(c,[(50,28),(50,86)],o,8); poly(c,[(50,24),(22,16),(16,38),(24,58),(50,44)],o); poly(c,[(50,24),(78,16),(84,38),(76,58),(50,44)],o)
    if k==4: 
        c.move_to(50,14); c.curve_to(88,36,78,72,50,80); c.curve_to(22,72,12,36,50,14); c.set_source_rgba(*rgb(o)); c.fill(); line(c,[(50,30),(50,88)],HC[4],4); [line(c,[(50,y),(50+m*14,y-12)],HC[4],3) for y in(50,64) for m in(-1,1)]
    if k==5: circ(c,50,44,27,o); rr(c,36,60,28,22,5); c.set_source_rgba(*rgb(o)); c.fill(); circ(c,40,46,7.5,'#3a1a5a'); circ(c,60,46,7.5,'#3a1a5a'); poly(c,[(50,54),(45,62),(55,62)],'#3a1a5a'); [line(c,[(x,70),(x,82)],'#3a1a5a',2.5) for x in(43,50,57)]
def token(k,n,name):
    s,c=surf(n,n); c.scale(n/100,n/100); circ(c,50,52,48,'#000000',.45); circ(c,50,49,47,'#f4e3bd'); circ(c,50,49,41,HC[k]); c.translate(12,11); c.scale(.76,.76); emblem(c,k); save(s,name)
board()
for k in range(6): token(k,34,f'hero{k+1}.png'); token(k,96,f'big{k+1}.png')
s,c=surf(48,48); circ(c,24,24,23,'#ffcf5a'); circ(c,24,24,20,'#7a1414'); dragon(c,24,27,19,'#1a0506','#ffe14a','#e0522a'); save(s,'dragon.png')
for v in range(1,7):
    s,c=surf(72,72); rr(c,4,6,66,64,13); c.set_source_rgba(0,0,0,.4); c.fill(); rr(c,2,2,66,64,13); g=C.LinearGradient(0,0,0,66); g.add_color_stop_rgba(0,*rgb('#fbf1d8')); g.add_color_stop_rgba(1,*rgb('#dcc295')); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgb('#8a5a2c')); c.set_line_width(2); c.stroke()
    P={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]}[v]
    for q in P: x=17+(q%3)*18; y=16+(q//3)*18; poly(c,[(x,y-7),(x+6,y),(x,y+7),(x-6,y)],'#a3282a')
    save(s,f'die{v}.png')
s,c=surf(14,18); rect(c,2,5,10,13,'#0b161a'); rect(c,3,6,8,11,'#e9e4d6'); [rect(c,x,2,3,4,'#e9e4d6') for x in(2,5.6,9)]; rect(c,5.5,10,3,7,'#4a3a2a'); save(s,'tower.png')
s,c=surf(30,24); rect(c,2,8,26,16,'#0b161a'); rect(c,3,12,24,11,'#f5c23e'); [rect(c,x,5,6,18,'#f5c23e') for x in(2,22)]; rect(c,11,3,8,20,'#ffd968'); rect(c,13,15,4,8,'#5a2a10'); poly(c,[(15,0),(22,2),(15,5)],'#d03a30'); save(s,'castle.png')
s,c=surf(460,400); rr(c,6,8,452,390,18); c.set_source_rgba(0,0,0,.45); c.fill(); rr(c,2,2,450,388,18); g=C.RadialGradient(226,180,40,226,195,300); g.add_color_stop_rgba(0,*rgb('#f8ecd0')); g.add_color_stop_rgba(1,*rgb('#dfc699')); c.set_source(g); c.fill_preserve(); c.set_line_width(4); c.set_source_rgba(*rgb('#8a5a2c')); c.stroke(); rr(c,11,11,432,370,11); c.set_line_width(1.5); c.set_source_rgba(*rgb('#8a5a2c')); c.stroke(); save(s,'panel.png')
s,c=surf(1280,800); grad(c,0,0,1280,800,'#15323d','#0d1c22'); c.save(); c.translate(0,-250); c.scale(1280/576,1280/576)
centre(c,False); c.restore(); rect(c,0,0,1280,800,'#0d1c22',.35); save(s,'title.png')
s,c=surf(512,512); c.scale(2,2); rr(c,0,0,256,256,48); c.clip(); grad(c,0,0,256,256,'#15323d','#d9825a'); circ(c,128,120,84,'#ffe0a8'); castle(c,128,236,32,'#241f35'); dragon(c,128,88,70,'#3a1020','#ffd23c','#a83a2a'); s.write_to_png(os.path.join(D,'..','snap','gui','hollyrealms.png'))
# ---- store banner, 2160x720
s,c=surf(2160,720); c.save(); c.scale(4.5,4.5); c.translate(-92,-277); centre(c,False); c.restore()
g=C.LinearGradient(0,0,0,720); g.add_color_stop_rgba(0,*rgb('#14283f',.85)); g.add_color_stop_rgba(.75,*rgb('#14283f',0)); c.rectangle(0,0,2160,720); c.set_source(g); c.fill()
c.select_font_face(SERIF,0,1); c.set_font_size(210); e=c.text_extents('HollyRealms'); c.move_to(1080-e[4]/2,290); c.text_path('HollyRealms'); c.set_line_join(1); c.set_line_width(26); c.set_source_rgba(*rgb('#0b161a')); c.stroke_preserve()
g=C.LinearGradient(0,130,0,300); g.add_color_stop_rgba(0,*rgb('#fff0c4')); g.add_color_stop_rgba(1,*rgb('#e09a45')); c.set_source(g); c.fill()
for k in range(6):
    c.save(); c.translate(1080-6*85+k*170+5,440); c.scale(1.6,1.6); circ(c,50,53,48,'#000000',.45); circ(c,50,49,47,'#f4e3bd'); circ(c,50,49,41,HC[k]); c.translate(12,11); c.scale(.76,.76); emblem(c,k); c.restore()
s.write_to_png(os.path.join(D,'..','hollyrealms-banner.png'))
# ---- sounds
SR=22050
def snd(n,f,d):
    R=random.Random(1); st={'l':0.0}; o=[]
    for i in range(int(SR*d)): t=i/SR; o.append(max(-1,min(1,f(t,R,st)*min(1,(d-t)*60)*min(1,t*400+.05))))
    w=wave.open(os.path.join(D,n),'wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes(b''.join(struct.pack('<h',int(v*26000)) for v in o)); w.close()
sn=lambda f,t: math.sin(2*math.pi*f*t)
def lp(R,st,k): st['l']+=k*(R.uniform(-1,1)-st['l']); return st['l']
snd('dice.wav',lambda t,R,st: sum(math.exp(-(t-a)*70)*lp(R,st,.6) for a in(0,.09,.16,.27,.34) if t>=a)*.8,.45)
snd('coin.wav',lambda t,R,st: (sn(1319,t)*math.exp(-t*14)+(sn(1760,t)*math.exp(-(t-.07)*9) if t>.07 else 0))*.4,.45)
snd('pay.wav',lambda t,R,st: (sn(520-260*t,t)*math.exp(-t*8)+.4*sn(260,t)*math.exp(-t*8))*.5,.4)
snd('step.wav',lambda t,R,st: (sn(300,t)*.5+lp(R,st,.3)*.5)*math.exp(-t*60)*.6,.07)
snd('build.wav',lambda t,R,st: sum((sn(980,t)*.3+sn(1530,t)*.2+lp(R,st,.8)*.4)*math.exp(-(t-a)*28) for a in(0,.17,.34) if t>=a),.55)
snd('card.wav',lambda t,R,st: sum(sn(f,t)*math.exp(-(t-a)*7)*.25 for f,a in((659,0),(784,.07),(988,.14),(1319,.21)) if t>=a),.7)
snd('dragon.wav',lambda t,R,st: (lp(R,st,.18)*1.5+.5*sn(85-25*t,t)*(1+.5*sn(23,t)))*math.sin(math.pi*min(1,t/1.0))*.9,1.0)
snd('win.wav',lambda t,R,st: sum((sn(f,t)+.3*sn(2*f,t))*math.exp(-(t-a)*2.5)*.24 for f,a in((392,0),(523,.15),(659,.3),(784,.45),(1047,.65)) if t>=a),1.8)
