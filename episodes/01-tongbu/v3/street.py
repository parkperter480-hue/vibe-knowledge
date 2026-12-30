"""Procedural shopfront, walkers and the two clock-to-window edits."""
from math import pi, tau, sin, cos, sqrt, atan2, degrees
from functools import lru_cache
import random
import film as g
from film import (sk, surf, R, C, grad, paint, tx, line, polygon, circle, arc,
                  halo, star, lens, fill, sm, mix, box, put, pt, iv, ice, au)


def rect(x,y,w,h,col,alpha=1,r=0):
    p=paint(col,alpha) if isinstance(col,str) else col
    g.c.drawRoundRect(R(x,y,w,h),r,r,p)


def oval(x,y,w,h,col,a=1):
    g.c.drawOval(R(x-w,y-h,w*2,h*2),paint(col,a))


def poly(points,col,a=1):
    polygon(points,paint(col,a))


def fade_rect(x,y,w,h,colors):
    rect(x,y,w,h,grad(x,y,x,y+h,[C(c) for c in colors]))


def brass_clock(x,y,r,hour,minute):
    halo(x,y,r*1.55,'FFAD40',.28)
    for scale,col in [(1.05,'412E25'),(1.02,'C28244'),(.99,'593824'),
                      (.965,'E4A85D'),(.94,'132A2C'),(.85,'F5DD9F'),(.83,'403529')]:
        circle(x,y,scale*r,col)
    halo(x,y,r*.87,'FFBD56',.44)
    for i in range(60):
        a=i*tau/60
        line(*pt(x,y,r*(.71 if i%5==0 else .78),a),*pt(x,y,r*.82,a),
             'FFE7AC',.98,r*(.023 if i%5==0 else .007))
    circle(x,y,.62*r,'FFCE85',.5,r*.006)
    for a,h,w in [(hour,.49,.044),(minute,.76,.023)]:
        line(*pt(x,y,-r*.12,a),*pt(x,y,r*h,a),'FFE1A3',1,r*w)
    circle(x,y,.063*r,'FFCF6C')
    circle(x,y,.026*r,'5A3D29')
    arc(x,y,.985*r,-.56,.34,'FFEBA7',.9,r*.021)


def loaf(x,y,r):
    oval(x,y+6,r*1.06,r*.32,'784729')
    oval(x,y,r,r*.36,'C67532')
    oval(x,y-r*.07,r*.97,r*.31,'ECA749')
    for i in [-.47,-.14,.20,.52]:
        line(x+i*r-7,y+.035*r,x+i*r+5,y-.245*r,'A55124',.88,r*.085)
        line(x+i*r-3,y+.05*r,x+i*r+8,y-.23*r,'FFDA88',.87,r*.052)


