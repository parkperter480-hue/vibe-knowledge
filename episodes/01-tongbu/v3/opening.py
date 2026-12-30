"""Standalone opening audition. Local frames 0..359, never edits episode time."""
import json
import os
import subprocess as sp
import sys
from math import cos, sin, exp
from pathlib import Path
from random import Random
from functools import lru_cache

WORK=Path(os.environ['V3_WORK']).resolve()
OUT=Path(os.environ['OPENING_OUT']).resolve()
CHECK=OUT/'验片'
FF=os.environ['FFMPEG']
sys.path[:0]=[str(WORK),str(WORK/'.deps')]
import film as g
import events
from film import sk, C, P, R, line, circle, grad, paint, sm, put, box, surf, star
from firefly import beetle, on_leaf, bloom, path, draw as fill_path
from trial import type_layer, ROWS

FPS=30
N=360
MOVIE='同步-V3-开头12秒'
SILENT=OUT/(MOVIE+'-静音.mp4')
SOUND=OUT/(MOVIE+'-事件音效.mp4')
SHEET=CHECK/'开头事件表.json'
FIRST=23
REPLY=123


def pulse(n,attack,peak,release,end):
    return sm(attack,peak,n)*sm(end,release,n)


def misty(image,r):
    c=g.c
    s=surf(image.width(),image.height())
    p=sk.Paint()
    p.setImageFilter(sk.ImageFilters.Blur(r,r,sk.TileMode.kClamp))
    g.c.drawImage(image,0,0,g.sample,p)
    g.c=c
    return s.makeImageSnapshot()


@lru_cache(None)
def backdrop():
    old=g.c
    s=surf()
    g.c.clear(C('020A12'))
    # Low-frequency moonlight between several planes of unfocused foliage.
    bloom(799,351,1062,'297988',.39,.72)
    bloom(465,606,869,'216768',.32,1.06)
    bloom(1490,254,575,'16445F',.37)
    rng=Random(720)
    for i in range(38):
        x=rng.uniform(-300,2220)
        wide=rng.uniform(7,148)
        line(x,-200,x+rng.uniform(-320,240),1250,'010B15',rng.uniform(.09,.61),wide)
    for i in range(48):
        x=rng.uniform(-100,2000)
        y=rng.uniform(-55,1040)
        if 535<x<1530 and 325<y<718:
            continue
        r=rng.uniform(9,103)
        circle(x,y,r,'62B7BA',rng.uniform(.018,.116))
        circle(x,y,r,'7ABEB8',.05,2.6)
    for j in range(45):
        x=rng.choice([rng.uniform(-200,382),rng.uniform(1430,2300)])
        y=rng.uniform(-15,915)
        a=rng.uniform(-362,450)
        q=path((x+a,y),(x-40,y+64,x-53,714,x,1180),
               (x+58,853,x+65,169,x+a,y),())
        fill_path(q,'01141B',rng.uniform(.25,.82))
    im=s.makeImageSnapshot()
    g.c=old
    return misty(im,24)


@lru_cache(None)
def frame_edges():
    old=g.c
    s=surf()
    for x,y,r in [(0,490,460),(1920,463,455)]:
        g.halo(x,y,r,'01040A',.85,2)
    g.c.drawRect(R(0,630,1920,450),grad(0,630,0,1080,[C('00070F',0),C('010710',.91)]))
    g.c.drawRect(R(0,0,1920,240),grad(0,0,0,240,[C('000710',.55),C('020813',0)]))
    im=s.makeImageSnapshot()
    g.c=old
    return im


def dark(n):
    # Near-black entrance and then room to see the outline during the pause.
    k=sm(0,18,n)
    if k<1:
        g.c.drawRect(R(0,0,1920,1080),paint('000205',1-k))


def dust(t,a):
    rng=Random(124)
    for i in range(58):
        x=rng.uniform(0,1920)+23*sin(t*.31+i)
        y=rng.uniform(20,928)-5*t+25*cos(t*.58+i*4)
        v=a*(.31+.20*sin(i*7+t))
        circle(x,y,rng.uniform(.56,2.8),'95CECB',v)
        if i%5==0:
            bloom(x,y,10,'8BB4AC',.35*v)


def insect(x,y,size,angle,clock,light,lift=1,flip=False,alpha=1):
    if size<.002 or alpha<=.001:
        return
    g.c.save()
    g.c.translate(x,y)
    g.c.rotate(angle)
    g.c.scale(-size if flip else size,size)
    if alpha<.999:
        g.c.saveLayer(R(-403,-484,1070,952),P(alpha))
    beetle(clock,light,lift,size>.32)
    if alpha<.999:
        g.c.restore()
    g.c.restore()


def answered(n,drawback):
    t=n/FPS
    # Stagger entry and brightness. Only the first answer receives a sound.
    for j,(start,x,y,z,side) in enumerate([(REPLY,435,446,.26,True),
                                            (143,1520,322,.19,False),
                                            (160,1323,637,.13,False)]):
        visibility=sm(start-13,start-1,n)*sm(286,247,n)
        if visibility==0:
            continue
        k=sm(0,1,drawback)
        px=996+(x-996)*(1-.84*k)+50*sin(t*1.39+2.7*j)+33*sin(t*2.13+j)
        py=461+(y-461)*(1-.76*k)+26*sin(t*2.32+2*j)-18*k
        light=max(pulse(n,start-7,start,start+8,start+25),
                  pulse(n,start+34,start+41,start+51,start+72),
                  pulse(n,start+85,start+92,start+99,start+117))
        insect(px,py,z*exp(-3.26*drawback),-16 if side else 16,
               t+j*.17,light,flip=side,alpha=visibility)
        # The rim catches warm light beyond the focal plane.
        bloom(px+(-1 if side else 1)*z*170*exp(-3.26*drawback),py+z*105,
              157*(1-.8*k),'FEBD37',light*.25*visibility)


