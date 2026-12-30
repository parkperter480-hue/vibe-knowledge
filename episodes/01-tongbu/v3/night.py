"""Night exteriors shared by the gait test and the two time periods."""
from functools import lru_cache
from math import cos, sin, pi
from random import Random
import film as g
from film import sk, C, grad, line, circle, halo, paint, put, surf
from street import rect, oval, poly, brass_clock, curve, fade_rect
from gait import TRAVEL


def branches(x,y,scale,seed):
    c=g.c
    rng=Random(seed)
    c.save()
    c.translate(x,y)
    c.scale(scale,abs(scale))
    def twig(x,y,r,a,depth):
        u,v=x+r*cos(a),y+r*sin(a)
        line(x,y,u,v,'071924',.92,depth*depth*.91+.8)
        if depth:
            for delta in [-.46,.29]:
                twig(u,v,r*rng.uniform(.60,.85),a+delta,depth-1)
        else:
            for j in range(9):
                c.save()
                c.translate(u+rng.uniform(-30,30),v+rng.uniform(-16,16))
                c.rotate(rng.uniform(-50,54))
                oval(0,0,rng.uniform(9,23),rng.uniform(3,9),
                     rng.choice(['09212A','0B2933','15383A','0A222A']),.88)
                c.restore()
    twig(0,0,123,-.49,4)
    c.restore()


def lantern(x,y,modern=False):
    rect(x-7,y,14,740-y,'081922')
    rect(x+5,y,2,740-y,'49707A')
    rect(x-15,687,30,54,'102229',1,5)
    if not modern:
        rect(x-17,y+24,34,26,'122329',1,6)
        circle(x,y,41,'102028')
        circle(x,y,36,'F5C97F')
        circle(x,y-3,31,'FFF2C4')
    else:
        rect(x-57,y-13,145,30,'10232B',1,5)
        rect(x-48,y+7,127,12,'FFF3CF',1,4)
    halo(x,y,185,'FFCD7B',.38)
    halo(x,y,70,'FFF3B7',.5)
    halo(x,730,230,'F6C379',.25,.27)


def pavement(width,floor,module,seed):
    rng=Random(seed)
    fade_rect(0,floor,width,1080-floor,['32545A','233F4A','102533','091824'])
    for y in [floor+36,floor+111,floor+211,floor+335]:
        line(0,y,width,y,'081922',.9,3)
        line(0,y+2,width,y+2,'618789',.52,1.4)
    for i in range(-1,int(width/module)+1):
        x=module*i+module*.5
        line(x,floor,x+46,1080,'071D2B',.86,3)
        line(x+3,floor,x+49,1080,'70A6A1',.33,1.4)
    for j in range(850):
        x=rng.random()*width
        y=rng.uniform(floor,1080)
        line(x,y,min(x+rng.uniform(4,31),width),y,'9EC8BA',rng.uniform(.012,.099),1.2)


def city(width,seed,count=25):
    rng=Random(seed)
    fade_rect(0,0,width,1080,['061322','143C4B','467172','152E38'])
    for j in range(count):
        x=j*width/count
        y=rng.uniform(108,359)
        rect(x,y,width/count-4,655,'0E2D3B',.85)
        for k in range(8):
            rect(x+12,y+44*k,18,25,rng.choice(['9AB4A4','FFC982','193745']),.39)
    for j in range(76):
        x,y=rng.uniform(0,width),rng.uniform(220,610)
        circle(x,y,rng.uniform(2,8),'FDD687',rng.uniform(.1,.55))