@lru_cache(None)
def facade(lamp,bread):
    old=g.c
    s=surf()
    fade_rect(0,0,1920,1080,['071725','26515B','122633','050F18'])
    rng=random.Random(498)
    for i in range(22):
        x=i*99
        rect(x,62+rng.random()*170,96,548,'0E2935',.75)
        for j in range(5):
            rect(x+20,240+74*j,34,44,rng.choice(['D7A35E','45717B']),.24)
    for x in [32,262,1760,1888]:
        rect(x,0,37,668,'081A22',.79)
    rect(274,0,1380,765,'061921')
    rect(308,45,1312,605,'7F4A2A')
    fade_rect(327,72,1274,530,['4D3025','D99746','F5C879','AC6035'])
    for x in range(335,1600,45):
        rect(x,95,3,531,'6B4227',.12)
    for x in [470,966,1450]:
        halo(x,201,260,'FFF4B2',.51,1.53)
    if not bread:
        for x,y,r,h,m in [(490,300,79,-2,1),(730,335,104,-.8,1.8),
                          (1120,300,120,-2.2,.032),(1450,334,89,-1,2.6)]:
            brass_clock(x,y,r,h,m)
        for x in [515,816,1350,1510]:
            rect(x-58,471,116,96,'603523',1,15)
            brass_clock(x,511,43,.84,-2.06)
    else:
        for j,x in enumerate([423,619,814,1030,1226,1430]):
            if j in [0,2,5]:
                for k in range(3):
                    g.c.save()
                    g.c.translate(x-48+k*48,331)
                    g.c.rotate(-74+5*k)
                    loaf(0,0,86)
                    g.c.restore()
                rect(x-79,367,158,59,'904826',1,16)
                for yy in [381,398,412]:
                    line(x-76,yy,x+76,yy,'D3843C',1,6)
                continue
            for j in range(2):
                loaf(x+19*j,385-j*39,87-j*9)
        for x in [485,710,943,1174,1421]:
            for j in range(3):
                loaf(x+(j-1)*53,541-(j%2)*40,68)
    for y in [427,573]:
        rect(328,y,1272,19,'3D2B23')
        rect(328,y,1272,4,'F5BC6B')
        rect(328,y+18,1272,12,'4E3325',.42)
    for x in [316,592,903,1306,1595]:
        rect(x,94,21,553,'142627')
        rect(x+18,94,4,550,'704A2A')
    rect(313,106,1300,519,grad(0,94,0,620,[C('1B596B',.16),C('035265',.03),C('153B4B',.32)]))
    for x in [399,737,854,1320,1578]:
        poly([(x,140),(x+45,140),(x-89,584),(x-128,584)],'FFFEEF',.075)
    for x in [276,1610]:
        rect(x,0,45,741,'143138')
        rect(x+7,0,3,730,'547473')
        rect(x+42,0,3,738,'A27042')
    rect(297,592,1323,34,'132629')
    rect(293,590,1330,6,'E3AA6A')
    rect(296,630,1327,117,'112A30')
    for x in range(315,1600,160):
        rect(x,646,147,81,'203E41')
        rect(x+4,650,139,73,'142B31')
    rect(254,0,1422,94,'0B2026')
    for i in range(18):
        x=246+i*80
        col=['74392D','C49461'][i%2]
        rect(x,0,80,113,col)
        oval(x+40,111,40,21,col)
    rect(245,0,1440,23,'0A1B22',.55)
    for x in [465,961,1456]:
        line(x,126,x,174,'2C2A23',1,5)
        poly([(x-53,203),(x-22,164),(x+22,164),(x+53,203)],'253535')
        oval(x,204,49,6,'FFF3B6')
        halo(x,211,109,'FFF3A2',.6,.76)
    fade_rect(0,741,1920,339,['27434A','0F2633','061322'])
    halo(960,744,837,'FAB461',.42,.13)
    for y in [770,816,878,960,1070]:
        line(0,y,1920,y,'04161F',.72,3)
    for i in range(-10,11):
        x=992+163*i
        line(x,742,x+(x-960)*.45,1080,'071620',.95,4)
    for _ in range(420):
        x=rng.random()*1920
        y=742+rng.random()*301
        line(x,y,x+rng.uniform(4,57),y,au,.069,1.6)
    # Same post and pavement in both eras.
    x=152
    rect(x-11,163,22,584,'091C26')
    rect(x-24,669,48,80,'091C26',1,7)
    if lamp:
        line(x,200,x,95,'091C26',1,20)
        rect(x-61,81,178,44,'0D222C',1,8)
        rect(x-54,115,157,12,'DEF9FF',1,4)
        halo(x+26,126,177,'AEF3FF',.68,.72)
    else:
        rect(x-29,176,58,32,'061824',1,7)
        circle(x,128,62,'FFD784')
        halo(x,128,179,'FFD472',.75)
        circle(x,128,53,'FFF1B7')
    im=s.makeImageSnapshot()
    g.c=old
    return im


def curve(points,col,w):
    p=sk.Path()
    p.moveTo(*points[0])
    p.quadTo(*points[1],*points[2])
    g.c.drawPath(p,paint(col,1,w))


