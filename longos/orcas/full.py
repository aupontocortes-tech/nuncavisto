import subprocess,sys,wave,math,json,os,functools
from PIL import Image,ImageDraw,ImageFont
from lib import *
F,SR=30,48000;NV='/home/claude/nuncavisto/';DL='/home/claude/orca/dl/'
words=json.load(open('words.json'));rows=json.load(open('rows.json'))
VOZ=wave.open('voz.wav').getnframes()/SR
S={};
for w in words: S.setdefault(w[3],w[0]-.12)
S[1]=0.0;TOTAL=round(VOZ+9.0,2)
ST=[S[n] for n in range(1,106)]+[TOTAL]
def dur_of(n): return ST[n]-ST[n-1]
HOLD_END=VOZ+2.5
# ================= desenhos novos
def bg(c,a='0b2a4a',b='02101f',cx=960,cy=480):
    g=cairo.RadialGradient(cx,cy,60,cx,cy,1250)
    g.add_color_stop_rgb(0,*[int(a[i:i+2],16)/255 for i in (0,2,4)]);g.add_color_stop_rgb(1,*[int(b[i:i+2],16)/255 for i in (0,2,4)]);c.set_source(g);c.paint()
def under(c,t,top='0a5a6c',bot='031226'):
    g=cairo.LinearGradient(0,0,0,H)
    g.add_color_stop_rgb(0,*[int(top[i:i+2],16)/255 for i in (0,2,4)]);g.add_color_stop_rgb(1,*[int(bot[i:i+2],16)/255 for i in (0,2,4)]);c.set_source(g);c.paint()
    for i in range(7):
        x=(i*330+60*math.sin(t*.5+i))%(W+300)-150;c.move_to(x,0);c.line_to(x+110,0);c.line_to(x-170,H);c.line_to(x-370,H);c.close_path();rgb(c,'7ff0ff',.05);c.fill()
    bubbles(c,t,60,0)
def lab(c,s,x,y,size,col='ffffff',a=1,center_=True):
    c.select_font_face('Anton',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL);c.set_font_size(size)
    w=c.text_extents(s)[4]
    c.move_to(x-w/2 if center_ else x,y);c.text_path(s);c.set_line_width(size*.12);rgb(c,'000000',a*.8);c.stroke_preserve();rgb(c,col,a);c.fill()
def pop(el,at,d=.3): return ease((el-at)/d)
def gull(c,x,y,s,t,flap=9,ang=0):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(s,s);f=math.sin(t*flap)*45
    for sg in (-1,1):
        poly(c,bez([(sg*15,-5),(sg*60,-55-f),(sg*120,-50-f*1.2),(sg*170,-10-f),(sg*110,-18-f*.7),(sg*60,0),(sg*15,15)]));rgb(c,'e8f1f5');c.fill()
        c.move_to(sg*170,-10-f);c.line_to(sg*135,-24-f*.85);c.set_line_width(14);rgb(c,'55656f');c.stroke()
    c.save();c.scale(1,.55);c.arc(0,8,48,0,7);c.restore();rgb(c,'f6fbfd');c.fill()
    c.arc(44,-8,19,0,7);rgb(c,'f6fbfd');c.fill();c.arc(50,-12,3.5,0,7);rgb(c,'101820');c.fill()
    c.move_to(60,-9);c.line_to(86,-3);c.line_to(60,3);c.close_path();rgb(c,'ffb31a');c.fill();c.restore()
def birdfloat(c,x,y,s,a=0):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
    c.save();c.scale(1,.5);c.arc(0,0,70,0,7);c.restore();rgb(c,'c5d2da');c.fill()
    poly(c,bez([(-30,-10),(10,-45),(55,-18),(70,10),(30,0),(0,8),(-30,-10)]));rgb(c,'6d808c');c.fill()
    c.arc(-68,-16,24,0,7);rgb(c,'f2f7f9');c.fill();c.arc(-73,-20,4,0,7);rgb(c,'101820');c.fill()
    c.move_to(-88,-14);c.line_to(-112,-6);c.line_to(-86,-3);c.close_path();rgb(c,'ffb31a');c.fill();c.restore()
def person(c,x,y,s,pose='down',t=0,flip=False,jacket='ff8c1a',dark=False):
    c.save();c.translate(x,y);c.scale(-s if flip else s,s);c.set_line_cap(cairo.LINE_CAP_ROUND)
    skin='e9b48c';pant='16293b'
    if dark: jacket=skin=pant='04101c'
    for dx in (-32,32): c.move_to(dx*.7,0);c.line_to(dx,150);c.set_line_width(44);rgb(c,pant);c.stroke()
    poly(c,bez([(-62,10),(-80,-80),(-70,-160),(0,-165),(70,-160),(80,-80),(62,10)]));rgb(c,jacket);c.fill()
    c.arc(0,-215,46,0,7);rgb(c,skin);c.fill();c.arc(0,-225,48,math.pi,2*math.pi);rgb(c,pant);c.fill()
    arms={'down':[(-60,-130,-85,-20),(60,-130,85,-20)],'up':[(-60,-135,-135,-260),(60,-135,135,-260)],
          'camera':[(-50,-130,40,-190),(55,-130,105,-195)],'lean':[(-55,-130,30,-60),(60,-130,150,-50)]}[pose]
    for ax,ay,bx,by in arms: c.move_to(ax,ay);c.line_to(bx,by);c.set_line_width(36);rgb(c,jacket);c.stroke();c.arc(bx,by,18,0,7);rgb(c,skin);c.fill()
    if pose=='camera': c.rectangle(45,-232,95,56);rgb(c,'0a0f14');c.fill();c.arc(150,-204,24,0,7);rgb(c,'3fe0ff');c.fill()
    c.restore()
def diver(c,x,y,s,t,ang=0,col='0d2233'):
    c.save();c.translate(x,y+10*math.sin(t*1.3));c.rotate(ang);c.scale(s,s);c.set_line_cap(cairo.LINE_CAP_ROUND)
    k=18*math.sin(t*2.6)
    def seg(p,w,cl=col):
        c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.set_line_width(w);rgb(c,cl);c.stroke()
    seg([(-40,10),(-130,25+k*.4),(-205,15+k)],36);seg([(-40,-5),(-130,-15-k*.4),(-205,-20-k)],36)
    for yy,kk in ((15,k),(-20,-k)):
        poly(c,[(-200,yy+kk-14),(-300,yy+kk*1.7-40),(-300,yy+kk*1.7+32),(-200,yy+kk+14)]);rgb(c,'ff9a1f');c.fill()
    seg([(-40,0),(60,0)],78);seg([(50,-30),(-30,-42)],34,'ffc53d')
    seg([(50,20),(100,75),(155,80)],26);c.arc(108,-8,38,0,7);rgb(c,col);c.fill()
    c.rectangle(122,-26,30,28);rgb(c,'3fe0ff');c.fill()
    c.set_line_width(4);rgb(c,'3fe0ff',.6);c.move_to(-40,-40);c.line_to(75,-40);c.stroke();c.restore()
    for i in range(8):
        u=(t*.5+i/8)%1;c.arc(x+130*s+14*math.sin(i*3+t*2),y-30*s-u*380,3+u*9,0,7);rgb(c,'bff6ff',.55*(1-u));c.fill()
def kelp(c,x,y,h,t,s=1):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x,y);c.curve_to(x+30*math.sin(t*2),y-h*.33,x-30*math.sin(t*2),y-h*.66,x+20*math.sin(t*1.7),y-h);c.set_line_width(14*s);rgb(c,'8a9b2e');c.stroke()
    for i in range(1,7):
        yy=y-h*i/7;sg=1 if i%2 else -1;xx=x+14*math.sin(t*2+i)
        poly(c,bez([(xx,yy),(xx+sg*50*s,yy-50*s),(xx+sg*110*s,yy-40*s),(xx+sg*130*s,yy-5*s),(xx+sg*80*s,yy+10*s),(xx+sg*40*s,yy+5*s),(xx,yy)],12));rgb(c,'a7b83a');c.fill()
def orca_front(c,x,y,s,t):
    c.save();c.translate(x,y+8*math.sin(t*1.2));c.scale(s,s)
    k=10*math.sin(t*1.5)
    for sg in (-1,1):
        poly(c,bez([(sg*190,60),(sg*300,90+k),(sg*400,190+k),(sg*370,260+k),(sg*270,220+k),(sg*200,180),(sg*150,150)]));rgb(c,'0b1622');c.fill()
    poly(c,bez([(-18,-200),(-22,-330),(-8,-430),(16,-445),(20,-380),(24,-280),(34,-195)]));rgb(c,'0b1622');c.fill()
    body=bez([(0,-225),(150,-220),(240,-100),(235,40),(230,180),(120,270),(0,270),(-120,270),(-230,180),(-235,40),(-240,-100),(-150,-220),(0,-225)])
    g=cairo.RadialGradient(0,-90,30,0,0,320);g.add_color_stop_rgb(0,.10,.16,.23);g.add_color_stop_rgb(1,.02,.04,.07);poly(c,body);c.set_source(g);c.fill_preserve();c.save();c.clip()
    poly(c,bez([(0,75),(80,70),(170,120),(150,210),(100,280),(-100,280),(-150,210),(-170,120),(-80,70),(0,75)]));rgb(c,'e8f4f7');c.fill();c.restore()
    for sg in (-1,1):
        c.save();c.translate(sg*150,-55);c.rotate(sg*.55);c.scale(1,.55);c.arc(0,0,58,0,7);c.restore();rgb(c,'f4fbfd');c.fill()
        c.arc(sg*172,12,13,0,7);rgb(c,'000000');c.fill();c.arc(sg*176,8,4,0,7);rgb(c,'bfefff');c.fill()
    c.move_to(-110,75);c.curve_to(-40,100,40,100,110,75);c.set_line_width(5);rgb(c,'02060a');c.stroke()
    poly(c,body);c.set_line_width(5);rgb(c,'3fe0ff',.6);c.stroke();c.restore()
