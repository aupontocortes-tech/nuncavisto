import cairocffi as cairo,numpy as np,cv2,json,subprocess,sys,wave,math,functools
from PIL import Image,ImageDraw,ImageFont
W,H,F,SR=1920,1080,30,48000
NV='/home/claude/nuncavisto/'
words=json.load(open('words.json'));TOTAL=round(wave.open('voz.wav').getnframes()/SR+1.0,2)
IDX=[0,11,13,21,26,32,44,58,66,73]
ST=[0]+[words[i][0]-.12 for i in IDX[1:]];EN=ST[1:]+[TOTAL]
def surf(): 
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);return s,cairo.Context(s)
def arr(s): s.flush();return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3].copy()
def rgb(c,h,a=1): c.set_source_rgba(int(h[0:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
def bez(pts,n=24):
    out=[pts[0]];p=pts[0]
    for i in range(1,len(pts),3):
        q=pts[i:i+3];q=q+[q[-1]]*(3-len(q));a,b,d=q
        for k in range(1,n+1):
            u=k/n;v=1-u
            out.append(tuple(v**3*p[j]+3*v*v*u*a[j]+3*v*u*u*b[j]+u**3*d[j] for j in (0,1)))
        p=d
    return out
def poly(c,P): 
    c.move_to(*P[0])
    for p in P[1:]: c.line_to(*p)
    c.close_path()
# ---------- orca de lado (nariz em +0.5, olhando para a direita)
BODY=bez([(.50,.005),(.49,-.045),(.40,-.10),(.26,-.125),(.10,-.15),(-.10,-.13),(-.26,-.07),(-.34,-.042),(-.40,-.025),(-.44,-.022),(-.455,-.01),(-.455,.015),(-.44,.022),(-.38,.028),(-.28,.055),(-.14,.11),(.04,.15),(.24,.135),(.37,.10),(.45,.072),(.50,.04),(.505,.025),(.50,.015),(.50,.005)])
BELLY=bez([(.487,.045),(.40,.04),(.30,.055),(.20,.07),(.10,.085),(.00,.075),(-.08,.05),(-.14,.01),(-.22,-.005),(-.30,.01),(-.33,.025),(-.25,.035),(-.14,.065),(-.11,.105),(.04,.149),(.24,.133),(.37,.098),(.45,.070),(.487,.045)],20)
PATCH=bez([(.395,-.052),(.375,-.078),(.30,-.082),(.262,-.058),(.268,-.035),(.33,-.028),(.395,-.052)],20)
SADDLE=bez([(-.03,-.132),(-.07,-.12),(-.12,-.085),(-.20,-.078),(-.17,-.115),(-.10,-.135),(-.03,-.132)],20)
def dorsal(k): return bez([(.07,-.14),(.04,-.14-.06*k),(-.01,-.14-.14*k),(-.075,-.14-.17*k),(-.04,-.14-.10*k),(-.045,-.14-.04*k),(-.085,-.128)],20)
PECT=bez([(.20,.08),(.19,.15),(.12,.235),(.04,.245),(.02,.215),(.07,.13),(.11,.09),(.14,.075),(.17,.07),(.20,.08)],20)
FLUKE=bez([(-.43,-.012),(-.47,-.02),(-.52,-.075),(-.575,-.085),(-.55,-.04),(-.53,-.01),(-.515,.0),(-.53,.012),(-.55,.045),(-.57,.09),(-.52,.075),(-.47,.025),(-.43,.015),(-.43,.005),(-.43,-.005),(-.43,-.012)],16)
def orca(c,x,y,L,t,ang=0,flip=False,fin=.75,amp=1.0,eye=True):
    def D(P):
        o=[]
        for px,py in P:
            w=max(0,.2-px)**1.7
            o.append((px*L,(py+amp*.16*w*math.sin(t*4.2+px*5))*L))
        return o
    c.save();c.translate(x,y);c.rotate(ang);c.scale(-1 if flip else 1,1)
    def fill(P,col,a=1): poly(c,D(P));rgb(c,col,a);c.fill()
    fill(FLUKE,'0b1520');fill(dorsal(fin),'0b1520')
    body=D(BODY)
    g=cairo.LinearGradient(0,-.15*L,0,.15*L);g.add_color_stop_rgb(0,.10,.17,.25);g.add_color_stop_rgb(.35,.035,.06,.10);g.add_color_stop_rgb(1,.02,.04,.07)
    poly(c,body);c.set_source(g);c.fill()
    c.save();poly(c,body);c.clip();fill(BELLY,'e8f4f7');fill(SADDLE,'6f8794',.8);c.restore()
    fill(PATCH,'f4fbfd');fill(PECT,'0e1b28')
    if eye:
        ex,ey=D([(.405,-.028)])[0]
        c.arc(ex,ey,L*.0105,0,7);rgb(c,'000000');c.fill();c.arc(ex+L*.003,ey-L*.004,L*.0032,0,7);rgb(c,'bfefff');c.fill()
    # luz de borda
    c.set_line_width(max(2,L*.004));rgb(c,'3fe0ff',.75)
    top=body[:body.index(min(body,key=lambda p:p[0]))+1]
    c.move_to(*top[2])
    for p in top[3:-6]: c.line_to(*p)
    c.stroke()
    d=D(dorsal(fin));c.move_to(*d[0])
    for p in d[1:]: c.line_to(*p)
    c.stroke()
    c.restore()
def seal(c,x,y,L,ang=0):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(L,L)
    poly(c,bez([(.50,-.02),(.49,-.13),(.34,-.16),(.24,-.11),(.08,-.17),(-.20,-.13),(-.36,-.03),(-.40,-.01),(-.45,-.08),(-.52,-.08),(-.48,0),(-.52,.08),(-.44,.08),(-.40,.02),(-.36,.04),(-.15,.15),(.12,.15),(.28,.07),(.42,.08),(.50,.05),(.50,-.02)]))
    g=cairo.LinearGradient(0,-.15,0,.15);g.add_color_stop_rgb(0,.62,.68,.72);g.add_color_stop_rgb(1,.33,.39,.45);c.set_source(g);c.fill()
    poly(c,bez([(.10,.08),(.08,.18),(-.02,.23),(-.08,.21),(-.02,.14),(.02,.09),(.10,.08)]));rgb(c,'56636e');c.fill()
    c.arc(.38,-.05,.017,0,7);rgb(c,'101820');c.fill()
    for ox,oy in ((.0,-.05),(-.1,.0),(.12,-.03),(-.2,-.04),(.05,.03)): c.arc(ox,oy,.018,0,7);rgb(c,'44515c',.6);c.fill()
    c.restore()
def fish(c,x,y,L,ang=0,flip=False,col='ffc53d'):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(-L if flip else L,L)
    poly(c,bez([(.5,0),(.35,-.2),(0,-.24),(-.28,-.05),(-.42,-.2),(-.52,-.2),(-.44,0),(-.52,.2),(-.42,.2),(-.28,.05),(0,.24),(.35,.2),(.5,0)]))
    g=cairo.LinearGradient(0,-.24,0,.24);g.add_color_stop_rgb(0,.55,.72,.80);g.add_color_stop_rgb(.5,.88,.94,.96);g.add_color_stop_rgb(1,.72,.82,.86);c.set_source(g);c.fill()
    c.move_to(-.25,0);c.curve_to(0,-.03,.2,-.03,.3,0);c.set_line_width(.035);rgb(c,col,.9);c.stroke()
    c.arc(.34,-.05,.035,0,7);rgb(c,'101820');c.fill();c.restore()
# ---------- cenarios
rng=np.random.default_rng(4);PT=rng.random((220,4))
def sea_side(c,t,hz=430):
    g=cairo.LinearGradient(0,0,0,hz);g.add_color_stop_rgb(0,.015,.04,.10);g.add_color_stop_rgb(1,.07,.20,.33);c.rectangle(0,0,W,hz);c.set_source(g);c.fill()
    for i in range(70): x,y,r,p=PT[i];c.arc(x*W,y*hz*.7,1+r*1.6,0,7);rgb(c,'cfefff',.25+.25*math.sin(t*2+p*9));c.fill()
    g=cairo.LinearGradient(0,hz,0,H);g.add_color_stop_rgb(0,.05,.42,.50);g.add_color_stop_rgb(.35,.02,.20,.33);g.add_color_stop_rgb(1,.01,.05,.12);c.rectangle(0,hz,W,H-hz);c.set_source(g);c.fill()
    for i in range(7):
        x=(i*310+60*math.sin(t*.6+i))%(W+200)-100
        g=cairo.LinearGradient(0,hz,0,H);g.add_color_stop_rgba(0,.5,1,1,.10);g.add_color_stop_rgba(.8,.5,1,1,0)
        c.move_to(x,hz);c.line_to(x+70,hz);c.line_to(x-90,H);c.line_to(x-260,H);c.close_path();c.set_source(g);c.fill()
def water_line(c,t,hz=430):
    for k,(a,col) in enumerate(((1,'4fe8ff'),(.35,'bff6ff'))):
        c.move_to(0,hz)
        for x in range(0,W+20,20): c.line_to(x,hz+k*14+7*math.sin(x*.012+t*2.1+k*2)+4*math.sin(x*.031-t*3))
        c.set_line_width(4-k*2);rgb(c,col,a);c.stroke()
def bubbles(c,t,n=90,y0=450):
    for i in range(70,70+n):
        x,y,r,p=PT[i];yy=y0+((y*(H-y0)-t*(18+40*r))%(H-y0));c.arc(x*W+12*math.sin(t*1.5+p*9),yy,2+r*4,0,7);rgb(c,'bff6ff',.22);c.fill()
def boat(c,x,y,s,t):
    c.save();c.translate(x,y+5*math.sin(t*1.7));c.rotate(.012*math.sin(t*1.3));c.scale(s,s)
    poly(c,bez([(-260,-55),(-100,-55),(150,-62),(330,-85),(300,-20),(250,40),(200,48),(0,52),(-160,52),(-245,48),(-260,0),(-260,-30),(-260,-55)]))
    rgb(c,'dfeaf0');c.fill()
    poly(c,[(-258,-5),(285,-18),(250,40),(200,48),(-245,48)]);rgb(c,'1d4666');c.fill()
    c.rectangle(-170,-150,170,96);rgb(c,'c3d4de');c.fill();c.rectangle(-150,-132,56,44);c.rectangle(-78,-132,56,44);rgb(c,'0f2d45');c.fill()
    c.rectangle(-185,-163,200,16);rgb(c,'ff9a1f');c.fill()
    c.set_line_width(6);rgb(c,'dfeaf0');c.move_to(40,-95);c.line_to(290,-112);c.stroke()
    for px in (40,120,200,280): c.move_to(px,-95-px*.06);c.line_to(px,-62);c.stroke()
    c.restore()
def splash(c,x,y,a):
    if not 0<a<.9: return
    for i in range(46):
        p=PT[i];vx=(p[0]-.5)*520;vy=-(180+p[1]*420)
        c.arc(x+vx*a,y+vy*a+650*a*a,3+p[2]*7,0,7);rgb(c,'e8fbff',max(0,1-a/.9));c.fill()
    for k in range(3):
        r=(a-k*.1)*330
        if r>0: c.save();c.translate(x,y);c.scale(1,.18);c.arc(0,0,r,0,7);c.restore();rgb(c,'bff6ff',max(0,1-a/.9));c.set_line_width(4);c.stroke()
ease=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
def sc1(t,el,dur):
    s,c=surf();sea_side(c,t);boat(c,1430,420,1.15,t)
    rel=2.0;u=ease(el/rel)
    ox=-360+u*1170;oy=930-u*415;ang=-.34*(1-ease((el-1.2)/1.0))
    if el>rel+.25: v=ease((el-rel-.25)/1.6);ox=810-v*150;oy=515+v*190;ang=.10*math.sin(math.pi*v)
    L=900
    mx,my=ox+math.cos(ang)*L*.52-math.sin(ang)*30,oy+math.sin(ang)*L*.52+math.cos(ang)*30
    if el<rel: sx,sy,sa=mx+40,my+10,ang+.25
    else:
        v=ease((el-rel)/.7);sx=(810+L*.52+40)+v*40;sy=(545+10)*(1-v)+(425)*v+7*math.sin(t*2.4);sa=(.25)*(1-v)+.04*math.sin(t*1.8)
    orca(c,ox,oy,L,t,ang);seal(c,sx,sy,240,sa);water_line(c,t);bubbles(c,t);splash(c,1330,430,el-rel-.45)
    return arr(s)
def eye_close(t,el,z0=1.0,z1=1.14):
    s,c=surf()
    g=cairo.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,.04,.30,.42);g.add_color_stop_rgb(1,.01,.06,.14);c.set_source(g);c.paint()
    for i in range(6):
        x=(i*380+50*math.sin(t*.5+i))%(W+200)-100;c.move_to(x,0);c.line_to(x+120,0);c.line_to(x-180,H);c.line_to(x-380,H);c.close_path();rgb(c,'7ff0ff',.045);c.fill()
    z=z0+(z1-z0)*min(1,el/4);L=3400*z
    orca(c,960-.355*L,560+.040*L,L,0,0,amp=0,eye=False)
    ex,ey=960-.355*L+.405*L,560+.040*L-.028*L
    r=.0135*L
    c.save();c.translate(ex,ey);c.scale(1.35,1);c.arc(0,0,r*1.25,0,7);c.restore();rgb(c,'12222e');c.fill()
    g=cairo.RadialGradient(ex,ey,r*.1,ex,ey,r);g.add_color_stop_rgb(0,.02,.02,.03);g.add_color_stop_rgb(.55,.03,.04,.06);g.add_color_stop_rgb(1,.20,.13,.09);c.arc(ex,ey,r,0,7);c.set_source(g);c.fill()
    c.arc(ex+r*.3,ey-r*.35,r*.2,0,7);rgb(c,'e8fbff',.95);c.fill();c.arc(ex-r*.35,ey+r*.3,r*.08,0,7);rgb(c,'7ff0ff',.8);c.fill()
    bubbles(c,t,60,0);return arr(s)
def sc3(t,el,dur):
    s,c=surf()
    g=cairo.RadialGradient(960,540,50,960,540,1100);g.add_color_stop_rgb(0,.05,.24,.36);g.add_color_stop_rgb(1,.01,.04,.10);c.set_source(g);c.paint()
    bubbles(c,t,80,0)
    k=ease(el/.45);c.set_line_width(10);rgb(c,'3fe0ff');c.move_to(1180,0);c.line_to(1180-440*k,H*k);c.stroke()
    pop=.6+.4*ease(el/.35)
    seal(c,960,590+10*math.sin(t*2),720*pop,-.05)
    a=ease((el-.5)/.35)
    if a>0:  # laco dourado
        c.save();c.translate(560,400);c.scale(a*1.3,a*1.3);c.rotate(-.1+.04*math.sin(t*3))
        for sg in (-1,1):
            poly(c,bez([(0,0),(sg*60,-110),(sg*190,-90),(sg*150,0),(sg*190,80),(sg*70,70),(0,0)]));rgb(c,'ffcc33');c.fill()
            poly(c,[(sg*10,10),(sg*90,150),(sg*55,145),(sg*35,175),(0,25)]);rgb(c,'ff9a1f');c.fill()
        c.arc(0,0,34,0,7);rgb(c,'ffe27a');c.fill();c.restore()
    b=ease((el-1.0)/.35)
    if b>0:  # anzol
        c.save();c.translate(1400,330-500*(1-b)+14*math.sin(t*2.6));c.set_line_cap(cairo.LINE_CAP_ROUND)
        for wd,al in ((52,.18),(26,1)):
            c.set_line_width(wd);rgb(c,'3fe0ff',al)
            c.move_to(0,-330 if b>=1 else -200);c.line_to(0,70);c.arc(-80,70,80,0,math.pi);c.line_to(-160,20);c.stroke()
            c.move_to(-160,20);c.line_to(-118,62);c.stroke()
        c.arc(0,-200,20,0,7);c.set_line_width(12);c.stroke();c.restore()
    return arr(s)
# ---------- mapas
def geo(f): 
    R=[]
    for ft in json.load(open(f))['features']:
        g=ft['geometry'];P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for p in P: R.append(np.array(p[0])[:,:2])
    return R
W50=geo('ne_50m_land.json');W10=[r for r in geo('ne_10m_land.json') if r[:,0].max()>-175 and r[:,0].min()<-50 and r[:,1].max()>25]
def mapa(c,rings,lon,lat,ppd,asp):
    c.set_line_width(2)
    for r in rings:
        x=960+(r[:,0]-lon)*ppd*asp;y=540-(r[:,1]-lat)*ppd
        if x.max()<0 or x.min()>W or y.max()<0 or y.min()>H: continue
        c.move_to(x[0],y[0])
        for a,b in zip(x[1:],y[1:]): c.line_to(a,b)
        c.close_path()
    rgb(c,'12506b');c.fill_preserve();rgb(c,'3fe0ff',.85);c.stroke()
def mapbg(c):
    g=cairo.RadialGradient(960,540,100,960,540,1200);g.add_color_stop_rgb(0,.03,.14,.24);g.add_color_stop_rgb(1,.008,.035,.09);c.set_source(g);c.paint()
    rgb(c,'3fe0ff',.07);c.set_line_width(1)
    for x in range(0,W,160): c.move_to(x,0);c.line_to(x,H)
    for y in range(0,H,160): c.move_to(0,y);c.line_to(W,y)
    c.stroke()
def dot(c,x,y,t,a=1,r=16):
    for k in range(2):
        u=(t*1.1+k*.5)%1;c.arc(x,y,r+u*70,0,7);rgb(c,'ffcc33',(1-u)*.7*a);c.set_line_width(5);c.stroke()
    c.arc(x,y,r,0,7);rgb(c,'ffcc33',a);c.fill()
def sc4(t,el,dur):
    s,c=surf();mapbg(c);u=ease((el-.2)/(dur*.75))
    lon=-100+u*(-127.0+100);lat=50+u*(50.6-50);ppd=18*(95/18)**u;asp=.63
    mapa(c,W10,lon,lat,ppd,asp)
    a=ease((el-dur*.55)/.3)
    if a>0: dot(c,960+(-126.93-lon)*ppd*asp,540-(50.59-lat)*ppd,t,a)
    return arr(s)
SPOTS=[(-127,50.6),(-150,58),(-122,36),(174,-37),(-64,-43),(15,68)]
def sc6(t,el,dur):
    s,c=surf();mapbg(c);ppd=5.0*(1+.04*el/dur);mapa(c,W50,10,12,ppd,1.0)
    u=min(1,el/(dur*.62));n=max(1,int(round(1+33*u*u if u<1 else 34)))
    for k,(lo,la) in enumerate(SPOTS):
        a=ease((u*7-k)/.8)
        if a>0:
            lo2=((lo-10+180)%360)-180;dot(c,960+lo2*ppd,540-(la-12)*ppd,t+k*.17,a,13)
    return arr(s),n
# ---------- vista de cima
def sea_top(c,t):
    g=cairo.RadialGradient(960,540,80,960,540,1200);g.add_color_stop_rgb(0,.04,.33,.43);g.add_color_stop_rgb(1,.01,.10,.19);c.set_source(g);c.paint()
    for i in range(130):
        x,y,r,p=PT[i];X=(x*W+t*14)%W;Y=y*H+6*math.sin(t*1.5+p*9)
        c.move_to(X,Y);c.curve_to(X+20,Y-8,X+40,Y-8,X+60+r*30,Y);c.set_line_width(2+r*2);rgb(c,'8ff2ff',.08+.08*math.sin(t*2+p*20));c.stroke()
def orca_top(c,x,y,L,t,ang=0):
    c.save();c.translate(x,y);c.rotate(ang)
    def D(P): return [(px*L,(py+.05*max(0,.15-px)*math.sin(t*4+px*6))*L) for px,py in P]
    def fill(P,col,a=1): poly(c,D(P));rgb(c,col,a);c.fill()
    half=bez([(.50,0),(.49,.07),(.36,.11),(.18,.12),(0,.125),(-.20,.08),(-.40,.02),(-.44,.015),(-.46,.015),(-.47,0)])
    body=half+[(px,-py) for px,py in half[::-1]]
    for sg in (1,-1):
        fill([(a,b*sg) for a,b in bez([(.20,.09),(.16,.20),(.06,.29),(-.01,.27),(.0,.19),(.06,.12),(.10,.09)])],'0c1822')
        fill([(a,b*sg) for a,b in bez([(-.43,0),(-.48,.03),(-.53,.16),(-.60,.17),(-.57,.09),(-.54,.03),(-.53,0)])],'0c1822')
    fill(body,'0a131d')
    for sg in (1,-1): fill([(a,b*sg) for a,b in bez([(.38,.045),(.37,.085),(.29,.105),(.25,.085),(.28,.055),(.33,.04),(.38,.045)])],'eefaff')
    fill(bez([(-.04,.11),(-.13,.05),(-.15,0),(-.13,-.05),(-.04,-.11),(-.09,-.04),(-.09,.04),(-.04,.11)]),'78919e',.85)
    fill(bez([(.10,0),(.02,.025),(-.08,.012),(-.12,0),(-.08,-.012),(.02,-.025),(.10,0)]),'1c3242')
    poly(c,D(body));c.set_line_width(3);rgb(c,'3fe0ff',.55);c.stroke();c.restore()
def boat_top(c,x,y,s,t):
    c.save();c.translate(x,y+4*math.sin(t*1.6));c.rotate(.02*math.sin(t*1.1));c.scale(s,s)
    hull=bez([(0,-260),(70,-190),(95,-90),(95,20),(95,120),(85,200),(75,230),(30,240),(-30,240),(-75,230),(-85,200),(-95,120),(-95,20),(-95,-90),(-70,-190),(0,-260)])
    poly(c,hull);rgb(c,'e4eef3');c.fill();c.save();c.scale(.82,.86);poly(c,hull);rgb(c,'9db6c4');c.fill();c.restore()
    c.rectangle(-55,-60,110,120);rgb(c,'eef6fa');c.fill();c.rectangle(-45,-50,90,34);rgb(c,'0f2d45');c.fill()
    c.arc(20,120,34,0,7);rgb(c,'ff8c1a');c.fill();c.arc(20,120,17,0,7);rgb(c,'2b3b46');c.fill();c.restore()
def sc7(t,el,dur):
    s,c=surf();sea_top(c,t);boat_top(c,1480,540,1.25,t)
    u=ease(el/(dur*.68));ox=-300+u*1190;rel=dur*.68
    if el>rel: ox=890-ease((el-rel)/(dur-rel))*130
    nose=ox+350
    if el<rel: fx=nose+30
    else: fx=890+380+ease((el-rel)/.8)*70
    orca_top(c,ox,540,700,t)
    for k in range(3):
        a=(el-rel-k*.25)
        if 0<a<1.2: c.arc(fx,540,40+a*150,0,7);rgb(c,'bff6ff',(1-a/1.2)*.6);c.set_line_width(4);c.stroke()
    fish(c,fx,540+5*math.sin(t*3),170,.12*math.sin(t*2))
    return arr(s)
def hand(c,x,y,s,ang=0,wave_=0):
    c.save();c.translate(x,y);c.rotate(ang+wave_);c.scale(s,s);c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0,190);c.line_to(0,620);c.set_line_width(175);rgb(c,'ff8c1a');c.stroke()
    c.rectangle(-92,190,184,42);rgb(c,'c9650a');c.fill()
    rgb(c,'e9b48c')
    c.move_to(0,190);c.line_to(0,100);c.set_line_width(118);c.stroke()
    c.move_to(-68,110);c.curve_to(-85,10,-70,-10,-52,-12);c.line_to(62,-12);c.curve_to(85,20,75,90,62,150);c.line_to(-40,160);c.close_path();c.fill()
    for fx,l,a in ((-52,135,-.09),(-12,162,-.02),(30,152,.05),(66,115,.13)):
        c.move_to(fx,0);c.line_to(fx+l*math.sin(a),-l*math.cos(a));c.set_line_width(36);c.stroke()
    c.move_to(-60,110);c.curve_to(-110,90,-140,45,-148,5);c.set_line_width(44);c.stroke();c.restore()
def sea_low(t):
    s,c=surf();sea_side(c,t,560);return s,c
def sc9(t,el,dur):
    s,c=sea_low(t)
    fish(c,760,565+9*math.sin(t*2.2),290,.06*math.sin(t*1.7))
    u=ease(el/.5);hand(c,1420,1000-560*u,1.0,-.12,.13*math.sin((el-.6)*9) if .6<el<2.0 else 0)
    water_line(c,t,560);bubbles(c,t,60,580);return arr(s)
def sc10(t,el,dur):
    s,c=sea_low(t)
    u=ease(el/(dur*.7));ox=-330+u*600
    fx=ox+540+40
    hand(c,1520,460,1.0,-.28)
    orca(c,ox,690-60*u,980,t,-.06)
    fish(c,min(fx+70,1180),575+8*math.sin(t*2.2),270,-.05,False)
    water_line(c,t,560);bubbles(c,t,60,580);return arr(s)
# ---------- video real
class Clip:
    def __init__(s,f,start,dur):
        s.p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(start),'-t',str(dur+1),'-i',f,'-vf','fps=30,scale=1920:1080','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);s.L=[]
        while True:
            b=s.p.stdout.read(W*H*3)
            if len(b)<W*H*3: break
            s.L.append(np.frombuffer(b,np.uint8).reshape(H,W,3))
    def get(s,el,z,cx,cy):
        im=s.L[min(len(s.L)-1,int(el*30))];cx=min(max(cx*W,W/2/z),W-W/2/z);cy=min(max(cy*H,H/2/z),H-H/2/z)
        return cv2.warpAffine(im,np.float32([[z,0,W/2-z*cx],[0,z,H/2-z*cy]]),(W,H),flags=cv2.INTER_CUBIC)
def grade(v): return cv2.convertScaleAbs(v,alpha=1.14,beta=-14)
C5=Clip('../dl/n1.mp4',214.8,EN[4]-ST[4]);C8=Clip('../dl/n2.mp4',29.0,EN[7]-ST[7])
# ---------- textos
AN=NV+'Anton.ttf'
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
CAIXA={1:'ELA ESPERA',2:'PRESENTE OU ISCA?',3:'CANADÁ, 2018',5:'34 ENCONTROS',8:'7 RECUSAS',9:'DE NOVO'}
BX={k:txt(v,84,(255,255,255),6,(5,22,40,215),key=len(v.split())-1) for k,v in CAIXA.items()}
SELO=txt('A OFERTA',40,(255,255,255),0,(0,120,150,230));NOAA=txt('NOAA',38,(255,255,255),0,(20,140,70,235))
CRED=txt('Imagens: NOAA Fisheries (ilustrativas)',30,(220,235,240),3)
NUM=[txt(str(n),230,(255,208,40),10) for n in range(35)];ENC=txt('ENCONTROS  ·  4 OCEANOS',60,(255,255,255),7)
KEY={'orca','foca','espera','presente','isca','canadá','isolado','trinta','quatro','oceanos','chega','larga','olhando','sete','não','novo'}
norm=lambda s:''.join(ch for ch in s.lower() if ch.isalnum())
caps=[];j=0
while j<len(words):
    n=1
    while n<5 and j+n<len(words) and words[j+n-1][2][-1] not in '.?,!' and words[j+n][3]==words[j][3] and j+n not in IDX: n+=1
    g=words[j:j+n];t_=' '.join(w[2].rstrip(',') for w in g)
    k=next((q for q,w in enumerate(g) if norm(w[2]) in KEY),None)
    caps.append([g[0][0],g[-1][1],txt(t_,84,(255,255,255),8,None,k)]);j+=n
for k in range(len(caps)-1): caps[k][1]=min(caps[k+1][0],caps[k][1]+.5)
yy,xx=np.mgrid[0:H,0:W]
VIG=cv2.merge([(np.clip(1.1-.35*(((xx-960)/1150)**2+((yy-540)/720)**2),.6,1)*255).astype(np.uint8)]*3)
GR=[(rng.integers(0,9,(H,W),np.uint8)) for _ in range(5)]
def base(k,t,el,dur):
    if k==0: return sc1(t,el,dur),None
    if k==1: return eye_close(t,el,1.0,1.2),None
    if k==2: return sc3(t,el,dur),None
    if k==3: return sc4(t,el,dur),None
    if k==4: return grade(C5.get(el,1.9+.12*el/dur,.73,.58) if el<dur*.55 else C5.get(el,3.0,.66,.58)),None
    if k==5: return sc6(t,el,dur)
    if k==6: return sc7(t,el,dur),None
    if k==7: return grade(C8.get(el,1.5+.35*el/dur,.68,.38)),None
    if k==8: return sc9(t,el,dur),None
    return sc10(t,el,dur),None
def frame(fi):
    t=fi/F;k=max(i for i,s in enumerate(ST) if t>=s-1e-6);el=t-ST[k];dur=EN[k]-ST[k]
    v,n=base(k,t,el,dur)
    if k not in (4,7): v=cv2.multiply(v,VIG,scale=1/255);v=cv2.add(v,cv2.merge([GR[fi%5]]*3))
    else:
        blit(v,NOAA,44,150);blit(v,CRED,40,1030)
    if k==5:
        center(v,NUM[n],960,820-10,1.0);center(v,ENC,960,930) if n==34 else None
    blit(v,SELO,44,44)
    if k in BX and k!=5:
        a=el-(.25 if k!=3 else dur*.35)
        if a>0: s=1+.18*max(0,1-a/.18);tx=BX[k];blit(v,tx,W-50-tx[1].shape[1]*s,50,s)
    if k!=5:
        for c0,c1,tx in caps:
            if c0-.05<=t<c1: center(v,tx,960,985 if k not in (4,7) else 955);break
    else:
        for c0,c1,tx in caps:
            if c0-.05<=t<c1: center(v,tx,960,1025);break
    return v
# ---------- som
def rd(f): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-']),np.float32).copy()
def mix():
    n=int(TOTAL*SR);y=np.zeros(n,np.float32);g=np.random.default_rng(2)
    def put(x,at,v):
        i=int(at*SR);m=min(len(x),n-i)
        if m>0: y[i:i+m]+=x[:m]*v
    put(rd('voz.wav'),0,1.0)
    mu=rd(NV+'musica/hidden_past.mp3')[:n];mu=mu/(np.sqrt(np.mean(mu**2))+1e-6)*.035
    env=np.ones(len(mu),np.float32);tt=np.arange(len(mu))/SR
    env*=1-np.clip(np.minimum((tt-ST[1])/.15,(ST[1]+1.3-tt)/.25),0,1)  # some por 1 s
    env*=np.clip((TOTAL-tt)/.8,0,1);y[:len(mu)]+=mu*env
    tm=lambda s:np.arange(int(SR*s))/SR
    low=lambda x,k:np.convolve(x,np.ones(k)/k,'same')
    def noise(s,k,dec): x=tm(s);return (low(g.standard_normal(len(x)),k)*np.minimum(1,x/.02)*np.exp(-x*dec)).astype(np.float32)
    sea=low(g.standard_normal(n),90).astype(np.float32);sea*=(.6+.4*np.sin(np.arange(n)/SR*.9)).astype(np.float32);put(sea,0,.035)
    sp=noise(.9,6,4.5);put(sp,2.3,.22);put(sp,ST[6]+(EN[6]-ST[6])*.68,.12)
    stg=rd(NV+'musica/CREDITOS.md') if False else None
    x=tm(1.6);stinger=((np.sin(2*np.pi*55*x)+.5*np.sin(2*np.pi*82*x))*np.exp(-x*2.5)).astype(np.float32);put(stinger,ST[2],.22)
    x=tm(.08);tick=(np.sin(2*np.pi*1800*x)*np.exp(-x*60)).astype(np.float32)
    put(tick,ST[3]+(EN[3]-ST[3])*.55,.2)
    d=EN[5]-ST[5]
    for q in range(34): put(tick,ST[5]+d*.62*math.sqrt(q/33),.09)
    put(noise(1.3,3,2.2),ST[4]+.2,.13);put(noise(1.0,4,3),ST[4]+1.4,.09)
    x=tm(1.2);low_=(np.sin(2*np.pi*65*x)*np.minimum(1,x/.05)*np.exp(-x*2.6)).astype(np.float32);put(low_,ST[9]+.2,.25)
    y/=max(1,np.abs(y).max()/.95)
    w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
if __name__=='__main__':
    if len(sys.argv)>1:
        ims=[]
        for k in range(10):
            for u in (.35,.9): ims.append(cv2.resize(frame(int((ST[k]+(EN[k]-ST[k])*u)*F)),(480,270)))
        cv2.imwrite('prova.jpg',np.vstack([np.hstack(ims[i:i+4]) for i in range(0,20,4)]));print(TOTAL,[round(b-a,1) for a,b in zip(ST,EN)]);sys.exit()
    mix()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','orcas_comeco.mp4'],stdin=subprocess.PIPE)
    for f in range(int(TOTAL*F)): p.stdin.write(cv2.cvtColor(frame(f),cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close();assert p.wait()==0