def head(child,elder,son,nod,look,blink,smile):
    c=g.c
    c.save()
    c.translate(3,-278)
    c.rotate(nod)
    c.scale(1.28 if child else 1,1.28 if child else 1)
    c.translate(0,-57)
    ink='242432'
    skin='FFC38F' if not elder else 'EDB083'
    hair='7B8991' if elder else ('3C2D31' if child or son else '242937')
    shine='CCD2CD' if elder else ('754838' if child or son else '455062')
    # Broad three-quarter profiles with a shared forelock for the two ages of the boy.
    oval(-7,-3,60,62,ink)
    oval(-7,-4,57,60,hair)
    oval(10,8,53,54,ink)
    oval(10,8,50,51,skin)
    oval(4,15,53,38,skin)
    oval(-37,14,15,16,ink)
    circle(-36,14,12,'F3AB7C')
    curve([(-42,13),(-36,4),(-32,18)],'B56750',3)
    oval(-4,28,13,6,'F2816A',.54)
    oval(53,25,6,4,'F2816A',.53)
    for cx in [14,51]:
        if blink:
            curve([(cx-6,13),(cx,17),(cx+5,12)],ink,3)
        else:
            oval(cx,12,7,10,'FFF0D1')
            oval(cx+look*2,12,5.8,9,ink)
            circle(cx+look*2-1,9,2,'FFF8DF')
        curve([(cx-8,-4),(cx,-9-(2 if elder else 0)),(cx+5,-6)],hair,3.8)
    if not child and not son:
        for cx,r in [(13,18),(52,14)]:
            circle(cx,12,r,'C3F6F9',.13)
            circle(cx,12,r,ink,1,3.6)
            arc(cx,12,r-3,-1,-.4,'FFF7DA',.8,2)
        line(-31,6,-5,9,ink,1,3)
        line(31,10,38,10,ink,1,3)
    curve([(34,16),(44,24),(34,25)],'B86B51',2.5)
    curve([(20,36),(31,40+smile*8),(41,34-smile*4)],'783E36',3)
    if elder:
        curve([(-7,25),(-4,25),(0,23)],'BF785C',2)
    for x,y,w,h in [(-34,-17,23,32),(-14,-40,40,28),(18,-43,37,21),(43,-30,16,13)]:
        oval(x,y,w,h,hair)
    if child or son:
        poly([(-38,-34),(-72,-45),(-47,-11),(1,-6),(29,-42)],hair)
        poly([(-39,-51),(-30,-81),(3,-58),(43,-48),(48,-38)],hair)
        poly([(-8,-39),(-18,1),(10,-16),(6,-8),(33,-28)],hair)
        curve([(-39,-38),(-21,-61),(3,-54)],shine,7)
        curve([(6,-55),(22,-54),(30,-47)],shine,4)
    else:
        poly([(-43,-34),(-30,17),(-17,-12),(4,-30)],hair)
        curve([(-42,-39),(-11,-71),(31,-48)],shine,6)
        curve([(-37,-30),(-27,-39),(-19,-40)],shine,3)
        if elder:
            curve([(-34,-19),(-22,-13),(-27,2)],'E0DFCC',7)
    curve([(29,-54),(44,-49),(53,-38)],'F6AD68',3)
    c.restore()