def pool(c,t,hz=400):
    bg(c,'123a58','030f1d')
    for k in range(4):
        y=60+k*62
        c.rectangle(0,y,W,44);rgb(c,'0c2238',1);c.fill()
        for i in range(34): 
            x=i*60+(k%2)*28;c.arc(x,y+6,17,0,7);rgb(c,'06131f');c.fill()
    c.rectangle(0,hz-34,W,34);rgb(c,'ff9a1f');c.fill()
    g=cairo.LinearGradient(0,hz,0,H);g.add_color_stop_rgb(0,.07,.55,.66);g.add_color_stop_rgb(1,.01,.14,.25);c.rectangle(0,hz,W,H-hz);c.set_source(g);c.fill()
    for x in range(0,W,240): c.move_to(x,hz);c.line_to(x,H);c.set_line_width(3);rgb(c,'8ff2ff',.08);c.stroke()
    water_line(c,t,hz)
def shadow(c,x,y,L,t,a=.75,ang=0,flip=False):
    c.push_group();orca(c,x,y,L,t,ang,flip,eye=False);c.pop_group_to_source();c.paint_with_alpha(a)
def bits(c,x,y,t,n=4):
    for i in range(n): fish(c,x+(i-n/2)*52,y+10*math.sin(t*3+i),62,.3*math.sin(t+i))
def hook(c,x,y,s,t,a=1):
    c.save();c.translate(x,y+10*math.sin(t*2.4));c.scale(s,s);c.set_line_cap(cairo.LINE_CAP_ROUND)
    for wd,al in ((52,.18),(26,1)):
        c.set_line_width(wd);rgb(c,'3fe0ff',al*a);c.move_to(0,-260);c.line_to(0,70);c.arc(-80,70,80,0,math.pi);c.line_to(-160,20);c.line_to(-118,62);c.stroke()
    c.arc(0,-285,20,0,7);c.set_line_width(12);c.stroke();c.restore()
def bow(c,x,y,s,t,a=1):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(.04*math.sin(t*3))
    for sg in (-1,1):
        poly(c,bez([(0,0),(sg*60,-110),(sg*190,-90),(sg*150,0),(sg*190,80),(sg*70,70),(0,0)]));rgb(c,'ffcc33',a);c.fill()
        poly(c,[(sg*10,10),(sg*90,150),(sg*55,145),(sg*35,175),(0,25)]);rgb(c,'ff9a1f',a);c.fill()
    c.arc(0,0,34,0,7);rgb(c,'ffe27a',a);c.fill();c.restore()
def rrect(c,x,y,w,h,r=30):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def card(c,title,el,x=310,y=190,w=1300,h=660):
    k=.85+.15*ease(el/.3)
    c.translate(960,520);c.scale(k,k);c.translate(-960,-520)
    rrect(c,x,y,w,h);rgb(c,'0a2038',.97);c.fill_preserve();c.set_line_width(5);rgb(c,'3fe0ff');c.stroke()
    rrect(c,x,y,w,120);rgb(c,'0f4a66');c.fill();lab(c,title,960,y+92,76,'ffd028')
def check(c,x,y,a=1):
    c.move_to(x-30,y);c.line_to(x-8,y+26);c.line_to(x+36,y-28);c.set_line_width(16);c.set_line_cap(cairo.LINE_CAP_ROUND);rgb(c,'3fe0ff',a);c.stroke()
