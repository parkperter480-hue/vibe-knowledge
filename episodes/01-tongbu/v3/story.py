"""The window, two walks and the return to the forest. Times local to V3 trials."""
from functools import lru_cache
from math import pi, cos, sin, radians
import os
os.environ.setdefault('GAIT_DEST',os.environ['V3_OUT'])
import trial
import film as g
import sample
from film import surf, sm, mix, put, lens, line, tx, star, arc, au, iv, pt
from street import camera, rect, poly, blink
from night import shop, branches
from gait import draw_person, foot, body, Foot, TRAVEL, BOY, DAD


@lru_cache(None)
def prepare():
    sample.init_grade()
    for era in ('童年','成年街景','面包店'):
        shop(era)


def pose(kind,h,step,p,amount=1,starting=False):
    """Scale the approved leg swing to distance travelled, retaining ground pivots."""
    run = kind=='boy'
    old = kind=='old'
    normal = TRAVEL*400/(10*BOY if run else 6*DAD)
    ratio = step*400/h/normal
    hy, lean = body(p,run)
    weight = min(1,ratio)**.6
    hy = mix(-191,hy,weight)
    lean += 5 if old else 0
    feet = []
    for i,rest in enumerate((24,-25)):
        f = foot(p+i,normal,run)
        pivot = -17 if f.angle<0 else 39
        flat = (f.x-pivot*(1-cos(radians(f.angle))))*ratio
        angle = f.angle*amount*weight
        lift = -(f.y+pivot*sin(radians(f.angle)))*amount*weight
        if amount<1 and i==int(not starting):
            lift += 11*sin(pi*amount)
        x = mix(rest,flat,amount)+pivot*(1-cos(radians(angle)))
        feet.append(Foot(x,-lift-pivot*sin(radians(angle)),angle,lift<.001))
    return (mix(-191,hy,amount),mix(8 if old else 2,lean,amount),feet,amount*weight)


def location(n,kind,h,at,x,step,period,mode):
    # at = audible heel contact. The front heel stays planted as weight comes
    # forward. At restart the other foot supports the push-off into the first step.
    lead = (39/(TRAVEL*400/(10*BOY)) if kind=='boy' else 78/(TRAVEL*400/(6*DAD)))
    offset = 0
    amount = 1
    dt = n-at
    if mode=='arrive':
        amount = sm(min(19,period),0,dt)
        offset = (24*h/400-lead*step)*amount
        dt = min(dt,0)
    if mode=='leave':
        amount = sm(-min(16,period),0,dt)
        offset = ((1-lead)*step-25*h/400)*amount
        dt = max(dt,0)
    p = dt/period
    return x+offset+p*step,p,pose(kind,h,step,p,amount,mode=='leave')


def person(n,kind,at,x,step,period,mode='pass',*,h=None,y=None,**kw):
    if h is None:
        h = dict(dad=404,boy=267,old=369,son=418)[kind]
    if y is None:
        y = dict(dad=764,boy=781,old=764,son=772)[kind]
    px,p,rig = location(n,kind,h,at,x,step,period,mode)
    kw.setdefault('blink',blink(n,dict(dad=0,boy=42,old=46,son=87)[kind]))
    draw_person(px,y,h,p,kind,pose=rig,**kw)


def window(n,cx,cy,z,adult=False):
    camera(cx,cy,z)
    if adult:
        put(shop('成年街景'))
        put(shop('面包店'),a=sm(2877,2896,n))
    else:
        put(shop('童年'))
        # A moving second hand keeps time even when the street is empty.
        a = (n-1440)*pi/900
        line(*pt(1120,300,-14,a),*pt(1120,300,88,a),'ED9459',.94,1.7)


def bridge(n):
    t = (n-1440)/30
    u = sm(.42,2.75,t)
    window(n,mix(940,745+157*max(0,t-2.4),u),mix(410,594,sm(.18,.93,t)),mix(2,1.48,u))
    arc(1120,300,120,-.346,.346,au,.98*(1-u),5)
    person(n,'dad',1461,537,111,16)
    person(n,'boy',1480,452,52,9,nod=-17*sm(1,3,t))
    g.c.restore()


