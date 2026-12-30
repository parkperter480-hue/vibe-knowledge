"""Side-view V3 movement test. Poses are expressed in a 400-unit local rig."""
from math import cos, sin, pi, radians, hypot, sqrt
from dataclasses import dataclass
import film as g
from film import line, circle, sm, mix, paint, sk
from street import head, rect, oval, poly, curve

FPS, COUNT = 30, 90
TRAVEL = 1488
DAD, BOY = 700, 440
INK = '101D29'


def hermite(t, a, b, da=0., db=0.):
    return a + (b-a)*t*t*(3-2*t) + t*(1-t)*((1-t)*da-t*db)


def keys(t, knots):
    """Piecewise cubic. Third component is the derivative per step."""
    for (a,x,dx),(b,y,dy) in zip(knots, knots[1:]):
        if t<=b:
            return hermite((t-a)/(b-a), x, y, (b-a)*dx, (b-a)*dy)
    return knots[-1][1]


@dataclass(frozen=True)
class Foot:
    x: float
    y: float
    angle: float
    support: bool

    def point(self, u, v):
        a=radians(self.angle)
        return (self.x + u*cos(a)-v*sin(a), self.y + u*sin(a)+v*cos(a))


def foot(s,step,run=False):
    # x is the ground-projected shoe origin. The heel and toe can each
    # act as a fixed world-space pivot, even while the ankle is rising.
    s%=2
    if run:
        off=.77
        contact=39
        angle=keys(s,[(0,-6,0),(.10,0,0),(.50,0,0),(.77,26,142),
                      (1.08,61,0),(1.53,22,-145),(1.89,-11,0),(2,-6,0)])
        lift=keys(s,[(0,0,0),(.77,0,0),(1.22,42,0),(1.63,26,-57),(2,0,0)])
        x=keys(s,[(0,contact,-step),(off,contact-off*step,-step),
                  (1.07,-110,0),(1.46,-38,310),(1.86,49,0),(2,contact,-step)])
    else:
        off=1.20
        contact=78
        angle=keys(s,[(0,-19,0),(.16,0,0),(.79,0,0),(1,16,150),
                      (1.20,47,120),(1.30,54,0),(1.60,15,-150),
                      (1.89,-21,0),(2,-19,0)])
        lift=keys(s,[(0,0,0),(off,0,0),(1.41,13,0),
                     (1.64,8,0),(1.81,13,0),(2,0,0)])
        x=keys(s,[(0,contact,-step),(off,contact-off*step,-step),
                  (1.29,-99,0),(1.63,-1,405),(1.93,83,0),(2,contact,-step)])
    pivot=-17 if angle<0 else 39
    a=radians(angle)
    return Foot(x+pivot*(1-cos(a)), -lift-pivot*sin(a), angle,s<=off)


def body(p,run):
    s=p%1
    if run:
        z=keys(s,[(0,177,-71),(.29,164,0),(.60,177,60),
                  (.86,185,0),(1,177,-71)])
        return -z, 11+2.6*cos(2*pi*(s-.25))
    z=keys(s,[(0,186,-30),(.15,181,0),(.55,194,0),(.88,189,-25),(1,186,-30)])
    return -z, 3+1.6*cos(2*pi*(s-.12))


def knee(hip,ankle):
    dx,dy=ankle[0]-hip[0],ankle[1]-hip[1]
    d=hypot(dx,dy)
    reach=sqrt(max(0.,89**2-d*d*.25))
    return (hip[0]+dx*.5+reach*dy/d,hip[1]+dy*.5-reach*dx/d)


def shoe(f,near,sneaker):
    c=g.c
    c.save()
    c.translate(f.x,f.y)
    c.rotate(f.angle)
    leather=('B3543A' if sneaker else '774535') if near else ('773A2C' if sneaker else '492F2C')
    edge='F6D49E' if sneaker else 'AB795C'
    poly([(-18,-2),(-18,-21),(-11,-27),(9,-26),(22,-16),
          (37,-12),(42,-6),(39,0),(-17,0)],'0B1420')
    poly([(-15,-6),(-15,-20),(-7,-25),(7,-24),(20,-15),(36,-10),(38,-6)],leather)
    line(-15,-3,37,-3,edge if near else '845942',1,4)
    for x in [9,15]:
        line(x,-20+(x-9)*.55,x-4,-16+(x-9)*.55,edge,.94,2.4)
    curve([(20,-13),(35,-12),(37,-8)],edge,1.7)
    c.restore()


def leg(hip,f,near,sneaker):
    ankle=f.point(0,-18)
    k=knee(hip,ankle)
    col='374957' if near else '1E2E40'
    for w,clr in [(41,INK),(34,col)]:
        line(*hip,*k,clr,1,w)
        line(*k,*ankle,clr,1,w-5)
    line(k[0]-11,k[1]+3,ankle[0]-12,ankle[1]-9,'7696A1',.46 if near else .18,2.5)
    shoe(f,near,sneaker)