def dots34(c,el,colf,y0=330):
    for i in range(34):
        col,al,r=colf(i);x=960+((i%9)-4)*120+(0 if i<27 else 60);y=y0+(i//9)*120
        c.arc(x,y,r,0,7);rgb(c,col,al);c.fill()
def village(c,t):
    g=cairo.LinearGradient(0,0,0,560);g.add_color_stop_rgb(0,.18,.34,.50);g.add_color_stop_rgb(1,.55,.72,.80);c.set_source(g);c.paint()
    for col,base,amp,ph in (('3b5f74',470,190,0),('24465a',540,130,2.3)):
        c.move_to(0,700)
        for x in range(0,W+60,60): c.line_to(x,base-amp*abs(math.sin(x*.0029+ph))-18*math.sin(x*.021+ph))
        c.line_to(W,700);c.close_path();rgb(c,col);c.fill()
    for i in range(90):
        x=i*23+9*math.sin(i*7);h=70+50*abs(math.sin(i*3.7));y=655+14*math.sin(i*2.1)
        c.move_to(x,y-h);c.line_to(x+24,y);c.line_to(x-24,y);c.close_path();rgb(c,'10313a');c.fill()
    c.rectangle(0,660,W,H-660);g=cairo.LinearGradient(0,660,0,H);g.add_color_stop_rgb(0,.16,.40,.50);g.add_color_stop_rgb(1,.03,.13,.22);c.set_source(g);c.fill()
    poly(c,bez([(380,718),(600,668),(900,690),(1100,668),(1350,672),(1500,690),(1620,722),(1200,745),(700,742),(380,718)]));rgb(c,'1f3d3a');c.fill()
    for i,(x,col) in enumerate(((520,'e8eef2'),(700,'ff9a1f'),(860,'7fc7d9'),(1040,'e8eef2'),(1220,'ffcc33'),(1390,'c3d4de'))):
        c.rectangle(x,600,120,80);rgb(c,col);c.fill();c.move_to(x-14,602);c.line_to(x+60,548);c.line_to(x+134,602);c.close_path();rgb(c,'26333d');c.fill()
        c.rectangle(x+22,628,26,26);c.rectangle(x+72,628,26,26);rgb(c,'0f2d45');c.fill()
        for p in (8,104): c.rectangle(x+p,680,10,40);rgb(c,'3a2e26');c.fill()
    for i in range(60):
        x,y,r,p=PT[i];X=(x*W+t*20)%W;c.move_to(X,750+y*320);c.line_to(X+50+r*60,750+y*320);c.set_line_width(3);rgb(c,'bff6ff',.14);c.stroke()
    for k,(gx,gy) in enumerate(((500,260),(1300,200),(1500,330))): gull(c,gx+40*t+k,gy+14*math.sin(t+k),.5,t+k,5)
def bay(c,t,dusk=True,fins=()):
    g=cairo.LinearGradient(0,0,0,560)
    stops=((0,(.07,.13,.28)),(.6,(.45,.36,.47)),(1,(.98,.68,.36))) if dusk else ((0,(.12,.30,.48)),(1,(.70,.86,.90)))
    for p,col in stops: g.add_color_stop_rgb(p,*col)
    c.set_source(g);c.paint()
    c.arc(1350 if dusk else 500,520,80,0,7);rgb(c,'ffe0a0',.95);c.fill()
    g=cairo.LinearGradient(0,540,0,H);g.add_color_stop_rgb(0,.17,.33,.43);g.add_color_stop_rgb(1,.02,.09,.17);c.rectangle(0,540,W,H-540);c.set_source(g);c.fill()
    for side in (0,1):
        P=[(0,330),(240,380),(430,470),(640,545),(0,560)] if side==0 else [(W,370),(1700,430),(1520,500),(1330,545),(W,560)]
        poly(c,P);rgb(c,'0c2130');c.fill()
    for i in range(80):
        x,y,r,p=PT[i];X=(x*W+t*12)%W;yy=560+y*500;c.move_to(X,yy);c.line_to(X+40+r*80,yy);c.set_line_width(3);rgb(c,'ffd9a0' if 1100<X<1600 and dusk else 'bff6ff',.16+.1*math.sin(t*2+p*9));c.stroke()
def fin_far(c,x,y,h,a=1):
    poly(c,bez([(x-h*.45,y),(x-h*.2,y-h*.4),(x-h*.05,y-h),(x+h*.1,y-h),(x+h*.12,y-h*.5),(x+h*.3,y-h*.1),(x+h*.55,y)],12));rgb(c,'06121d',a);c.fill()
    c.move_to(x-h*.8,y+2);c.line_to(x+h*.9,y+2);c.set_line_width(3);rgb(c,'e8fbff',.6*a);c.stroke()
def beach_top(c,t):
    sea_top(c,t)
    c.move_to(1420,0);c.curve_to(1340,300,1500,700,1390,H);c.line_to(W,H);c.line_to(W,0);c.close_path();rgb(c,'c9a96a');c.fill()
    c.move_to(1420,0);c.curve_to(1340,300,1500,700,1390,H);c.set_line_width(22);rgb(c,'e8fbff',.55+.2*math.sin(t*2));c.stroke()
def whale_top(c,x,y,L,t):
    c.save();c.translate(x,y)
    body=bez([(.5,0),(.48,.13),(.2,.16),(-.05,.13),(-.25,.08),(-.42,.02),(-.46,.015),(-.52,.14),(-.6,.15),(-.55,0),(-.6,-.15),(-.52,-.14),(-.46,-.015),(-.42,-.02),(-.25,-.08),(-.05,-.13),(.2,-.16),(.48,-.13),(.5,0)])
    poly(c,[(a*L,(b+.03*max(0,-a)*math.sin(t*3))*L) for a,b in body]);rgb(c,'3d5566');c.fill_preserve();c.set_line_width(4);rgb(c,'8ff2ff',.4);c.stroke();c.restore()
def spearman(c,x,y,s,t):
    person(c,x,y,s,'down',t,True,dark=True)
    c.save();c.translate(x,y);c.move_to(-110*s,-40*s);c.line_to(20*s,-300*s);c.set_line_width(9);rgb(c,'3a2a1a');c.stroke()
    c.move_to(-110*s,-40*s);c.line_to(-135*s,10*s);c.line_to(-92*s,-28*s);c.close_path();rgb(c,'dfe8ee');c.fill();c.restore()
def parchment(c):
    g=cairo.RadialGradient(960,540,200,960,540,1150);g.add_color_stop_rgb(0,.87,.76,.53);g.add_color_stop_rgb(1,.45,.33,.19);c.set_source(g);c.paint()
    for i in range(160):
        x,y,r,p=PT[i];c.arc(x*W,y*H,1+r*5,0,7);rgb(c,'5a3d1e',.12);c.fill()
def clockface(c,x,y,r,frac,lbl):
    c.arc(x,y,r,0,7);rgb(c,'0a2038',.92);c.fill_preserve();c.set_line_width(10);rgb(c,'3fe0ff');c.stroke()
    for i in range(12):
        a=i*math.pi/6;c.move_to(x+math.cos(a)*r*.82,y+math.sin(a)*r*.82);c.line_to(x+math.cos(a)*r*.92,y+math.sin(a)*r*.92);c.set_line_width(7);rgb(c,'bff6ff');c.stroke()
    a=frac*2*math.pi-math.pi/2;c.set_line_cap(cairo.LINE_CAP_ROUND);c.move_to(x,y);c.line_to(x+math.cos(a)*r*.72,y+math.sin(a)*r*.72);c.set_line_width(12);rgb(c,'ffd028');c.stroke()
    lab(c,lbl,x,y+r+110,110,'ffd028')
def split(c,el,left,right,x=960):
    c.save();poly(c,[(0,0),(x+90,0),(x-90,H),(0,H)]);c.clip();left(c);c.restore()
    c.save();poly(c,[(x+90,0),(W,0),(W,H),(x-90,H)]);c.clip();right(c);c.restore()
    c.move_to(x+90,0);c.line_to(x-90,H);c.set_line_width(12);rgb(c,'3fe0ff');c.stroke()
def magnifier(c,x,y,r):
    c.arc(x,y,r,0,7);rgb(c,'bff6ff',.13);c.fill_preserve();c.set_line_width(24);rgb(c,'3fe0ff');c.stroke()
    c.move_to(x+r*.72,y+r*.72);c.line_to(x+r*1.7,y+r*1.7);c.set_line_width(52);c.set_line_cap(cairo.LINE_CAP_ROUND);c.stroke()
# ---------- bloco "armadilha"
def trap_sea(c,t,u):
    sea_side(c,t,480);boat(c,1500,470,.9,t);fish(c,1230,500+6*math.sin(t*2),150,.05)
    person(c,1420,390+40*u,.55,'lean' if u>.3 else 'down',t,True);orca(c,1110+40*u,760-60*u,520,t,-.45,True);water_line(c,t,480)
def trap_pool(c,t,u):
    pool(c,t,480);fish(c,470,500+6*math.sin(t*2),150,.05,True);shadow(c,420,880-80*u,520,t,.55,-.3)
    gull(c,620-120*u,170+230*u,.9,t,11,.25)
def anim_pool(c,t,fishx,orcay,a=1,gx=None,gy=0):
    pool(c,t)
# ================= cenas desenhadas
def D(n,t,el,dur,c):
    u=ease(el/dur) if dur else 0
    if n==12:
        under(c,t,'083a52','010a18');shadow(c,860+120*el/dur,830,900,t,.8)
        for k in range(3):
            r=60+((t*60+k*50)%150);c.arc(1150,230,r,0,7);rgb(c,'ffe27a',.35*(1-(r-60)/150));c.set_line_width(5);c.stroke()
        fish(c,1150,230+8*math.sin(t*2),280,.05*math.sin(t*2));water_line(c,t,190)
    elif n==13:
        under(c,t);v=ease(el/(dur*.8))
        orca(c,-500+v*1550,450+12*math.sin(t),860,t,-.02,fin=1.1);orca(c,-900+v*1500,760+10*math.sin(t+1),540,t+.7,-.03,fin=.6)
    elif n==15:
        sea_side(c,t,600);boat(c,860,590,1.9,t);person(c,900,465+9*math.sin(t*1.7),.95,'camera',t);water_line(c,t,600);bubbles(c,t,40,620)
    elif n==17:
        sea_side(c,t,330);boat(c,1600,320,.6,t)
        orca(c,330,560,520,t+1,0,fin=1.0);orca(c,250,870,440,t+2,0,fin=.6)
        v=ease((el-.5)/(dur-.6));orca(c,700+v*380,740-v*100,760,t,-.12*v,fin=.7);water_line(c,t,330)
    elif n==18:
        under(c,t);x=600+80*ease(el/dur);orca(c,x,620,1500,t,0,amp=.4,fin=.7);birdfloat(c,x+755,665,1.5,.12*math.sin(t*2))
    elif n==19:
        sea_side(c,t,430);boat(c,1530,420,.9,t);birdfloat(c,1100,425+6*math.sin(t*2.4),1.0,.06*math.sin(t*2));orca(c,520,600,850,t,-.05,amp=.3);water_line(c,t)
    elif n==20:
        sea_side(c,t,430);v=ease((el-.5)/(dur-.5));x=520+v*260;y=600+v*v*700;a=-.05+v*.7
        boat(c,1530,420,.9,t);orca(c,x,y,850,t,a);
        bx,by=(1000,450) if el<.5 else (x+math.cos(a)*440,y+math.sin(a)*440);birdfloat(c,bx,by,.9);water_line(c,t);splash(c,1050,430,el-.55)
    elif n==21:
        sea_side(c,t,430);boat(c,1530,420,.9,t);v=ease(el/(dur*.7));orca(c,-250+v*780,610,620,t,-.05,fin=.95);birdfloat(c,-250+v*780+330,625,.75);water_line(c,t)
    elif n==22:
        def side(cx,L,nm,off):
            def f(c):
                under(c,t,'0a5a6c' if off==0 else '0c4a68');v=(t*.6+off*0)%1
                orca(c,cx-60+60*ease(el/.6),640,L,t,-.04,fin=.8);birdfloat(c,cx-60+60*ease(el/.6)+L*.53,665,L/900)
                lab(c,nm,cx,290,90,'ffd028')
            return f
        split(c,el,side(430,640,'AKELA',0),side(1400,520,'QUIVER',1))
    elif n==25:
        sea_side(c,t,470)
        orca(c,1280,720,760,t,-.08,True,amp=.2);seal(c,900,500+5*math.sin(t*2),230,.03);water_line(c,t,470)
        poly(c,[(0,1080),(0,860),(700,880),(900,1080)]);rgb(c,'dfeaf0');c.fill();poly(c,[(0,915),(760,935),(840,1080),(0,1080)]);rgb(c,'1d4666');c.fill()
        person(c,330,830,1.35,'up',0)
    elif n==26:
        sea_top(c,t);boat_top(c,960,540,1.15,t);v=ease((el-.1)/(dur*.95))
        ang=.15+v*1.75*math.pi;r=390;x=960+math.cos(ang)*r*1.35;y=540+math.sin(ang)*r*.85
        hx,hy=-math.sin(ang)*r*1.35,math.cos(ang)*r*.85;h=math.atan2(hy,hx)
        orca_top(c,x,y,520,t,h)
        sx,sy=(960+360,540+200) if v<.55 else (x+math.cos(h)*285,y+math.sin(h)*285)
        seal(c,sx,sy,170,h+1.2 if v>=.55 else .4)
    elif n==33:
        under(c,t);orca(c,620,600+6*math.sin(t),1150,t,0,amp=.3)
        c.save();c.translate(1430,720);c.scale(1,.28);c.arc(0,0,230,0,7);c.restore();rgb(c,'eef6fa');c.fill()
        c.save();c.translate(1430,720);c.scale(1,.28);c.arc(0,0,165,0,7);c.restore();rgb(c,'cfe0ea');c.fill()
        for k,dx in enumerate((-90,-20,60,110)): kelp(c,1430+dx,722,120+25*(k%2),t+k,.55)
    elif n==36:
        under(c,t,'0a4a62','010813');v=ease((el-.3)/(dur*.8))
        shadow(c,900-200*(1-v),470+40*(1-v),1900,t*.6,.35+.65*v,-.02);diver(c,1420,780,.62,t,-.05)
    elif n==39:
        pool(c,t);v=ease(el/(dur*.8));orca(c,700+v*220,700+14*math.sin(t*1.5),620,t,-.03,fin=.65)
    elif n==40:
        pool(c,t);orca(c,700,560-30*ease(el/.6),620,t,-.55*(1-ease((el-1.2)/.8)))
        if el>.7: 
            v=ease((el-.7)/.5);bits(c,1010+40*v,520-110*v+120*v*v,t)
    elif n==41:
        pool(c,t);bits(c,1050,410,t);v=ease(el/(dur*.8))
        if v<.65: orca(c,800,600+v*430,620-v*80,t,.35*(1-v))
        else: shadow(c,800,880,570,t,.95-ease((v-.65)/.35)*.55)
    elif n==42:
        pool(c,t);bits(c,1050,410,t);shadow(c,800,900,560,t,.4);v=ease(el/(dur*.95))
        gull(c,1560-460*v,110+230*v,1.25,t,11,-.25)
    elif n==43:
        pool(c,t);v=ease(el/.55)
        if v<1: shadow(c,900+60*v,900-430*v,620,t,.4+.6*v,-1.1*v)
        gull(c,1100,330,1.25,t,20,-.2) if el<.5 else None
        if el>=.45:
            splash(c,1060,420,el-.45);splash(c,1010,420,el-.5);splash(c,1120,420,el-.55)
            for i in range(30):
                x,y,r,p=PT[i];k=el-.45
                if k<.8: c.arc(1060+(x-.5)*360*(1+k),420-y*200*(1-k*.5),12+r*26,0,7);rgb(c,'e8fbff',.9*(1-k/.8));c.fill()
            k=el-.6
            if k>0:
                c.save();c.translate(1100+50*math.sin(k*3),250+90*k);c.rotate(.5*math.sin(k*3));c.scale(1,.3);c.arc(0,0,48,0,7);c.restore();rgb(c,'f6fbfd');c.fill()
    elif n==44:
        pool(c,t);spots=[(430,640),(1330,660),(720,930),(1600,900)]
        ats=[0,.25,dur*.55,dur*.62]
        for (x,y),a in zip(spots,ats):
            v=pop(el,a,.4)
            if v>0: shadow(c,x,y,420,t+x,.85*v);bits(c,x+60,410,t+x,2)
    elif n==45:
        def l(c): pool(c,t,480);fish(c,470,500+6*math.sin(t*2),170,.05,True)
        def r(c): sea_side(c,t,480);boat(c,1600,470,.8,t);fish(c,1280,500+6*math.sin(t*2),170,.05);water_line(c,t,480)
        split(c,el,l,r)
        for x in (470,1280):
            rr=100+((t*90)%110);c.arc(x,500,rr,0,7);rgb(c,'ffd028',.8*(1-(rr-100)/110));c.set_line_width(8);c.stroke()
    elif n==46:
        v=ease(el/dur);split(c,el,lambda c:trap_pool(c,t,v),lambda c:trap_sea(c,t,v))
    elif n==47:
        if el<dur*.5:
            v=ease(el/.6)
            def l(c):
                pool(c,t,480);fish(c,470,500,150,.05,True);shadow(c,420,800,520,t,.55,-.3)
                if v<.6: gull(c,500,400,.9,t,11)
                else: person(c,560,390,.7,'lean',t,True,dark=True)
            split(c,el,l,lambda c:trap_sea(c,t,1))
        else:
            under(c,t,'2a8a98','03182c');k=ease((el-dur*.5)/(dur*.5));s=1+.18*k
            c.translate(960,540);c.scale(s,s);c.translate(-960,-540)
            c.save();c.translate(960,330);c.scale(1,.42);c.arc(0,0,520,0,7);c.restore();rgb(c,'bff6ff',.35);c.fill()
            person(c,960,420,1.5,'lean',t,dark=True);fish(c,1330,330,190,.1*math.sin(t*2))
            for q in range(5):
                rr=200+((t*120+q*120)%600);c.save();c.translate(960,330);c.scale(1,.42);c.arc(0,0,rr,0,7);c.restore();rgb(c,'e8fbff',.3*(1-(rr-200)/600));c.set_line_width(5);c.stroke()
    elif n==48:
        v=1.0;split(c,0,lambda c:trap_pool(c,3.0,v),lambda c:trap_sea(c,3.0,v))
        magnifier(c,350+1150*ease(el/dur),600+40*math.sin(el*3),190)
    elif n==49:
        pool(c,t);v=ease(el/.5);shadow(c,620,850,640,t,.9-.3*v)
    elif n==50:
        pool(c,t);shadow(c,620,850,640,t,.6*(1-ease(el/1.8)));v=ease(el/dur)
        gull(c,1350-250*v,230+20*math.sin(t*2),1.0,t,6);bits(c,900,410,t)
    elif n==51:
        x=1900-1400*ease(el/(dur*.7))
        def r(c): sea_side(c,t,430);orca(c,1250,520,800,t,-.04);water_line(c,t)
        split(c,el,lambda c:(pool(c,t),shadow(c,620,850,640,t,.08)),r,x)
    elif n==53:
        card(c,'A ARMADILHA',el)
        for i,(nm,ok) in enumerate((('COMIDA',1),('ESPERA',1),('BOTE',0))):
            y=440+i*140;lab(c,nm,520,y,90,'ffffff',pop(el,i*.25),False)
            c.rectangle(1240,y-85,110,110);c.set_line_width(7);rgb(c,'3fe0ff' if ok else 'ffd028',1 if ok else .45+.55*abs(math.sin(el*5)));c.stroke()
            if ok and el>.3+i*.25: check(c,1295,y-30)
    elif n==54:
        sea_side(c,t,430);boat(c,1500,420,1.0,t);v=ease((el-1.2)/(dur-1.4));w_=ease(el/1.0)
        x=700-v*900;fl=el>1.3;ox=x
        orca(c,ox,620+v*80,780,t,0,fl);nose=ox+(-1 if fl else 1)*405
        fx=nose if el>.9 else 1060;fish(c,fx,635+v*80 if el>.9 else 450,170,0,fl);water_line(c,t)
    elif n==56:
        under(c,t,'0a3f5a','020c1a')
        v=ease((el-.4)/2.2)
        def ruler(y,x0,x1,lbl):
            c.move_to(x0,y);c.line_to(max(x1,x0+1),y);c.set_line_width(12);rgb(c,'ffd028');c.stroke()
            for k in range(int((x1-x0)//60)+1): c.move_to(x0+k*60,y-18);c.line_to(x0+k*60,y+18);c.set_line_width(5);c.stroke()
            lab(c,lbl,200,y-190,58,'bff6ff',1,False)
        px=1520-v*700
        shadow(c,520,370,520,t,1);gull(c,px+90,350,.8,t,7);ruler(440,780,px,'ARMADILHA: A ISCA TRAZ A PRESA')
        shadow(c,520,780,520,t,1);diver(c,930,800,.5,t);c.move_to(760,860);c.line_to(800,860);c.set_line_width(14);rgb(c,'ffd028');c.stroke()
        if el>2.4: lab(c,'0 m',660,890,90,'ffd028',pop(el,2.4))
    elif n==58:
        bg(c,'16344c','040d17');rrect(c,460,200,1000,700,180);rgb(c,'0e6478');c.fill_preserve();c.set_line_width(36);rgb(c,'8fa3ae');c.stroke()
        a=t*.35;orca_top(c,960+math.cos(a)*190,550+math.sin(a)*130,430,t*.6,a+math.pi/2)
    elif n==59:
        under(c,t);hook(c,1000,480,1.2,t,1-ease((el-dur*.35)/(dur*.4)))
        k=el-dur*.35
        if k>0:
            for i in range(70):
                x,y,r,p=PT[i];a=max(0,1-k/(dur*.6));c.arc(930+(x-.5)*420*(1+k*.4),480+(y-.5)*560-k*140*(.5+r),6+r*16,0,7);rgb(c,'bff6ff',.7*a*min(1,k*3));c.fill()
    elif n==60:
        sea_side(c,t,430);boat(c,1500,420,1.0,t);v=ease(el/(dur*.45));x=360+v*260
        orca(c,x,610,800,t,-.04,amp=1-.7*v);fish(c,x+470,470+8*math.sin(t*2.2),200);water_line(c,t)
    elif n in (67,68):
        under(c,t)
        def half(x,y,L,right,a=0):
            c.save();c.rectangle(x if right else x-L,y-L,L,2*L);c.clip();fish(c,x,y,L,a,col='ff8c1a');c.restore()
        if n==67:
            v=ease(el/(dur*.55));my=1150-v*640;x=800;orca(c,x,my,900,t,-.45*(1-ease((el-dur*.5)/.6)),fin=.55)
            if el<dur*.65: fish(c,x+520,my-10,240,-.2*(1-v),col='ff8c1a')
            else: half(x+520,my-10,240,False);half(x+520+30*ease((el-dur*.65)/.5),my-10,240,True)
        else:
            orca(c,520-60*ease(el/dur),510,900,t,0,fin=.55);k=ease(el/dur);half(980+560*k,540+120*k+10*math.sin(t*2),300,True,.2*math.sin(t))
    elif n==69:
        under(c,t);v=ease(el/(dur*.8));orca(c,480,780,620,t,0,fin=.55);orca(c,2500-v*1380,520,1350,t+1,0,True,fin=1.55)
    elif n==70:
        under(c,t);orca(c,1150,500,1250,t,0,True,fin=1.55,amp=.5);orca(c,330,760,600,t+1,-.03,fin=.55)
        chew=8*abs(math.sin(el*9)) if el<dur*.8 else 0
        c.save();c.rectangle(470,400,140,300);c.clip();fish(c,520,548+chew,240,.1,True,col='ff8c1a');c.restore()
        for i in range(3):
            v=pop(el,.6+i*.3)
            if v>0:
                x=820+i*260;y=180-30*i%60
                c.save();c.translate(x,y+10*math.sin(t*3+i));c.scale(v,v);c.move_to(0,30);c.curve_to(-60,-20,-25,-55,0,-22);c.curve_to(25,-55,60,-20,0,30);rgb(c,'ffd028');c.fill();c.restore()
    elif n==72:
        bg(c,'0a2038','01060d');a=1-ease((el-.6)/(dur*.5))
        if a>.01: shadow(c,1280,420,620,t,a)
        x=700+200*ease(el/dur);orca(c,x,700,820,t*.6,0,fin=1.5,amp=.5)
    elif n==74:
        sea_side(c,t);boat(c,1430,420,1.15,t);orca(c,660,700-30*ease(el/dur),900,t,-.07,amp=.6);fish(c,1180,450+8*math.sin(t*2.2),230);water_line(c,t);bubbles(c,t)
    elif n==78:
        under(c,t,'0b4a63','021022');orca(c,620,700,820,t,-.35+.1*math.sin(t*3),fin=.7)
        k=(el*.9)%1.4/1.4;fish(c,1100+260*k,520-1500*k*(1-k),190,k*6.28)
    elif n==79:
        under(c,t);orca(c,520,640+8*math.sin(t*.8),820,t,0,amp=.25,fin=.9)
        c.save();c.rectangle(1100,0,520,H);c.clip();fish(c,1100,660+8*math.sin(t*1.6),900,.04);c.restore()
    elif n==81:
        under(c,t,'2a8a98','03182c')
        c.save();c.translate(1250,210);c.scale(1,.4);c.arc(0,0,480,0,7);c.restore();rgb(c,'bff6ff',.3);c.fill()
        person(c,1250,300,1.0,'lean',t,True,dark=True);orca(c,640+40*ease(el/dur),810,900,t,-.5,amp=.4)
    elif n==83:
        sea_side(c,t,520);boat(c,500,510,1.5,t);person(c,640,420+7*math.sin(t*1.7),.75,'camera',t);orca(c,1450,690,720,t,0,True,amp=.5);water_line(c,t,520)
    elif n==84:
        eye=eye_close(t,el,1.05,1.05)
        return eye,ease((el-.6)/1.0)
    elif n==88:
        bay(c,t,True);poly(c,[(0,H),(0,760),(500,800),(760,940),(880,H)]);rgb(c,'06101a');c.fill()
        person(c,420,690,1.0,'down',t,dark=True);fin_far(c,1360+30*math.sin(t*.5),760,200)
    elif n==89:
        beach_top(c,t);v=ease(el/dur*1.05);wx=420+v*640
        whale_top(c,wx,540,620,t);orca_top(c,wx-390,540+40*math.sin(t),330,t);orca_top(c,wx-90,240+v*40,330,t+1,.35);orca_top(c,wx-90,840-v*40,330,t+2,-.35)
        for x,y in ((1600,300),(1680,600),(1580,850)): spearman(c,x,y,.55,t)
    elif n==90:
        parchment(c);v=ease((el-.6)/1.2)
        c.save();c.translate(-v*330,0);c.rectangle(0,0,W,H);c.clip();poly(c,bez([(350,520),(450,340),(900,330),(1150,480),(1150,560),(900,700),(450,700),(350,520)]));rgb(c,'3a2a18');c.fill();c.restore()
        c.save();c.translate(v*330,0);poly(c,bez([(1190,520),(1250,430),(1420,440),(1520,520),(1420,600),(1270,610),(1190,520)]));rgb(c,'6e3f1c');c.fill();c.restore()
        if v>.8: lab(c,'CARNE: HOMENS',450,850,76,'ffffff');lab(c,'LÍNGUA: ORCAS',1570,850,76,'ffd028')
    elif n==91:
        parchment(c);k=ease(el/.22);s=2.0-k
        c.translate(960,520);c.rotate(-.09);c.scale(s,s)
        rrect(c,-620,-200,1240,400,30);c.set_line_width(18);rgb(c,'3a2008',k);c.stroke();rrect(c,-590,-170,1180,340,20);c.set_line_width(5);c.stroke()
        lab(c,'LEI DA LÍNGUA',0,55,170,'5a2c0a',k)
    elif n in (92,93,94):
        g=cairo.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,.80,.70,.50);g.add_color_stop_rgb(.55,.62,.50,.33);g.add_color_stop_rgb(.56,.33,.25,.15);g.add_color_stop_rgb(1,.16,.11,.06);c.set_source(g);c.paint()
        for i in range(70):
            x,y,r,p=PT[i];X=(x*W+t*(16+20*r))%W;c.move_to(X,620+y*440);c.line_to(X+40+r*90,620+y*440);c.set_line_width(3);rgb(c,'e8d6ae',.25);c.stroke()
        def whaleboat(x,y,s):
            c.save();c.translate(x,y+7*math.sin(t*1.6));c.scale(s,s)
            poly(c,bez([(-420,-40),(-200,10),(200,10),(430,-60),(330,50),(180,90),(-150,90),(-320,60),(-420,-40)]));rgb(c,'1f140a');c.fill()
            for i,px in enumerate((-240,-80,80,240)):
                person(c,px,-40,.42,'lean',t,False,dark=True);c.move_to(px+40,-60);c.line_to(px-120+40*math.sin(t*2.4),150);c.set_line_width(12);rgb(c,'1f140a');c.stroke()
            c.restore()
        if n==92: whaleboat(760+160*el/dur,620,1.25);fin_far(c,1650,700,150)
        elif n==93: whaleboat(520,570,.95);orca(c,1120+90*el/dur,790,900,t,-.03,fin=1.4,amp=.6);lab(c,'ILUSTRAÇÃO',260,1010,34,'f2e4c0')
        else:
            whaleboat(1300-100*el/dur,600,.8);orca(c,560+120*el/dur,760,720,t,-.02,fin=1.4)
    elif n==95:
        bay(c,t,False);poly(c,[(0,H),(0,780),(700,820),(1250,930),(1350,H)]);rgb(c,'b79a66');c.fill()
        shadow(c,1420,690,520,0,.85);person(c,420,790,.9,'camera' if False else 'down',t,dark=True)
        v=ease((el-.8)/.8);c.save();c.translate(420+85*.9*v,790-215*.9+v*200);c.rectangle(-55,-55,110,16);c.rectangle(-32,-92,64,40);rgb(c,'2a1c10');c.fill();c.restore()
    elif n==96:
        bay(c,t,True)
        for i,(x,y,h) in enumerate(((640,620,80),(850,660,110),(1070,610,70),(1250,690,130))):
            a=1-ease((el-.5-i*.55)/.4)
            if a>0: fin_far(c,x+14*el,y,h,a)
    elif n==97:
        bay(c,t,True)
    elif n==100:
        sea_low_(c,t);fish(c,780,575+9*math.sin(t*2.2),300);v=ease(el/(dur*.6));hand(c,1700-500*v,840-200*v,1.0,-1.05)
        water_line(c,t,560)
    elif n==102:
        under(c,t);v=ease(el/dur);hand(c,1200+650*v,700+200*v,1.0,-1.05)
        a=1-ease((el-.4)/(dur*.7));
        if a>0: fish(c,660,500,300*a+60);bow(c,560,330,.8*a,t,a);hook(c,860,420,.55*a,t,a)
        for i in range(60):
            x,y,r,p=PT[i];k=max(0,el-dur*.25);c.arc(660+(x-.5)*500,500+(y-.5)*300-k*130*(.4+r),5+r*14,0,7);rgb(c,'bff6ff',.6*min(1,k)*max(0,1-k/3.4));c.fill()
    elif n==104:
        under(c,t,'0e6274','031528');s=1.0+.12*ease(el/dur);orca_front(c,960,600,s,t);fish(c,1250-60*ease(el/dur),270+14*math.sin(t*2),200,.15*math.sin(t))
        splash(c,1250,190,el-.05)
    elif n==105:
        under(c,t,'0e6274','031528');orca_front(c,960,600,1.12+.05*min(1,el/9),t*.6);fish(c,1190,285+9*math.sin(t*1.4),200,.1*math.sin(t*.7))
    else: raise KeyError(n)
    return None
def sea_low_(c,t): sea_side(c,t,560)
# ================= video real / fotos
CL={10:None}
CLIPS={5:[('n1',214.8,1.9,2.02,.73,.58)],8:[('n2',29.0,1.5,1.85,.68,.38)],
 11:[('n3',61.0,1.6,2.1,.42,.55)],16:[('n3',46.0,1.1,1.25,.5,.55)],38:[('n1',17.0,2.1,2.4,.67,.46)],
 52:[('n1',150.0,1.8,2.2,.28,.45)],57:[('n2',10.0,1.25,1.4,.55,.5),('n2',17.0,2.0,2.2,.68,.45)],
 61:[('n4',213.5,2.2,2.5,.62,.45)],63:[('n4',232.0,1.0,1.1,.45,.5)],66:[('n2',21.0,1.7,2.0,.72,.42)],
 71:[('n4',217.0,2.6,2.8,.62,.7)],73:[('n3',42.0,1.05,1.2,.5,.5),('n3',76.0,1.5,1.7,.55,.6)],
 98:[('n3',66.0,1.5,1.7,.55,.55),('n3',31.0,1.4,1.7,.65,.55)],101:[('n3',111.0,1.3,1.6,.5,.6)]}
PHOTOS={24:[('seal1',.5,.5)],29:[('ray0',.5,.5)],30:[('jelly0',.5,.45)],31:[('turtle1',.5,.5),('mola3',.5,.5)],32:[('kelp0',.5,.5)],62:[('nerka4',.5,.5)]}
CRED_={**json.load(open(DL+'inat_cred.json')),**json.load(open(DL+'inat_cred2.json'))}
_clip=[None,None]
def clip_frames(f,start,dur):
    key=(f,start)
    if _clip[0]!=key:
        _clip[1]=None
        wh=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',DL+f+'.mp4']).decode().strip().split(',')
        w,h=int(wh[0]),int(wh[1])
        p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(start),'-t',str(dur+.3),'-i',DL+f+'.mp4','-vf','fps=30','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);L=[]
        while True:
            b=p.stdout.read(w*h*3)
            if len(b)<w*h*3: break
            L.append(np.frombuffer(b,np.uint8).reshape(h,w,3))
        _clip[0]=key;_clip[1]=L
    return _clip[1]
def kb(im,z,cx,cy):
    h,w=im.shape[:2];k=max(W/w,H/h)*z
    cx=min(max(cx*w,W/2/k),w-W/2/k);cy=min(max(cy*h,H/2/k),h-H/2/k)
    return cv2.warpAffine(im,np.float32([[k,0,W/2-k*cx],[0,k,H/2-k*cy]]),(W,H),flags=cv2.INTER_CUBIC)
def grade(v): return cv2.convertScaleAbs(v,alpha=1.14,beta=-14)
@functools.lru_cache(8)
def photo(nm):
    im=cv2.imread(DL+nm+'.jpg')
    return im
def real(n,el,dur):
    L=CLIPS[n];m=len(L);i=min(m-1,int(el/(dur/m)));f,st,z0,z1,cx,cy=L[i];el2=el-i*dur/m;d=dur/m
    fr=clip_frames(f,st,d)
    return grade(kb(fr[min(len(fr)-1,int(el2*30))],z0+(z1-z0)*min(1,el2/d),cx,cy))
# ================= textos
AN=NV+'Anton.ttf'
@functools.lru_cache(2000)
def txt(t,size,col=(255,255,255),stroke=9,box=None,key=None):
    f=ImageFont.truetype(AN,size);b=f.getbbox(t,stroke_width=stroke);w,h=b[2]-b[0],b[3]-b[1];p=26 if box else 4
    im=Image.new('RGBA',(w+2*p,h+2*p));d=ImageDraw.Draw(im)
    if box: d.rounded_rectangle([0,0,w+2*p-1,h+2*p-1],18,fill=box)
    x=p-b[0]
    for k,wd in enumerate(t.split(' ')):
        d.text((x,p-b[1]),wd,font=f,fill=(255,208,40) if k==key else col,stroke_width=stroke,stroke_fill=(0,0,0));x+=f.getlength(wd+' ')
    a=np.array(im);return a[:,:,2::-1].copy(),a[:,:,3]
def blit(fr,tx,x,y,s=1.0):
    c,a=tx
    if s!=1: c=cv2.resize(c,None,fx=s,fy=s);a=cv2.resize(a,None,fx=s,fy=s)
    h,w=a.shape;x=int(max(0,min(W-w,x)));y=int(max(0,min(H-h,y)));r=fr[y:y+h,x:x+w];a3=cv2.merge([a]*3)
    fr[y:y+h,x:x+w]=cv2.add(cv2.multiply(r,255-a3,scale=1/255),cv2.multiply(c,a3,scale=1/255))
def center(fr,tx,cx,cy,s=1.0): blit(fr,tx,cx-tx[1].shape[1]*s/2,cy-tx[1].shape[0]*s/2,s)
BOXT={n:(r[0] if False else None) for n,r in enumerate([],1)}
def table():
    out={}
    for l in open(NV+'roteirista/2026-12-29_orcas-presente-ou-isca/2-editor.md'):
        p=[x.strip() for x in l.split('|')]
        if len(p)>7 and p[1].isdigit(): out[int(p[1])]=p[6]
    return out
BOXT=table();BOXT[72]='RISCO DISPARA';BOXT[85]='QUASE NINGUÉM'
CAPS_={1:'A OFERTA',13:'OS DOIS IRMÃOS',24:'A FOCA E A LISTA',38:'A ORCA QUE USAVA ISCA',48:'O DETALHE',61:'O QUE A COMIDA SIGNIFICA',75:'O QUE NINGUÉM SABE',85:'O LUGAR QUE RESPONDEU',99:'PRESENTE OU ISCA?'}
def chapter(n): return CAPS_[max(k for k in CAPS_ if k<=n)]
KEY={'orca','foca','espera','presente','isca','canadá','isolado','trinta','quatro','oceanos','chega','larga','olhando','sete','não','novo','armadilha','irmãos','akela','quiver','acaso','recado','restaurante','salada','água','baleia','aparece','bote','morte','cativeiro','insistir','família','setenta','mãe','filho','anos','sobrevivência','cuidar','cinco','brincadeira','sobra','curiosidade','ninguém','estudando','aceitou','caça','thaua','língua','tom','último','pergunta','resposta','comida','gaivota','você','detalhe','perto','alcance'}
norm=lambda s:''.join(ch for ch in s.lower() if ch.isalnum())
caps=[];j=0
while j<len(words):
    k=j+1
    while k<len(words) and k-j<5 and words[k-1][2][-1] not in '.?!,:' and words[k][3]==words[j][3] and len(' '.join(w[2] for w in words[j:k+1]))<=30: k+=1
    g=words[j:k];t_=' '.join(w[2].rstrip(',:') for w in g)
    ky=next((q for q,w in enumerate(g) if norm(w[2]) in KEY),None)
    caps.append([g[0][0],g[-1][1],t_,ky]);j=k
for k in range(len(caps)-1): caps[k][1]=min(caps[k+1][0],caps[k][1]+.5)
yy,xx=np.mgrid[0:H,0:W]
VIG=cv2.merge([(np.clip(1.1-.35*(((xx-960)/1150)**2+((yy-540)/720)**2),.6,1)*255).astype(np.uint8)]*3)
rg=np.random.default_rng(4)
GR=[(rg.integers(0,9,(H,W),np.uint8)) for _ in range(5)]
# ================= mapas e animacoes
def A(n,t,el,dur):
    s,c=surf()
    if n==14:
        village(c,t);z=1+.08*el/dur;return kb(arr(s),z,.5,.55)
    if n==3 or n==99:
        v=sc3(t,el,dur) if n==3 else None
        if n==3: return v
        bg(c,'0d3d5c','02101f');seal(c,960,590+10*math.sin(t*2),720,-.05)
        c.move_to(1180,0);c.line_to(740,H);c.set_line_width(10);rgb(c,'3fe0ff');c.stroke()
        bow(c,560,400,1.3,t,1 if el<dur*.55 else (.3+.3*abs(math.sin(el*4))))
        if el>dur*.55: bow(c,560,400,1.3,t,.0)
        hook(c,1400,400,1.0,t,1-ease((el-dur*.2)/1.0))
        if el>dur*.55:
            c.save();c.rectangle(0,0,560,H);c.clip();bow(c,560,400,1.3,t,1);c.restore()
        return arr(s)
    if n==23:
        bg(c)
        a=pop(el,.1);b=pop(el,dur*.33);m=ease((el-dur*.66)/.6)
        if m<1:
            for x,k in ((760,a),(1160,b)):
                if k>0: c.arc(x+(960-x)*m,520,60*k*(1+.1*math.sin(t*5)),0,7);rgb(c,'ffd028',1-m);c.fill()
        if m>0:
            c.translate(960,500);c.scale(m,m);rrect(c,-430,-230,860,420,120);rgb(c,'eef8fb');c.fill();poly(c,[(-180,185),(-260,330),(-40,188)]);c.fill()
        return arr(s)
    if n==27:
        mapbg(c);mapa(c,W50,10,12,5.0,1.0)
        o=(960+(-137)*5.0,540-(50.6-12)*5.0)
        for k,(lo,la) in enumerate(SPOTS[1:]):
            lo2=((lo-10+180)%360)-180;x,y=960+lo2*5.0,540-(la-12)*5.0;v=ease((el-k*.18)/1.2)
            if v>0:
                mx,my=(o[0]+x)/2,min(o[1],y)-160
                P=bez([o,(mx,my),(mx,my),(x,y)],60);P=P[:max(2,int(len(P)*v))]
                c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_line_width(5);rgb(c,'ffd028',.9);c.stroke()
                if v>=1: dot(c,x,y,t+k*.2,1,11)
        dot(c,o[0],o[1],t,1,16);return arr(s)
    if n==28:
        under(c,t,'0a4558','020d1c');k=ease((el-.2)/.9)
        c.translate(960,540)
        for sg in (-1,1):
            c.save();c.scale(sg*max(.04,k),1);rrect(c,0,-380,620,760,24);rgb(c,'f4ead2');c.fill_preserve();c.set_line_width(10);rgb(c,'b8862b');c.stroke();rrect(c,30,-350,560,700,16);c.set_line_width(4);c.stroke();c.restore()
        if k>.95:
            lab(c,'CARDÁPIO',0,-240,110,'b8862b')
            for i,(nm) in enumerate(('ARRAIA','ÁGUA-VIVA','TARTARUGA','PEIXE-LUA','ALGA')):
                lab(c,nm,310 if i>2 else -310,(-60+i*130) if i<3 else (-60+(i-3)*130),86,'3b2a12',pop(el,1.3+i*.2))
        return arr(s)
    if n==34:
        k=ease((el-dur*.35)/.8);bg(c,'0a2038' if k<.5 else '072132','01070f')
        dots34(c,el,lambda i:(('3fe0ff',1,34*(1+.1*math.sin(t*4+i))) if i%3==1 and k>i/60 else ('ffd028',1-.45*k,34)),280)
        return arr(s)
    if n==37 or n==3:
        under(c,t,'06293c','01060e');v=ease(el/.6);hook(c,1000,440-500*(1-v),1.35,t)
        return arr(s)
    if n==64:
        bg(c)
        for i in range(10):
            x=420+(i%5)*270;y=380+(i//5)*300;v=pop(el,.3+i*.22,.25) if i<7 else 0
            for side in (0,1):
                c.save();dx=(-1 if side==0 else 1)*22*v;c.translate(dx,(-14 if side==0 else 14)*v)
                c.rectangle(x-150 if side==0 else x,y-90,150,180);c.clip();fish(c,x,y,230,col='ff8c1a');c.restore()
        return arr(s)
    if n==65:
        bg(c);P=(960,300)
        kids=[(400,700),(770,760),(1150,760),(1520,700)]
        for i,(x,y) in enumerate(kids):
            v=pop(el,.4+i*.3,.5)
            if v>0: c.move_to(*P);c.line_to(P[0]+(x-P[0])*v,P[1]+(y-P[1])*v);c.set_line_width(8);rgb(c,'ffd028');c.stroke()
        for i,(x,y) in enumerate([P]+kids):
            v=1 if i==0 else pop(el,.8+(i-1)*.3)
            if v<=0: continue
            c.arc(x,y,150 if i==0 else 120,0,7);rgb(c,'0e4a62');c.fill_preserve();c.set_line_width(7);rgb(c,'ffd028' if i==0 else '3fe0ff');c.stroke()
            orca(c,x,y+14,230 if i==0 else 180,t+i,fin=.6 if i in (0,2) else 1.2)
        lab(c,'MÃE',960,120,80,'ffd028')
        return arr(s)
    if n==75:
        bg(c);card(c,'OBSERVADO',el)
        dots34(c,el,lambda i:('ffd028',1,30) if i<min(33,int(max(0,el-.8)/(dur*.5)*33)+1) and el>.8 else ('3fe0ff',.25,30),440)
        return arr(s)
    if n in (76,77):
        sea_side(c,t,430);orca(c,620,600,850,t*.5,0,amp=.3);water_line(c,t)
        if n==76:
            k=min(5,int(el/(dur*.85)*5)+1);clockface(c,1430,470,230,k/60,f'{k} s')
        else:
            v=ease(el/(dur*.7));sec=int(300*v);c.arc(300+1500*v,200-90*math.sin(math.pi*v),55,0,7);rgb(c,'ffd028');c.fill()
            clockface(c,1430,520,230,v*5,f'{sec//60}:{sec%60:02d}')
        return arr(s)
    if n==80:
        bg(c)
        lab(c,'DÁ',560,560,240,'ffffff');lab(c,'ESPERA',1330,560,240,'ffffff')
        if el>.6: c.arc(560,760,80,0,7);rgb(c,'0e4a62');c.fill();check(c,560,760,pop(el,.6))
        v=pop(el,dur*.55)
        if v>0: lab(c,'?',1330,820,240*v+1,'ffd028')
        return arr(s)
    if n==82:
        bg(c,'10324e','01070f');card(c,'NINGUÉM SABE',el,210,150,1500,780)
        lab(c,'?',960,690,330+20*math.sin(t*3),'ffd028')
        for i,nm in enumerate(('BRINCADEIRA','SOBRA','CURIOSIDADE')):
            a=t*.45+i*2.094;lab(c,nm,960+math.cos(a)*520,590+math.sin(a)*230,62,'bff6ff',pop(el,.3+i*.3))
        return arr(s)
    if n==85:
        bg(c);keep={4,13,22,30}
        dots34(c,el,lambda i:('ffd028',1,34) if i in keep else ('ffd028' if el<.3+(i*7%34)/34*dur*.6 else '3fe0ff',1 if el<.3+(i*7%34)/34*dur*.6 else .12,34),300)
        return arr(s)
    if n==86:
        v=ease(el/(dur*.6));mapbg(c);lon=-60+v*195;lat=40-v*68;ppd=6+v*9
        for off in (0,360,-360): mapa(c,W50,lon+off,lat,ppd,.9)
        a=ease((el-dur*.55)/.4)
        if a>0:
            dot(c,960+(149.9-lon)*ppd*.9,540-(-37.07-lat)*ppd,t,a)
        out=arr(s);k=ease((el-dur*.6)/(dur*.3))
        if k>0:
            g=cv2.cvtColor(out,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
            sep=np.dstack([60+g*150,85+g*190,105+g*205]).clip(0,255).astype(np.uint8);out=cv2.addWeighted(out,1-k,sep,k,0)
        return out
    raise KeyError(n)
ANIMS={3,14,23,27,28,34,37,64,65,75,76,77,80,82,85,86,99}
# segundo enquadramento (cenas longas)
FOCO={7:(.6,.5),9:(.55,.55),10:(.6,.55),15:(.48,.4),17:(.62,.6),18:(.68,.6),19:(.5,.45),25:(.3,.55),26:(.5,.5),
 39:(.55,.62),40:(.56,.45),44:(.45,.55),50:(.55,.35),54:(.45,.55),58:(.5,.5),60:(.5,.52),67:(.62,.5),70:(.3,.6),72:(.55,.62),
 74:(.55,.52),78:(.6,.5),81:(.5,.55),83:(.6,.55),88:(.5,.65),89:(.6,.5),95:(.3,.65),100:(.5,.6)}
def base(n,t,el,dur):
    if n==1: return sc1(t,el,dur),'draw'
    if n==2: return eye_close(t,el,1.0,1.2),'draw'
    if n==103: return eye_close(t,el,1.0,1.2),'draw'
    if n==3: return sc3(t,el,dur),'draw'
    if n==4: return sc4(t,el,dur),'draw'
    if n==6: return sc6(t,el,dur)[0],'draw'
    if n==7: v=sc7(t,el,dur)
    elif n==9: v=sc9(t,el,dur)
    elif n==10: v=sc10(t,el,dur)
    elif n in CLIPS: return real(n,el,dur),'noaa'
    elif n in PHOTOS:
        L=PHOTOS[n];m=len(L);i=min(m-1,int(el/(dur/m)));nm,cx,cy=L[i];e2=el-i*dur/m
        return grade(kb(photo(nm),1.04+.10*e2/(dur/m),cx,cy)),'foto:'+nm
    elif n in ANIMS: return A(n,t,el,dur),'draw'
    elif n in (35,55,87,97):
        s,c=surf()
        if n==35: under(c,t,'0a5a78','01101f');v=el/dur;diver(c,760+260*v,560,.95+.1*v,t,-.08)
        elif n==55: under(c,t,'12708a','021428');diver(c,1100-200*el/dur,640-60*el/dur,1.25,t,-.45)
        elif n==87:
            bay(c,t,False);poly(c,[(W,H),(W,600),(1500,640),(1180,840),(1000,H)]);rgb(c,'3f6b3a');c.fill();poly(c,[(W,660),(1540,690),(1230,860),(1080,H),(1180,H),(1320,900),(W,760)]);rgb(c,'d8b878');c.fill()
            for i in range(26): x=1520+i*17;y=632-i*1.4;c.move_to(x,y-60);c.line_to(x+20,y+8);c.line_to(x-20,y+8);c.close_path();rgb(c,'14352a');c.fill()
            fin_far(c,500+20*el,720,90);fin_far(c,660+20*el,760,70)
        else: bay(c,t,True)
        return kb(arr(s),1+.09*el/dur,.55,.6),'draw'
    else:
        s,c=surf();r=D(n,t,el,dur,c)
        if r is not None:
            eye,k=r
            if k>0:
                m=eye.copy();s2,c2=surf();c2.set_source_rgba(0,0,0,0);c2.paint()
                person(c2,960,640,.7,'camera',t,dark=True)
                c2.arc(960,540,250,0,7);c2.set_line_width(10);rgb(c2,'3fe0ff',.8);c2.stroke();s2.flush()
                # reflexo dentro do olho
                s3,c3=surf();c3.arc(960,540,250,0,7);c3.clip();under(c3,t,'6fb6c4','0a2a3c');person(c3,960,640,1.0,'camera',t,dark=True)
                ins=arr(s3);mask=np.zeros((H,W),np.uint8);cv2.circle(mask,(960,540),int(250),255,-1,cv2.LINE_AA)
                z=.4+.6*k;M=np.float32([[z,0,960*(1-z)],[0,z,540*(1-z)]])
                ins=cv2.warpAffine(ins,M,(W,H));mask=cv2.warpAffine(mask,M,(W,H))
                base_=cv2.addWeighted(eye,1-k,(eye*.25).astype(np.uint8),k,0)
                a3=cv2.merge([mask]*3).astype(np.float32)/255*k
                eye=(base_*(1-a3)+ins*a3).astype(np.uint8)
                cv2.circle(eye,(960,540),int(250*z),(255,224,63),int(3+8*k),cv2.LINE_AA)
            return eye,'draw'
        v=arr(s)
    if n in FOCO and dur>3.2 and el>dur*.56:
        cx,cy=FOCO[n];v=kb(v,1.28+.05*(el-dur*.56)/dur,cx,cy)
    return v,'draw'
SELO={};
def wave_tr(v,el):
    u=el/.7
    if u>=1: return v
    x=-700+u*3300
    ys=np.arange(0,H+40,40)
    for off,col in ((0,(255,224,63)),(140,(150,120,20)),(260,(90,60,10))):
        P=[(int(x-off+60*math.sin(y*.012+u*9)),int(y)) for y in ys]+[(int(x-off-420+60*math.sin(y*.012+u*9+1)),int(y)) for y in ys[::-1]]
        cv2.fillPoly(v,[np.array(P)],col,cv2.LINE_AA)
    return v
def frame(fi):
    t=fi/F;n=max(i+1 for i in range(105) if t>=ST[i]-1e-6);el=t-ST[n-1];dur=ST[n]-ST[n-1]
    if n==105: dur=HOLD_END-ST[104]
    v,kind=base(n,t,el,dur)
    if kind=='draw': v=cv2.multiply(v,VIG,scale=1/255);v=cv2.add(v,cv2.merge([GR[fi%5]]*3))
    elif kind=='noaa': blit(v,txt('NOAA',38,(255,255,255),0,(20,140,70,235)),44,150);blit(v,txt('Imagens: NOAA Fisheries (ilustrativas)',30,(220,235,240),3),40,1030)
    else:
        nm=kind[5:];cr=CRED_[nm];au=cr.split(',')[0].replace('(c) ','') if cr.startswith('(c)') else 'domínio público (CC0)'
        blit(v,txt(f'Foto ilustrativa: {au} / iNaturalist',30,(220,235,240),3),40,1030)
    if n==6:
        v_,num=v,None
    if n==105 and t>HOLD_END:
        k=ease((t-HOLD_END)/1.0);v=cv2.convertScaleAbs(v,alpha=1-.35*k);return v
    if n in (13,39,61,86): v=wave_tr(v,el)
    blit(v,txt(chapter(n),40,(255,255,255),0,(0,120,150,230)),44,44)
    bx=BOXT.get(n,'-')
    if bx!='-' and n not in (6,75,82,91,28,80):
        a=el-(dur*.35 if n==4 else (.2 if dur>1.4 else 0))
        if a>0:
            tx=txt(bx,84,(255,255,255),6,(5,22,40,225),len(bx.split())-1);s=1+.18*max(0,1-a/.18);blit(v,tx,W-50-tx[1].shape[1]*s,50,s)
    if n==6:
        u=min(1,el/(dur*.62));num=max(1,int(round(1+33*u*u if u<1 else 34)))
        center(v,txt(str(num),230,(255,208,40),10),960,810)
        if num==34: center(v,txt('ENCONTROS  ·  4 OCEANOS',60,(255,255,255),7),960,930)
    for c0,c1,tt,ky in caps:
        if c0-.05<=t<c1:
            center(v,txt(tt,84,(255,255,255),8,None,ky),960,1025 if n==6 else (955 if kind!='draw' else 985));break
    return v
# ================= som
def rd(f): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-']),np.float32).copy()
def mix():
    n=int(TOTAL*SR);y=np.zeros(n,np.float32);g=np.random.default_rng(2)
    def put(x,at,v):
        i=int(at*SR);m=min(len(x),n-i)
        if m>0: y[i:i+m]+=x[:m]*v
    put(rd('voz.wav'),0,1.0)
    T=lambda s:ST[s-1]
    tt=np.arange(n)/SR
    blocks=[(1,13,'hidden_past',.035),(13,38,'constancy_part_three',.033),(38,61,'ossuary_6_-_air',.04),(61,75,'dreamy_flashback',.033),(75,85,'floating_cities',.03),(85,99,'constancy_part_three',.03),(99,103,'hidden_past',.032)]
    for a,b,nm,vol in blocks:
        i0=int(T(a)*SR);i1=int(T(b)*SR);x=rd(NV+f'musica/{nm}.mp3');x=np.tile(x,(i1-i0)//len(x)+2)[:i1-i0]
        x=x/(np.sqrt(np.mean(x**2))+1e-6)*vol;f=int(.7*SR);e=np.ones(len(x),np.float32);e[:f]=np.linspace(0,1,f);e[-f:]=np.linspace(1,0,f)
        if a==1: e[:f]=1
        tx=tt[i0:i0+len(x)]
        def mute(s0,s1): 
            e[:]*=1-np.clip(np.minimum((tx-s0)/.15,(s1-tx)/.3),0,1)
        for s0,s1 in ((T(2),T(2)+1.1),(T(32)+.9,T(33)+.3),(T(37)+dur_of(37)-.5,T(38)),(T(48),T(49)-.2),(T(95),T(97))): mute(s0,s1)
        if a==99: e*=np.clip((T(103)-tx)/(T(103)-T(102)),0,1)
        y[i0:i0+len(x)]+=x*e
    tm=lambda s:np.arange(int(SR*s))/SR
    low=lambda x,k:np.convolve(x,np.ones(k)/k,'same')
    def noise(s,k,dec): x=tm(s);return (low(g.standard_normal(len(x)),k)*np.minimum(1,x/.02)*np.exp(-x*dec)).astype(np.float32)
    def tone(f,s,dec,att=.005,h=0): x=tm(s);return ((np.sin(2*np.pi*f*x)+h*np.sin(4*np.pi*f*x))*np.minimum(1,x/att)*np.exp(-x*dec)).astype(np.float32)
    sea=low(g.standard_normal(n),90).astype(np.float32);sea*=(.6+.4*np.sin(np.arange(n)/SR*.9)).astype(np.float32);put(sea,0,.035)
    def splash_(at,v=.18): put(noise(.9,6,4.5),at,v)
    def stinger(at,v=.2): x=tm(1.6);put(((np.sin(2*np.pi*55*x)+.5*np.sin(2*np.pi*82*x))*np.exp(-x*2.5)).astype(np.float32),at,v)
    def tick(at,v=.18): put(tone(1800,.08,60),at,v)
    def plim(at,v=.1): put(tone(1320,.5,9,.005,.4),at,v)
    def low_(at,v=.22): put(tone(65,1.2,2.6,.05),at,v)
    def whoosh(at,v=.22): x=tm(.8);w=low(g.standard_normal(len(x)),12)*np.sin(np.pi*np.minimum(1,x/.8))**2;put(w.astype(np.float32),at,v)
    def riser(at,d,v=.12): x=tm(d);f=90+500*(x/d)**2;put((np.sin(2*np.pi*np.cumsum(f)/SR)*(x/d)**2+.6*low(g.standard_normal(len(x)),4)*(x/d)**3).astype(np.float32),at,v)
    def piano(at,freqs,gap=.55,v=.07):
        for i,f in enumerate(freqs): put(tone(f,2.0,2.2,.008,.3),at+i*gap,v)
    splash_(2.3,.22);stinger(T(3),.22);tick(T(4)+dur_of(4)*.55,.2)
    for q in range(34): tick(T(6)+dur_of(6)*.62*math.sqrt(q/33),.09)
    put(noise(1.3,3,2.2),T(5)+.2,.13);splash_(T(7)+dur_of(7)*.68,.12);low_(T(10)+.2,.25);low_(T(12)+.3)
    for s in (13,27,39,51,61,74,86): whoosh(T(s),.3 if s in (13,39,61,86) else .2)
    low_(T(22)+.2);tick(T(23)+.1);tick(T(23)+dur_of(23)*.33)
    splash_(T(20)+.55);splash_(T(26)+dur_of(26)*.55,.1)
    for k,f in enumerate((1568,2093)): put(tone(f,1.0,5,.005,.3),T(28)+.2+k*.18,.09)
    low_(T(33)+.2,.18);plim(T(33)+.25,.06)
    for q in range(3): put(noise(.9,30,1.5),T(35)+q*1.3,.18)
    riser(T(36),dur_of(36)+dur_of(37)*.6)
    low_(T(38));plim(T(40)+.7);put(noise(.5,20,7),T(42)+.2,.2);put(noise(.5,20,7),T(42)+.8,.2);riser(T(42),dur_of(42),.1)
    stinger(T(43)+.4,.3);splash_(T(43)+.45,.3)
    for a in (0,.25,dur_of(44)*.55,dur_of(44)*.62): plim(T(44)+a)
    tick(T(45)+.3,.25);tick(T(46)+.3,.25);low_(T(47)+dur_of(47)*.5,.35);stinger(T(49),.18)
    plim(T(53)+.2,.06);low_(T(53)+1.0,.18)
    for i in range(14): put(tone(500+i*40,.12,30),T(59)+dur_of(59)*.4+i*.09,.05)
    low_(T(60)+.2);put(noise(.4,3,10),T(67)+dur_of(67)*.65,.18)
    for i in range(7): plim(T(64)+.3+i*.22,.08)
    put(tone(87,.8,4,.04,.5),T(69)+.3,.16);put(tone(98,.45,5,.03,.5),T(70)+.6,.14);put(tone(73,.8,4,.03,.5),T(70)+1.05,.14)
    piano(T(72)+.3,(440,349,294,262),1.1)
    for q in range(10): tick(T(75)+.8+q*dur_of(75)*.05,.08)
    for q in range(5): tick(T(76)+q*dur_of(76)*.17,.2)
    for q in range(16): tick(T(77)+q*dur_of(77)*.7/16,.14)
    low_(T(80)+dur_of(80)*.55);low_(T(82)+.2);stinger(T(84)+.6,.14)
    for q in range(4): put(tone(90,.4,9,.005,.3),T(89)+q*1.4,.2)
    stinger(T(91),.22);splash_(T(92)+.2,.08);splash_(T(92)+1.6,.08);plim(T(93)+.2,.07)
    piano(T(97)+.3,(262,330,392,523),.7)
    tick(T(99)+dur_of(99)*.2);tick(T(99)+dur_of(99)*.55);put(tone(330,.5,6,.01,.4),T(100)+dur_of(100)*.6,.1)
    splash_(T(104)+.05,.14)
    y*=np.clip((TOTAL-tt)/1.5,0,1).astype(np.float32)
    y/=max(1,np.abs(y).max()/.95)
    w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
N=int(TOTAL*F)
def render(i,a,b):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',f'part{i}.mp4'],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(frame(f).tobytes())
    p.stdin.close();assert p.wait()==0
    print('parte',i,'ok',flush=True)
if __name__=='__main__':
    os.system('fc-list | grep -qi anton || (mkdir -p ~/.fonts && cp '+AN+' ~/.fonts/ && fc-cache -f)')
    if sys.argv[1]=='prova':
        a,b=int(sys.argv[2]),int(sys.argv[3]);ims=[]
        for n in range(a,b+1):
            d=ST[n]-ST[n-1] if n<105 else HOLD_END-ST[104]
            for u in (.3,.85):
                im=cv2.resize(frame(int((ST[n-1]+d*u)*F)),(480,270));cv2.putText(im,str(n),(8,262),0,.8,(0,255,255),2);ims.append(im)
        while len(ims)%4: ims.append(np.zeros((270,480,3),np.uint8))
        cv2.imwrite('prova.jpg',np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]))
    elif sys.argv[1]=='mix': mix()
    elif sys.argv[1]=='part':
        i,m=int(sys.argv[2]),int(sys.argv[3]);render(i,N*i//m,N*(i+1)//m)