@lru_cache(None)
def afternoon_glass():
    """Second day's amber light and the reflected canopy, behind the walkers."""
    old = g.c
    layer = surf()
    for start,end in ((328,584),(609,899),(924,1304),(1329,1592)):
        g.c.save()
        g.c.clipRect(g.R(start,123,end-start,463))
        rect(start,123,end-start,463,'102C47',.22)
        g.halo(1136,217,630,'FFB655',.43,.83)
        g.halo(496,186,343,'FCB959',.31,1.37)
        for x,w in [(347,109),(486,15),(718,54),(1196,126),(1352,17),(1570,89)]:
            poly([(x,123),(x+w,123),(x+w-273,586),(x-273,586)],'FFDE94',.16)
        g.c.saveLayer(None,g.P(.19))
        branches(302,306,1.35,68)
        branches(1612,417,-1.18,219)
        g.c.restore()
        for x in (463,750,1120,1456):
            g.halo(x,188,134,'FFBC58',.44,1.51)
        g.c.restore()
    g.c = old
    return layer.makeImageSnapshot()


def childhood(n):
    # Dissolve only the scene. Grade and subtitle once, after compositing.
    blend = sm(1818,1842,n)
    if blend in (0,1):
        childhood_take(n, bool(blend))
        return
    childhood_take(n,False)
    g.c.saveLayer(None,g.P(blend))
    childhood_take(n,True)
    g.c.restore()


def childhood_take(n,later):
    if n<1710:
        # The tracking shoe insert is filmed farther along the pavement.
        dad = location(n,'dad',404,1734,968,128,15,'arrive')[0]
        kid = location(n,'boy',267,1788,735,51,9,'arrive')[0]
        camera((dad+kid)/2+8,766,3.12)
        put(shop('童年'),-1920,0)
        put(shop('童年'))
    elif n<1800:
        window(n,851+44*sm(1710,1800,n),569,1.3)
    elif n<1920:
        window(n,960,540,1)
    elif n<2010:
        window(n,844,571,1.53+.19*sm(1920,2010,n))
    else:
        window(n,877+161*sm(2010,2100,n),608,1.45)
    if later:
        put(afternoon_glass())
    nod = -20*sm(1727,1759,n)+39*sm(1964,1998,n)-19*sm(2021,2048,n)
    dad = (2040,968,86,18,'leave') if n>=2010 else (1734,968,128,15,'arrive')
    person(n,'dad',*dad,nod=nod,back=1976<=n<2028,
           blink=blink(n) or abs(n-1976)<3 or abs(n-2028)<3,smile=.12+.66*sm(1972,2002,n))
    kid = ((2046,735,43,9,'leave') if n>=2010 else
           (1974,735,49,9,'arrive') if later else (1788,735,51,9,'arrive'))
    person(n,'boy',*kid,nod=-21*sm(1700,1750,n),smile=.65)
    g.c.restore()


def alone(n):
    if n<2220:
        window(n,960,540,1)
        # Match the next cut in both position and phase as the foreground clears.
        # Start at the edge of the frame, then reach full pace before the cut.
        u = max(0,(2216-n)/116)
        clock = n+51*u**1.64
        person(clock,'dad',2250,968,142,13,blink=blink(n))
        g.c.restore()
        rect(0,792,1920,288,'0D1F2A')
        for x in (40,518,996,1474):
            poly([(x+43,870),(x+327,870),(x+345,895),(x,895)],'536068')
        draw_person(255,1217,765,0,'boy',still=True,nod=-13,blink=blink(n,63))
    elif n<2400:
        window(n,960,540,1)
        if n<2370:
            person(n,'dad',2250,968,142,13)
        if n>2310:
            star(1120,300,29,.6*sin(pi*(n-2310)/90))
        g.c.restore()
    elif n<2466:
        window(n,922,537,2.47)
        draw_person(930,800,341,0,'boy',still=True,blink=2430<=n<2435,
                    nod=-8+16*sm(2426,2453,n),look=1-2*sm(2428,2440,n),smile=.03)
        g.c.restore()
    else:
        window(n,960,540,1)
        g.c.restore()


