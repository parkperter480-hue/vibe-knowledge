"""Side-view beetle rig and leaf. Local coordinates in a plane along the leaf."""
from functools import lru_cache
from math import pi, sin, cos, radians
from random import Random
import film as g
from film import sk, C, R, P, sm, mix, circle, line, grad, paint, put, box, surf


def path(start,*segments):
    p=sk.Path()
    p.moveTo(*start)
    for s in segments:
        if len(s)==6:
            p.cubicTo(*s)
        elif len(s)==4:
            p.quadTo(*s)
        elif len(s)==2:
            p.lineTo(*s)
        else:
            p.close()
    return p


def draw(q,h,a=1,w=0):
    g.c.drawPath(q,paint(h,a,w) if isinstance(h,str) else h)


def stroke(h,a,w,*coords):
    draw(path(*coords),h,a,w)


def ramp(x,y,X,Y,*colors):
    return grad(x,y,X,Y,[C(h) for h in colors])


def oval(x,y,w,h,col,a=1):
    g.c.drawOval(R(x-w,y-h,w*2,h*2),paint(col,a))


@lru_cache(None)
def light_disk(h):
    old=g.c
    surface=surf(320,320)
    stops=[0,.07,.16,.31,.53,.79,1]
    shades=[C(h,q) for q in (1,.98,.87,.58,.26,.058,0)]
    g.c.drawCircle(160,160,160,sk.Paint(Shader=sk.GradientShader.MakeRadial(
        (160,160),160,shades,stops)))
    g.c=old
    return surface.makeImageSnapshot()


def bloom(x,y,r,h,a,ratio=1):
    if a<=.001:
        return
    p=P(a)
    p.setBlendMode(sk.BlendMode.kPlus)
    g.c.drawImageRect(light_disk(h),R(x-r,y-r*ratio,2*r,2*r*ratio),g.sample,p)


def ink_surface(w,h,ox,oy):
    old=g.c
    s=surf(w,h)
    g.c.translate(ox,oy)
    return old,s


def finish(old,s):
    g.c=old
    return s.makeImageSnapshot()


@lru_cache(None)
def leaf():
    old,s=ink_surface(1650,570,420,-76)
    rng=Random(69)
    blade=path((-372,120),(-186,109,33,132,249,121),
               (580,104,970,175,1200,232),(1200,598),
               (877,425,468,295,83,230),(-134,193,-214,165,-372,120),())
    g.c.save()
    g.c.clipPath(blade,True)
    draw(blade,ramp(30,112,26,294,'285954','134440','0A2E2E','041F23','03151D'))
    for j in range(95):
        y=120+j*1.1
        stroke('99D5A2' if j%3 else '031D26',rng.uniform(.03,.15),rng.uniform(.3,1.65),
               (-379,119),(-73,y,155,y+rng.uniform(-9,10),873,y*2.13-131))
    for j in range(56):
        x=-270+j*21
        stroke('82D799',rng.uniform(.03,.18),rng.uniform(.55,1.6),
               (x,99),(x+47,143,x+165,187,x+249,244))
    for j in range(2200):
        circle(rng.uniform(-308,775),rng.uniform(120,275),rng.uniform(.15,1.35),
               rng.choice(['061F1C','84BE8F']),rng.uniform(.03,.25))
    g.c.restore()
    stroke('56B197',.55,2,(-370,120),(-186,109,33,132,249,121),(580,104,970,175,1200,232))
    stroke('ADDFC3',.6,1.3,(-355,119),(-198,111,-152,119,-74,119))
    for x,y,r in [(-256,117,14),(-228,116,4),(-287,118,3),(301,119,9),
                  (331,118,5),(367,117,21),(411,117,4),(439,117,8)]:
        oval(x,y+1,r*1.45,r*.26,'051A1D',.7)
        center=y-r*.58
        p=sk.Paint(Shader=sk.GradientShader.MakeRadial((x,center-r*.35),r*1.36,
                   [C('143E47'),C('071923'),C('87C7BD')],[0,.66,1]))
        g.c.drawCircle(x,center,r,p)
        circle(x,center,r,'BCE8CC',.62,1)
        oval(x-r*.35,center-r*.45,r*.24,r*.13,'EEFFE4',.92)
        circle(x+.31*r,center+.52*r,.106*r,'FFFABE',.94)
    return finish(old,s)


def on_leaf(glow,flight,fog):
    put(leaf(),-420,76)
    oval(-24,127,143,8,'051915',.58*(1-flight))
    bloom(222,144,298,'C2A537',.54*glow,.26)
    bloom(202,126,200,'FFF570',.69*glow,.06)
    bloom(367,104,23,'FFC348',glow*.82)
    bloom(302,114,14,'F8EA75',glow)
    if fog:
        bloom(371,165,450,'328574',fog*.12,.6)


