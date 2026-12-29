from lib import *
from PIL import Image,ImageDraw,ImageFont
s,c=surf()
def fundo(c,a,b):
    g=cairo.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
fundo(c,(.03,.16,.33),(.02,.42,.52))
c.save();poly(c,[(900,0),(W,0),(W,H),(660,H)]);c.clip();fundo(c,(.05,.35,.52),(.01,.09,.19))
for i in range(6):
    x=800+i*230;c.move_to(x,0);c.line_to(x+100,0);c.line_to(x-200,H);c.line_to(x-380,H);c.close_path();rgb(c,'8ff2ff',.07);c.fill()
c.restore()
orca(c,2330,600,3000,0,.02,True,amp=0,fin=1.0)
# olho maior
ex,ey=2330-.405*3000,600-.030*3000
c.arc(ex,ey,48,0,7);rgb(c,'02060a');c.fill();c.arc(ex-16,ey-16,15,0,7);rgb(c,'e8fbff');c.fill()
fish(c,900,715,520,.12,True)
c.save();c.set_line_cap(cairo.LINE_CAP_ROUND);c.restore()
hand(c,330,875,1.15,.95)
c.move_to(900,0);c.line_to(660,H);c.set_line_width(14);rgb(c,'3fe0ff');c.stroke()
c.rectangle(0,0,W,22);c.rectangle(0,H-22,W,22);rgb(c,'ff9a1f');c.fill()
s.flush();a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)
im=Image.fromarray(a[:,:,2::-1].copy());d=ImageDraw.Draw(im)
f=ImageFont.truetype('/home/claude/nuncavisto/Anton.ttf',330)
d.text((70,30),'NÃO',font=f,fill=(255,255,255),stroke_width=16,stroke_fill=(0,0,0))
d.text((70,390),'PEGA!',font=ImageFont.truetype('/home/claude/nuncavisto/Anton.ttf',260),fill=(255,208,40),stroke_width=16,stroke_fill=(0,0,0))
im.resize((1280,720),Image.LANCZOS).save('capa.jpg',quality=93)