def grown(n):
    if n<2580:
        cam = 960,540,1
    elif n<2670:
        cam = 621,611,1.55
    elif n<2790:
        v = sm(2670,2777,n)
        cam = 696+39*v,574,1.58+.08*v
    elif n<2880:
        cam = 926,502,1.97
    elif n<2970:
        # Raise the lower tray clear of the caption and put the text on the sill.
        cam = 1141,491,2.42
    elif n<3087:
        cam = 769,616,1.47+.14*sm(2970,3087,n)
    elif n<3150:
        cam = 853,489,2.49
    elif n<3240:
        cam = 786+161*sm(3150,3240,n),611,1.45
    else:
        cam = 989+(n-3240)*3.18,708,2.68
    window(n,*cam,adult=True)
    if not 2880<=n<2970:
        dad = ((3180,695,66.78,21,'leave') if n>=3150 else
               (3075,695,51,24,'arrive') if n>=2790 else (2490,26,40,29,'pass'))
        person(n,'old',*dad,nod=6-16*sm(3063,3105,n)+12*sm(3154,3180,n),
               smile=.03+.93*sm(3096,3136,n))
        son = (3184,885,66.78,21,'leave') if n>=3150 else (2772,885,49,21,'arrive')
        person(n,'son',*son,nod=10*sm(2691,2766,n)-6*sm(3100,3148,n),
               blink=blink(n,87) or any(abs(n-hit)<3 for hit in [2714,2790,3102,3150]),
               back=2714<=n<2790 or 3102<=n<3150,smile=.08+.64*sm(3081,3134,n))
    g.c.restore()


def ending(n, *, skip_title=False):
    # In the shorter cut, settle the two lights directly above the last line.
    # Fade the distant flashes before it appears, preserving their initial timing.
    if skip_title and n>=3420:
        n += 60
    if n>=3330:
        put(trial.forest)
    else:
        put(trial.forest,a=sm(3268,3330,n))
    shade = sm(3394,3420,n)*.36+sm(3490,3599,n)*.64
    g.fill('020913',shade)
    for j,x in enumerate((779,1141)):
        y = 674-250*sm(3260,3340,n)-104*sm(3390,3420,n)
        y -= 26*sin((n-3240)/71+j)*sm(3420,3350,n)
        a = sm(3254+4*j,3276+4*j,n)*sm(3332,3300,n)
        k = n-3344-4*j
        phase = k+60*sm(3370,3420,n) if skip_title and n<3420 else k
        a += sm(-5,0,k)*(.81+.16*cos(phase*.069))*sm(3599,3500,n)
        if a>0:
            lens(x,y,100,.95*a,blue=bool(j))
    for j in range(84):
        k = n-3367-(j*13%31)
        if k>=0:
            tail = sm(3420,3401,n) if skip_title else 1
            star(60+j*317%1800,237+j*421%488,17+j%27,.7*sm(0,9,k)*sm(60,22,k)*tail)
    if 3420<=n<3480:
        tx('同步',960,637,174,iv,1,0,tr=28,shadow=True)
    if n>=3480:
        tx('合拍不是注定，',960,520,97,iv,1,0,shadow=True)
        x = 960-11*97/2
        for text,color in [('是愿意为对方',iv),('调整节奏',au),('。',iv)]:
            x += g.tx(text,x,669,97,color,1,0,0,shadow=True)


def draw(n):
    prepare()
    s = surf()
    if n<3330:
        if n<1620:
            bridge(n)
        elif n<2100:
            childhood(n)
        elif n<2490:
            alone(n)
        else:
            grown(n)
        s = sample.grade(s.makeImageSnapshot(),'暮色')
    if n>=3240:
        ending(n)
    if n<3420:
        trial.subtitle(n)
    return s.makeImageSnapshot()