@lru_cache(None)
def skyline():
    s=surf(TRAVEL//2,1080)
    city(TRAVEL//2,322,10)
    halo(372,363,355,'58ACA0',.18)
    rect(0,0,TRAVEL//2,630,'051624',.38)
    return s.makeImageSnapshot()


@lru_cache(None)
def walkway():
    # One 1488 px repeat exactly matches the three-second camera travel.
    w=TRAVEL
    s=surf(w,1080)
    for x in [244,1046]:
        for edge in [-w,0,w]:
            branches(x+edge,181,1.15,x)
            branches(x+edge,233,-1.13,x+56)
        rect(x-15,150,34,645,'09212B',.94,14)
    rect(0,579,w,180,'163941')
    for i in range(36):
        x=22+i*41
        y=586-i%5*9
        circle(x,y,32+i%6*3,'132F35')
        circle(x-12,y-13,9,'215051')
    rect(0,582,w,12,'10242A')
    rect(0,589,w,2,'689597')
    for i in range(16):
        rect(40+i*93,592,8,140,'112832')
    rect(0,707,w,52,'102330')
    rect(0,707,w,5,'56818A')
    pavement(w,752,248,123)
    lantern(620,205)
    halo(620,860,365,'FFCC87',.30,.58)
    for j in range(11):
        x,y=99+j*129,505+32*sin(j*1.22)
        halo(x,y,36,'F7CB6D',.25)
        circle(x,y,2.5,'FFEAB3')
    return s.makeImageSnapshot()


def bread(x,y,r,angle=0,long=False):
    g.c.save()
    g.c.translate(x,y)
    g.c.rotate(angle)
    g.c.scale(r/30, r/(62 if long else 30))
    oval(0,1,30,16,'834324')
    oval(0,-2,29,14,'C97C39')
    oval(0,-4,26,11,'E5A557')
    for j in [-13,0,13]:
        line(j-4,0,j+2,-12,'96532B',1,3)
        line(j-2,1,j+4,-11,'FFDC88',1,2)
    g.c.restore()


def display(bakery):
    # The main dial stays registered with A. Small clocks occupy only two bays.
    if not bakery:
        brass_clock(1120,300,120,-2.2,.032)
        brass_clock(746,320,56,-1.55,1.9)
        for x,r in [(458,41),(1451,38)]:
            rect(x-54,464,108,86,'54382A',1,14)
            rect(x-60,539,120,15,'281E1D',1,5)
            brass_clock(x,496,r,.83,-1.93)
        return
    for x in [458,1120]:
        for j in [-1,0,1]:
            bread(x+j*23,356,51,-88+j*12,True)
        rect(x-52,374,104,51,'855435',1,13)
        for yy in [383,395,407,418]:
            line(x-47,yy,x+47,yy,'B88047',1,4)
    for x,y in [(1456,421),(464,552),(1109,552),(1456,552)]:
        rect(x-89,y-5,178,11,'573827',1,4)
        rect(x-86,y-8,172,4,'E6B566',1,1)
        for j in [-1,0,1]:
            bread(x+j*54,y-21,25+2*(j%2),j*5)


@lru_cache(None)
def shop(era):
    # Stable architecture, light colour and exposure across both ages.
    adult=era!='童年'
    s=surf()
    city(1920,498)
    for x in [65,1704]:
        branches(x,246,1.3,x)
    rect(261,0,1398,748,'0B202A')
    rect(296,32,1329,597,'694C35')
    fade_rect(318,77,1284,518,['372E29','624633','8C613B','3A3231'])
    for x in range(338,1598,50):
        rect(x,152,2,437,'261F1C',.25)
    for x in [468,752,1120,1453]:
        halo(x,324,181,'FFC56D',.42,1.33)
    for y in [427,555]:
        rect(320,y,1279,14,'2D2621')
        rect(320,y,1279,3,'DDAC69')
        rect(320,y+14,1279,9,'100E0C',.25)
    if era!='成年街景':
        display(adult)
    else:
        # Reflections leave traces of the lit shop, without giving away the bread.
        rect(318,140,1282,446,'12303C',.54)
        for j in range(15):
            x=327+j*85
            y=312+74*sin(1.21*j)
            rect(x,y,80,580-y,'173541',.36)
            for k in range(3):
                rect(x+14,y+37+k*44,13,18,'E4B87D',.18+.11*sin(j*4+k))
    for x in [394,744,844,1289,1560]:
        poly([(x,127),(x+38,127),(x-93,586),(x-139,586)],'D4FFFF',.063)
    for x in [303,584,899,1304,1592]:
        rect(x,95,25,518,'122329')
        rect(x+21,95,4,511,'846545')
    for x in [267,1616]:
        rect(x,0,40,741,'183842')
        rect(x+7,0,3,730,'57716E')
    rect(292,590,1334,23,'142830')
    rect(287,586,1344,6,'BD905A')
    rect(295,616,1330,122,'142F39')
    for x in range(309,1600,164):
        rect(x,631,149,90,'29454A')
        rect(x+4,635,141,81,'142B31')
    rect(241,0,1440,105,'0D2228')
    for i in range(18):
        x=241+i*80
        col=['563A32','886B4B'][i%2]
        rect(x,0,80,103,col)
        oval(x+40,103,40,18,col)
    for x in [463,750,1120,1456]:
        line(x,120,x,148,'252523',1,4)
        poly([(x-40,167),(x-15,144),(x+15,144),(x+40,167)],'182A2F')
        oval(x,168,36,5,'FFE8AC')
        halo(x,176,98,'FFDA89',.46,.92)
    pavement(1920,741,165,123)
    for x in [485,1120,1456]:
        halo(x,761,262,'F6C479',.26,.32)
    lantern(150,155,adult)
    branches(4,85,1.3,337)
    branches(1916,101,-1.2,52)
    return s.makeImageSnapshot()