def arm(p,run,near,amount,shade,lit,edge):
    # Counter-swing, shoulder first, then forearm. Flexion increases on recovery.
    side=-1 if near else 1
    swing=side*cos(pi*(p-.085))*amount
    upper=radians((-5-7*run)+(27+14*run)*swing)
    bend=radians((20+43*run)+side*(10+4*run)*amount*cos(pi*(p-.24)))
    x=side*(22-8*amount)+5*swing
    y=-78+2*swing
    ex,ey=x+60*sin(upper),y+60*cos(upper)
    wx,wy=ex+57*sin(upper+bend),ey+57*cos(upper+bend)
    for w,col in [(40,INK),(34,lit if near else shade)]:
        line(x,y,ex,ey,col,1,w)
        line(ex,ey,wx,wy,col,1,w-4)
    if near:
        line(x-13*cos(upper),y+13*sin(upper),ex-13*cos(upper),ey+13*sin(upper),edge,.82,3)
    c=g.c
    c.save()
    c.translate(wx,wy)
    c.rotate(-(upper+bend)*180/pi)
    oval(0,10,13,16,INK)
    oval(0,11,10,12,'F8B87F' if near else 'CE8358')
    circle(8,9,4,'EDAB73')
    rect(-16,-8,32,12,shade,1,4)
    c.restore()


def pack(p,amount):
    c=g.c
    c.save()
    # Inertia carries the bag up past take-off and down after contact.
    lag=cos(2*pi*(p-.40))
    c.translate(-39,-82+amount*7.5*lag)
    c.rotate(6+amount*5*sin(2*pi*(p-.14)))
    rect(-61,-7,66,115,INK,1,20)
    rect(-57,-4,56,106,'803430',1,16)
    rect(-52,0,48,83,'B44932',1,14)
    rect(-64,48,49,46,'AB422E',1,10)
    rect(-64,48,49,17,'D87041',1,7)
    rect(-52,57,15,10,'F7C075',1,3)
    line(-43,3,-21,3,'EEA26C',1,3)
    c.restore()


def draw_person(x,y,h,p,kind,still=False,nod=0,back=False,blink=False,
                *, pose=None,look=1,smile=None,day=False):
    boy=kind=='boy'
    son=kind=='son'
    old=kind=='old'
    walk=not still
    c=g.c
    c.save()
    c.translate(x,y)
    c.scale(h/400,h/400)
    if pose is not None:
        hy,lean,feet,walk=pose
    elif walk:
        hy,lean=body(p,boy)
        advance=TRAVEL/(10 if boy else 6)*400/h
        feet=[foot(p+i,advance,boy) for i in range(2)]
    else:
        hy,lean=-191,(8 if old else 2)
        feet=[Foot(24,0,0,True),Foot(-25,0,0,True)]
    oval(0,3,105,10,'010A10',.38 if walk else .58)
    for f in feet:
        if f.support:
            oval(f.x+9,1,38,4,'020A10',.8)
    for i in (1,0):
        leg(((-1)**i*5*cos(pi*p)*walk,hy),feet[i],i==0,boy or son)
    c.translate(0,hy)
    c.rotate(lean)
    lit,shade,edge=('39777A','20505F','97BCB3')
    if boy:
        lit,shade,edge='D49943','99522B','F7CD84'
    elif son:
        lit,shade,edge='466788','2A4260','91ABC3'
    elif old:
        lit,shade,edge='447979','284C57','A2B7AD'
    elif day:
        lit,shade,edge='795049','4E343D','D09A71'
    arm(p,boy and walk,False,walk,shade,lit,edge)
    if boy:
        pack(p,walk)
    rect(-46,-100,93,139,INK,1,24)
    rect(-43,-98,87,132,shade,1,22)
    rect(-26,-96,69,123,lit,1,20)
    line(21,-82,25,28,shade,1,4)
    line(36,-78,42,16,edge,.8,2.6)
    for yy in [-54,-24,5]:
        circle(31,yy,3.5,'EAC88D')
    rect(-19,-118,40,38,'C58156',1,6)
    if boy or son:
        lift=sin(2*pi*(p-.29))*8*walk
        poly([(-19,-94),(-64,-69),(-77,-49+lift),(-44,-43+lift*.6),(-23,-80)],'9F3827')
        rect(-47,-110,92,28,'912F25',1,14)
        rect(-44,-109,86,18,'CE4831',1,9)
        line(-30,-103,16,-101,'F79562',.9,3)
    else:
        poly([(-35,-99),(12,-68),(37,-97),(23,-109),(-19,-107)],edge)
        poly([(-15,-103),(10,-75),(24,-108)],'E4BF85')
    arm(p,boy and walk,True,walk,shade,lit,edge)
    c.translate(0,181)
    if back:
        c.scale(-1,1)
    if smile is None:
        smile=.58 if boy else .31
    head(boy,old,son,nod-lean*.83+walk*1.35*sin(2*pi*(p-.30)),look,blink,smile)
    c.restore()