def actor(x,y,h,travel=0,phase=0,walk=1,child=False,elder=False,son=False,
          nod=0,flip=False,day=0,look=1,blink=False,smile=.25,back=False):
    c=g.c
    c.save()
    c.translate(x,y)
    c.scale((-1 if flip else 1)*h/400,h/400)
    dark='151C29'
    shirt,shade,edge=('347E80','1B515F','82C4BA')
    if child:
        shirt,shade,edge=('F0A339','BD5E2E','FFDA77')
    if son:
        shirt,shade,edge=('456591','2D4364','839FC1')
    if day:
        shirt,shade,edge=('99704A','66432F','D4A966')
    p=travel/(116*h/400)+phase
    dy=walk*(4*cos(p*tau)-3)
    hip=-176+dy
    oval(0,0,118,11,'030C18',.58)
    for i in [1,0]:
        a=(p+i)%2
        if a<1:
            dx=116*(.5-a)
            lift=0
        else:
            k=a-1
            dx=116*(2*sm(0,1,k)-k-.5)
            lift=34*sin(pi*k)**2
        fx=mix(18*(-1)**i,dx,walk)
        fy=-17-lift*walk
        v=fy-hip
        dist=sqrt(fx*fx+v*v)
        knee=walk*sqrt(max(0,86*86-dist*dist*.25))
        kx,ky=fx*.5+v*knee/dist,hip+v*.5-fx*knee/dist
        col='1C2537' if i else '2F3E53'
        for w,color in [(41,dark),(34,col)]:
            line(0,hip,kx,ky,color,1,w)
            line(kx,ky,fx,fy-5,color,1,w-4)
        line(kx-13,ky+4,fx-14,fy-10,'55647B',.8,3)
        rect(fx-18,fy-14,40,27,dark,1,6)
        rect(fx-17,fy,62,17,dark,1,7)
        shoe='C34D33' if child or son else '72432E'
        rect(fx-15,fy-9,32,21,shoe,1,4)
        rect(fx-15,fy-3,51,15,shoe,1,7)
        for j in [12,19]:
            line(fx+j,fy-4,fx+j-4,fy+1,'FFD9A0',1,2.7)
        line(fx-14,fy+12,fx+39,fy+12,'FFE3AC' if child or son else 'AB724B',1,5)
    c.translate(0,dy)
    c.rotate(7 if elder else 2,0,-180)
    arm=walk*cos(p*pi)*53
    line(12,-255,23+arm,-169,dark,1,36)
    line(12,-255,23+arm,-169,shade,1,30)
    circle(23+arm,-155,12,'F6AC7C')
    rect(-48,-280,96,138,dark,1,29)
    rect(-44,-278,88,132,shade,1,26)
    rect(-25,-277,69,124,shirt,1,21)
    line(23,-257,25,-149,shade,1,4)
    for y0 in [-230,-202,-174]:
        circle(31,y0,3.5,'FFDF9E')
    line(35,-258,43,-166,edge,.72,3)
    rect(-18,-307,37,39,'D58457',1,5)
    if child:
        c.save()
        c.translate(0,dy)
        rect(-92,-268,69,117,dark,1,21)
        rect(-89,-264,62,109,'923624',1,18)
        rect(-85,-261,52,79,'E55D35',1,17)
        rect(-96,-211,52,49,'BF452C',1,10)
        rect(-96,-211,52,20,'F28044',1,9)
        rect(-81,-199,19,10,'FFD475',1,3)
        line(-50,-254,-22,-266,'642C27',1,13)
        c.restore()
    line(-21,-253,-21-arm*.65,-208,dark,1,44)
    line(-21-arm*.65,-208,-6-arm,-164,dark,1,39)
    line(-21,-253,-21-arm*.65,-208,shirt,1,37)
    line(-21-arm*.65,-208,-6-arm,-164,shirt,1,32)
    line(-35,-250,-35-arm*.65,-208,edge,.86,4)
    circle(-4-arm,-150,14,dark)
    circle(-4-arm,-150,11,'FFC28E')
    line(-19-arm,-165,7-arm,-165,shade,1,10)
    if child or son:
        poly([(-20,-270),(-58,-248),(-66,-222+dy),(-35,-220),(-22,-254)],'B43529')
        rect(-48,-294,96,33,'A13424',1,16)
        rect(-46,-292,89,22,'EB5434',1,11)
        line(-32,-285,15,-283,'FF9360',.8,4)
    else:
        poly([(-38,-280),(13,-244),(40,-277),(30,-292),(-19,-292)],edge)
        poly([(-11,-285),(12,-252),(23,-289)],'FFDD9A')
    if back:
        c.scale(-1,1)
    head(child,elder,son,nod,look,blink,smile)
    c.restore()