def close_up(n,u):
    t=n/FPS
    wind=sin(t*1.7)
    # Frame for the membranes before take-off, then leave the leaf behind.
    widen=sm(59,151,n)
    size=(1.56-.95*widen)
    angle=5.8+wind*.75
    x=1028+12*sin(t*.79)
    y=463+6*wind+38*pulse(n,70,96,107,146)
    lift=sm(89,123,n)
    p1=pulse(n,12,FIRST,37,67)
    p2=pulse(n,90,101,116,143)
    p3=pulse(n,139,154,184,207)
    p4=pulse(n,209,222,244,269)
    glow=max(p1,p2,p3,p4)
    if n<215:
        c=g.c
        c.save()
        c.translate(x+390*sm(111,213,n),y+692*sm(106,210,n))
        c.rotate(angle+17*sm(121,210,n))
        c.scale(size,size)
        on_leaf(glow*(1-lift*.86),lift,widen)
        c.restore()
    x-=126*lift+lift*63*sin(2.07*t)
    y-=lift*(102+42*sin(t*2.97)+28*cos(t))
    angle+=lift*(13+7*sin(t*1.64))
    # Constant camera travel in log magnification, with a short settle at the wide end.
    size*=exp(-4.12*u)
    x+=187*u+26*sin(t)*u
    y+=122*u
    insect(x,y,size,angle,t,glow,lift,alpha=sm(295,251,n))


def forest(t):
    # Unlabelled forest, motes and flash state of the V3 opening.
    g.valley(t,.07+sm(0,11.65,t)*.92)
    g.wilderness(t)
    g.motes(t)


def reveal(n,u):
    t=n/FPS-10
    a=sm(180,268,n)
    if a<.001:
        return
    c=g.c
    c.save()
    if a<.999:
        c.saveLayer(R(0,0,1920,1080),P(a))
    zoom=1+1.62*(1-u)+.65*(1-u)**2
    c.translate(960,510)
    c.scale(zoom,zoom)
    c.translate(-960,-510)
    g.valley(t,.07+(1-u)*1.1)
    # Revealing the existing valley from the centre preserves world positions.
    g.wilderness(t,sm(183,275,n))
    g.motes(t)
    if a<.999:
        c.restore()
    c.restore()


def groups(n,u):
    # Clusters take over as the near insects pass below a few pixels.
    for j,(x,y,first) in enumerate([(516,437,178),(1417,431,186),(847,532,196),
                                    (1585,628,203),(246,598,214)]):
        strength=sm(first,first+12,n)*sm(286,240,n)
        if strength==0:
            continue
        rng=Random(921+j)
        for i in range(44):
            delay=i*.50+rng.random()*6
            v=sin((n-first-delay)*.106)
            xx=960+(x-960)*(1-u*.57)+rng.gauss(0,114)*(1-.35*u)
            yy=500+(y-500)*(1-u*.44)+rng.gauss(0,64)
            radius=rng.uniform(13,87)
            if v<=0 or n<first+delay:
                continue
            star(xx+12*sin(n*.033+i),yy+12*cos(.05*n+j+i),
                 radius,strength*v*v*.88)


def draw(n):
    if not 0<=n<N:
        raise ValueError('only the opening sample is enabled')
    t=n/FPS
    s=surf()
    if n<300:
        u=max(0,(n-180)/120)
        if u>.9:
            d=(u-.9)*10
            u=.9+.1*(d+d*d-d*d*d)
        if n<268:
            box(backdrop(),-78+14*sin(.57*t),-40+10*cos(.77*t),2040,1175)
            dust(t,sm(0,37,n)*sm(225,145,n))
        reveal(n,u)
        groups(n,u)
        answered(n,u)
        close_up(n,u)
        put(frame_edges(),0,0,sm(295,218,n))
        dark(n)
    else:
        forest((n-300)/FPS)
    if 90<=n<180:
        put(type_layer('一只萤火虫亮了。'))
    elif 180<=n<300:
        put(type_layer('然后，整片林子都亮了。'))
    elif n>=300:
        put(type_layer(ROWS[0][2]))
    return s.makeImageSnapshot()


def encode():
    cmd=[FF,'-v','error','-n','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080',
         '-r','30','-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709,format=yuv420p',
         '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
         '-c:v','libx264','-crf','15','-threads','5','-preset','veryfast','-g','60',
         '-movflags','+faststart',str(SILENT)]
    with sp.Popen(cmd,stdin=sp.PIPE) as p:
        for n in range(N):
            p.stdin.write(draw(n).tobytes())
            if n%60==0:
                print('rendered',n,flush=True)
        p.stdin.close()
        if p.wait():
            raise RuntimeError('encode failed')


def sound():
    cue=dict(fps=FPS,frames=N,clips={
        'one':[str(WORK/'glint.wav'),.25,.51],
        'two':[str(WORK/'ticks.wav'),1.158,1.285]},
        events=[dict(frame=FIRST,label='第一只亮起',clip='one',db=-21,pan=.16),
                dict(frame=REPLY,label='左侧第一声应答',clip='two',db=-22,pan=-.21)])
    SHEET.write_text(json.dumps(cue,indent=2,ensure_ascii=False),encoding='utf-8')
    sys.argv=['events.py',str(SHEET),str(SILENT),'--export',str(SOUND)]
    events.main()


if __name__=='__main__':
    CHECK.mkdir(parents=True,exist_ok=True)
    g.init()
    for arg in sys.argv[1:]:
        if arg=='video':
            encode()
        elif arg=='sound':
            sound()
        else:
            g.save(draw(int(arg)),str(CHECK/f'f{arg}.jpg'),96)