@lru_cache(None)
def shell():
    old,s=ink_surface(372,140,38,78)
    q=path((-17,-31),(5,-68,137,-60,226,-37),
           (277,-24,307,-3,291,11),(274,24,105,17,20,11),
           (-7,10,-29,-9,-17,-31),())
    draw(q,ramp(0,-57,-6,21,'739888','324A4A','1D3036','0D1720','070F16'))
    g.c.save()
    g.c.clipPath(q,True)
    rng=Random(45)
    for j in range(45):
        t=j/44
        stroke('8CB9B5' if j%3 else '02060B',.09 if j%3 else .36,rng.uniform(.55,1.7),
               (-12,-37+t*50),(77,-83+t*94,235,-38+t*59,298,6+t*6))
    for _ in range(930):
        x=rng.uniform(-13,294)
        y=rng.uniform(-51,16)
        circle(x,y,rng.uniform(.18,1.03),'9EB7B3' if rng.random()>.42 else '040B0F',rng.uniform(.07,.27))
    g.c.restore()
    draw(q,'EBC771',.81,2.4)
    stroke('BAEDDA',.78,1.8,(-12,-34),(45,-70,148,-55,212,-40))
    stroke('FFCE6C',.94,2.2,(35,12),(160,18,265,24,290,11))
    return finish(old,s)


@lru_cache(None)
def membrane():
    old,s=ink_surface(448,225,28,88)
    q=path((-2,3),(76,-41,264,-76,365,-43),
           (406,-30,415,8,363,41),(295,85,202,99,109,77),
           (54,64,32,34,-2,3),())
    draw(q,grad(25,0,371,-18,[C('8FB4AB',.25),C('5C9A97',.45),
                               C('FFCF81',.22),C('9ACFCE',.48)]))
    draw(q,'9FD4C3',.82,2.3)
    g.c.save()
    g.c.clipPath(q,True)
    for j in range(30):
        stroke('A6D4C7',.125,.72,(0,4),(119,-31+j*2.7,253,-57+j*4.6,398,-49+j*4.8))
    for x,y in [(394,-25),(357,7),(379,36),(303,61),(245,87),(183,87),(111,86)]:
        stroke('CDE4C5',.65,1.7,(7,3),(117,-8+y*.4,x*.77,y*.82,x,y))
    for x,y,u,v in [(85,-19,195,-55),(178,-14,270,-53),(261,-22,337,-51),
                     (195,13,300,-7),(202,24,269,49),(306,5,373,29),
                     (165,43,276,82),(124,40,193,78),(75,27,91,59)]:
        stroke('F7DF9F',.53,1.45,(x,y),((x+u)*.5,y,u,v))
    g.c.restore()
    return finish(old,s)


def wing(angle,thick,far,light):
    c=g.c
    c.save()
    c.translate(9,-25)
    c.rotate(angle)
    c.scale(.78 if far else 1, thick)
    put(membrane(),-28,-88,.65 if far else .95)
    bloom(149,9,152,'E09B55',light*.15,.32)
    c.restore()


def case(angle,far,glow):
    c=g.c
    c.save()
    c.translate(-12,-7)
    c.rotate(angle)
    c.scale(.89 if far else 1,.8 if far else 1)
    put(shell(),-38,-78,.91 if far else 1)
    bloom(206,9,136,'DE912E',glow*.32,.11)
    c.restore()


def leg(j,far,lift,t,glow):
    hip=(-84+j*51,28+(4 if far else 9))
    knee=[(-132,57),(-42,78),(87,67)][j]
    heel=[(-175,121),(-79,122),(128,122)][j]
    d=21 if far else 0
    phase=t*3+j*1.9+far
    k=(knee[0]+d+lift*(24+9*sin(phase)), knee[1]+lift*11*cos(phase))
    h=(heel[0]+d+lift*(62+18*cos(phase)), heel[1]-lift*(21+13*sin(phase)))
    col='0A1217' if not far else '101D24'
    rim='688984' if j!=2 else 'EFB643'
    for a,b,w in [(hip,k,12),(k,h,7)]:
        line(*a,*b,col,1,w)
        line(a[0]+2,a[1]-2,b[0]+1.5,b[1]-1,rim,.48 if j!=2 else glow*.9+.08,1.65)
    circle(*k,5.2,col)
    circle(k[0]+1,k[1]-2,2.5,rim,.55)
    direction=1 if j==2 else -1
    stroke(col,1,3.8,h,(h[0]+direction*6,h[1]+lift*10,h[0]+direction*21,h[1]-2+lift*12))
    for j in range(4):
        u=.2+j*.18
        x,y=mix(k[0],h[0],u),mix(k[1],h[1],u)
        line(x,y,x+4,y-6,col,.85,1.15)