def camera(cx,cy,z):
    g.c.save()
    g.c.translate(960,540)
    g.c.scale(z,z)
    g.c.translate(-cx,-cy)


def bridge(n,longer):
    t=(n-1440)/30
    u=sm(.42+longer,2.75+longer,t)
    z=mix(2,1.48,u)
    camera(mix(940,793+81*max(0,t-2),u),mix(410,619,u),z)
    put(facade(False,False))
    # Upper brass rim and minute hand stay registered with the outgoing phase plot.
    if u<1:
        halo(1120,300,515,'F6CF8B',.09*(1-u))
        arc(1120,300,120,-.346,.346,au,.98*(1-u),5)
    x=377+t*184
    actor(x,762,390,(t-.7)*184,blink=1520<=n<1524)
    actor(x-146-22*t,766,253,(t-4/3)*162,child=True,
          nod=-16*sm(1,3,t),blink=1561<=n<1565)
    g.c.restore()


@lru_cache(None)
def glass():
    # The warm shelves are revealed only after the son has stopped.
    old=g.c
    s=surf()
    put(facade(True,True))
    fade_rect(324,143,1280,444,['173845','477481','80A09F','315461'])
    for j in range(16):
        x=325+j*80
        y=214+57*sin(1.27*j)
        rect(x,y,74,586-y,'234755',.54)
        for k in range(3):
            rect(x+14,y+40+k*62,19,25,'FFD186',.25+.17*sin(j*4+k))
    for x in [434,747,1030,1420]:
        poly([(x,143),(x+76,143),(x-61,587),(x-121,587)],'DEF7F1',.11)
    for x in [592,903,1306]:
        rect(x,142,22,446,'142627')
        rect(x+18,142,3,446,'846445')
    im=s.makeImageSnapshot()
    g.c=old
    return im


def blink(n,offset=0):
    return (n+offset)%133<4


def stopwalk(n,stop,dest,speed,slow=15):
    t=stop-n
    if t>=slow:
        return dest-speed*(t-slow*.5),1
    u=max(t,0)/slow
    return dest-speed*slow*u*u*.5,sm(0,1,u)


def childhood(n):
    dad,wd=stopwalk(n,1734,1100,6.05)
    stride=116*253/400
    if n>=1644:
        kid,wk=stopwalk(n,1781,899,(899-235-stride)/129.5)
    else:
        kid=235+(n-1635)*stride/9
        wk=1
    if n<1710:
        camera(max(316,(dad+kid)/2+26),765,3.25)
    elif n<1800:
        v=sm(1710,1800,n)
        camera(913+50*v,585,1.29+.10*v)
    elif n<1920:
        camera(960,540,1)
    elif n<2010:
        v=sm(1920,2010,n)
        camera(994,566,1.61+.21*v)
    else:
        camera(1000+160*sm(2010,2100,n),585,1.47)
    put(facade(False,False))
    if n>=1830:
        kid,wk=stopwalk(n,1974,899,5.11)
    if n>=2027:
        wd=sm(2027,2040,n)
        dad+=max(0,n-2033)*4.48
    if n>=2034:
        wk=sm(2034,2044,n)
        kid+=max(0,n-2039)*4.48
    gaze=-22*sm(1727,1759,n)+43*sm(1964,1998,n)-21*sm(2021,2048,n)
    actor(dad,762,390,dad-1100,walk=wd,nod=gaze,day=n>=1830,
          blink=blink(n) or abs(n-1976)<3 or abs(n-2028)<3,back=1976<=n<2028,
          smile=.15+.65*sm(1972,2002,n))
    actor(kid,766,253,kid-235,walk=wk,child=True,nod=-21*sm(1700,1750,n),
          blink=blink(n,42),smile=.65)
    g.c.restore()
    if 1818<=n<1842:
        # Only the clothes and the boy's position change between these afternoons.
        star(1131,300,53,max(0,1-abs(n-1830)/12))