def abdomen(glow):
    # Two illuminated ventral plates, with a dark dorsal stripe and an end cap.
    q=path((-6,8),(37,-32,210,-27,274,8),(314,32,292,76,235,82),
           (178,94,37,58,-6,37),())
    draw(q,ramp(160,-18,148,76,'152F39','182229','0A151B','60442C'))
    draw(q,'061015',1,3)
    for j in range(4):
        x=33+36*j
        y=46+7*j
        stroke('69502F',.86,3,(x,-9),(x+16,23,x+2,y))
        stroke('CBAC73',.67,1,(x+3,3),(x+16,35,x+4,y))
        stroke('FFAB3D',.19+glow*.72,2.5,(x+2,y-4),(x+15,y+2,x+31,y+3))
        oval(x+20,23,3,1.8,'0C0D0E')
    for j,q in enumerate([
        path((166,16),(182,21,206,21,224,23),(231,40,229,70,217,82),
             (204,83,181,78,165,75),(174,54,174,34,166,16),()),
        path((228,23),(249,25,266,21,280,21),(295,51,272,76,223,82),
             (235,64,237,44,228,23),())]):
        draw(q,ramp(208,19,203,82,'584B32','746339','AF9053','584C2C'))
        draw(q,grad(208,18,205,85,[C(h,glow) for h in ['FF981F','FFF342','FFFFA8','FFF34C']]))
        draw(q,'FFCF56',.22+.71*glow,1.6)
        if glow>.1:
            g.c.save()
            g.c.clipPath(q,True)
            rng=Random(306+j)
            for _ in range(80):
                circle(rng.uniform(164,287),rng.uniform(22,82),rng.uniform(.35,1.2),'FFFFDF',.43*glow)
            g.c.restore()
    bloom(221,57,94,'FFF655',glow*.51,.55)
    bloom(222,55,179,'FCA927',glow*.24,.71)


@lru_cache(None)
def thorax():
    old,s=ink_surface(226,192,189,104)
    oval(-105,4,50,41,'071119')
    oval(-134,23,22,10,'0A181D')
    stroke('8CA8A4',.75,2,(-157,20),(-159,-9,-143,-19,-125,-26))
    q=path((-144,-23),(-141,-58,-109,-77,-64,-73),(-24,-70,-8,-54,2,-30),
           (-12,-14,-13,4,-15,23),(-40,35,-78,24,-101,7),(-122,-13,-149,-8,-144,-23),())
    draw(q,ramp(-71,-79,-84,26,'F5B66B','CD5528','812C21','351B18'))
    draw(q,'F7D289',.9,3.1)
    spot=path((-116,-42),(-94,-69,-56,-67,-23,-46),(-10,-32,-37,-22,-57,-29),
              (-81,-40,-91,-21,-116,-42),())
    draw(spot,ramp(-43,-62,-44,-23,'192D33','0B141E','271A1C'))
    stroke('FFF1B8',.65,2,(-134,-38),(-114,-72,-60,-76,-34,-63))
    rng=Random(115)
    for _ in range(240):
        x,y=rng.uniform(-145,-15),rng.uniform(-73,15)
        if q.contains(x,y):
            circle(x,y,rng.uniform(.3,1.2),'FFCCA2',rng.uniform(.04,.36))
    oval(-117,14,22,24,'041118')
    circle(-118,12,19,'162C32')
    circle(-117,15,17,'08161E')
    for j in range(6):
        for k in range(7):
            x,y=-132+j*5.6+2*(k%2),-2+k*5
            if (x+118)**2+(y-13)**2<270:
                circle(x,y,1.85,'94BFC6',.15)
    oval(-125,4,7,3,'C5EAE8',.85)
    circle(-130,10,2.3,'BDF1EF',.67)
    stroke('DB7042',.65,2,(-110,33),(-99,28,-99,22))
    return finish(old,s)


def antenna(t,far):
    x,y=(-139,-7) if far else (-141,6)
    for j in range(11):
        a=radians(208+(22 if far else -6)-j*3.35+
                  sin(t*3.8+far*1.8+j*.18)*(4+j*.35))
        X,Y=x+14*cos(a),y+14*sin(a)
        line(x,y,X,Y,'06121A',1,6-j*.28)
        line(x,y-1.8,X,Y-1.6,'82A8A1',.81,1.25)
        circle(X,Y,2.5-j*.09,'14232B')
        x,y=X,Y


def beetle(t,glow,lift,detail=True):
    c=g.c
    opening=sm(2.56,3.37,t)
    flap=sin(t*2*pi*6.6)
    bend=4*sin(t*3.2)+lift*10
    bloom(220,56+3.7*bend,378,'FFAE1C',glow*.36,.88)
    bloom(220,56+3.7*bend,196,'FFE41B',glow*.35)
    if opening>.01:
        case(-opening*51,True,glow)
        wing(-opening*(86+24*flap),.25+.44*opening,True,glow)
    for j in range(3):
        leg(j,True,lift,t,glow)
    c.save()
    c.rotate(bend)
    abdomen(glow)
    c.restore()
    oval(-27,9,63,42,'0C171B')
    for j in range(3):
        leg(j,False,lift,t,glow)
    if opening>.01:
        wing(-opening*(44+33*flap),.34+.44*abs(cos(t*2*pi*6.6)),False,glow)
    case(-opening*25+1.8*cos(t*3),False,glow)
    antenna(t,True)
    put(thorax(),-189,-104)
    antenna(t,False)
    if detail:
        bloom(-46,18,91,'F78E27',glow*.12,.43)
    bloom(225,60+3.75*bend,126,'F9C231',glow*.26)