def alone(n):
    dad=1100+10.8*(n-2250)
    if n<2220:
        # From the other pavement. The boy watches, he does not cross the street.
        camera(960,540,1)
        put(facade(False,False))
        actor(20+(n-2100)*6.30,754,381,(n-2100)*6.30,blink=blink(n))
        g.c.restore()
        rect(0,792,1920,288,'0D1F2A')
        for x in [40,518,996,1474]:
            poly([(x+43,870),(x+327,870),(x+345,895),(x,895)],'536068')
        actor(342,1217,765,walk=0,child=True,nod=-13,blink=blink(n,63))
    elif n<2400:
        put(facade(False,False))
        if n<2334:
            actor(dad,761,390,dad-1100,blink=blink(n))
        # Let the minute hand's counterweight catch a small glint in the empty window.
        if n>2310:
            star(1120,300,28,.6*sin(pi*(n-2310)/90))
    else:
        if n<2466:
            camera(915,537,2.47)
            put(facade(False,False))
            actor(930,800,341,walk=0,child=True,blink=2430<=n<2435,
                  nod=-8+16*sm(2426,2453,n),look=1-2*sm(2428,2440,n),smile=.03)
            g.c.restore()
        else:
            put(facade(False,False))


def grown(n):
    son,ws=stopwalk(n,2772,1017,3.52,19)
    dad,wd=stopwalk(n,3075,812,2.12,20)
    if n<2880:
        dad=106+2.12*(n-2580)
    if n<2580:
        camera(960,540,1)
    elif n<2670:
        camera(660,600,1.40)
    elif n<2790:
        v=sm(2670,2777,n)
        camera(705+84*v,574,1.41+.11*v)
    elif n<2880:
        camera(1078,500,1.97)
    elif n<2970:
        camera(1180,379,2.31)
    elif n<3060:
        camera(876,592,1.39+.21*sm(2970,3060,n))
    elif n<3150:
        camera(930,472,2.42)
    elif n<3240:
        camera(930+156*sm(3150,3240,n),595,1.44)
    else:
        camera(min(1490,1152+(n-3240)*3.18),708,2.68)
    reveal=sm(2877,2896,n)
    put(glass())
    if reveal:
        put(facade(True,True),a=reveal)
    if n>=3160:
        wd=sm(3160,3176,n)
        ws=sm(3168,3183,n)
        dad+=max(0,n-3170)*3.18
        son+=max(0,n-3178)*3.18
    if n<2880 or n>=2970:
        actor(dad,762,374,(n-3180)*3.18 if n>=3160 else dad-812,walk=wd,elder=True,
              nod=6-16*sm(3063,3105,n)+12*sm(3154,3180,n),
              blink=blink(n,46),smile=.03+.93*sm(3096,3136,n))
    if not 2880<=n<2970:
        actor(son,768,412,(n-3184)*3.18 if n>=3168 else son-1017,walk=ws,son=True,
              nod=10*sm(2691,2766,n)-6*sm(3100,3148,n),
              blink=blink(n,87) or any(abs(n-hit)<3 for hit in [2714,2790,3102,3150]),
              back=2714<=n<2790 or 3102<=n<3150,
              smile=.08+.64*sm(3081,3134,n))
    g.c.restore()


def street(n,forest):
    if n<2100:
        childhood(n)
    elif n<2490:
        alone(n)
    elif n<3330:
        grown(n)
    else:
        put(forest)
    if n>=3240:
        if n<3330:
            put(forest,a=sm(3268,3330,n))
        for i,x in enumerate([779,1141]):
            y=636-178*sm(3260,3340,n)-31*sin((n-3240)/71+i)
            a=sm(3254+4*i,3276+4*i,n)*sm(3332,3300,n)
            t=n-3344-i*4
            a+=sm(-5,0,t)*sm(63,27,t)
            if a>0:
                lens(x,y,95,.96*a,blue=bool(i))
        for j in range(84):
            t=n-3367-(j*13%31)
            if t>=0:
                star(60+j*317%1800,237+j*421%488,17+j%27,.7*sm(0,9,t)*sm(54,22,t))
