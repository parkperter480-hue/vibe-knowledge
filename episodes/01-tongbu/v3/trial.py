"""V3 partial shots. V3_WORK points at an isolated copy of the 60s engine."""
from pathlib import Path
import sys, os, re, subprocess, time, math
from math import sin, cos, pi, tau, sqrt
import numpy as np
from functools import lru_cache

WORK = Path(os.environ['V3_WORK']).resolve()
ROOT = WORK.parent
sys.path[:0] = [str(WORK), str(WORK/'.deps')]
import film as g
from film import (sk, surf, R, C, grad, paint, tx, line, polygon, circle, arc,
                  halo, star, lens, fill, sm, mix, box, put, pt, iv, ice, au)
from street import street, bridge

SHOTS = {'01': (780, 1500, '对照与橱窗'), '02': (300, 780, '双钟'),
         '03': (1440, 3420, '父子卡通'), 'A': (1350, 1620, '转场原长'),
         'B': (1350, 1620, '铜钟多停一秒')}


def tc(t):
    m, s, f = map(int, t.split(':'))
    return 1800*m + 30*s + f


def timeline():
    file = Path(__file__).resolve().parent.parent/'03-脚本与分镜-v3.md'
    end, rows, cues = 0, [], []
    for row in file.read_text(encoding='utf-8-sig').splitlines():
        if not re.match(r'^\| \d\d:\d\d:\d\d', row):
            continue
        span, sub, _, sound, _ = map(str.strip, row[1:-1].split('|'))
        a, b = map(tc, span.split(' → '))
        assert end == a < b and (sub == '—' or 60 <= b-a <= 120), row
        end = b
        rows.append((a, b, sub))
        for hit in re.findall(r'F(\d+)', sound):
            assert a <= int(hit) < b
            cues.append((int(hit), float(re.search(r'0\.\d+', sound).group())))
    assert end == 3600 and len(cues) == 24
    return rows, cues


ROWS, CUES = timeline()


def subtitle(n):
    s = next(text for a,b,text in ROWS if a <= n < b)
    if s == '—':
        return
    put(type_layer(s))


@lru_cache(3)
def type_layer(s):
    previous = g.c
    surface = surf()
    lines = s.split('<br>')
    z = 74
    ft = g.font(z, 0)
    for row, ln in enumerate(lines):
        pieces = ln.split('**')
        widths = [sum(ft.measureText(c) for c in p) for p in pieces]
        assert sum(widths) < 1600
        x = 960-sum(widths)/2
        for i, p in enumerate(pieces):
            tx(p, x, (865 if len(lines)==2 else 917)+row*92, z,
               au if i%2 else iv, 1, 0, 0, shadow=True)
            x += widths[i]
    g.c=previous
    return surface.makeImageSnapshot()


def init():
    global left, forest, room
    g.init()
    # A static face avoids very thin fallback weights in Windows variable-font runs.
    g.fonts[1]=g.loadfont('msyhbd.ttc',None)
    g.font.cache_clear()
    x, y = g.sim[0][:2]
    # Replay the engine's exact PRNG draws, sharing the same initial conditions.
    state = 1729
    def rand():
        nonlocal state
        state = (1664525*state + 1013904223) % (2**32)
        return (state+.5)/2**32
    p = np.array([tau*rand() for _ in x])
    w = np.array([pi+.34*sqrt(-2*math.log(rand()))*cos(tau*rand()) for _ in x])
    left = []
    right = p.copy()
    for m in range(361):
        a, b = np.cos(p), np.sin(p)
        left.append((a, b, math.hypot(a.mean(), b.mean()),
                     np.flatnonzero(a>.94), a.mean(), b.mean()))
        mean = np.mean(np.exp(1j*right))
        assert abs(abs(mean)-g.sim[m][2]) < 1e-12
        assert np.array_equal(np.flatnonzero(np.cos(right)>.94),g.sim[m][3])
        for _ in range(2):
            p += w/60
            mean = np.mean(np.exp(1j*right))
            right += (w + 1.55*abs(mean)*np.sin(np.angle(mean)-right))/60
    for m in [300,330,349]:
        print(m, [(len(arr[m][3]),round(arr[m][2]*100,4)) for arr in [left,g.sim]])
    assert (len(g.sim[330][3]),len(g.sim[349][3])) == (0,1725)
    assert all(round(g.sim[m][2]*100,1)==97.2 for m in [330,349])
    s=surf()
    g.valley(3,.45,.32)
    forest=s.makeImageSnapshot()
    s=surf()
    put(forest)
    fill('03111B',.61)
    halo(960,240,1340,'146168',.17,.65)
    room=s.makeImageSnapshot()


@lru_cache(None)
def dial_base(cx,cy,r,with_text):
    old=g.c
    layer=surf()
    if r==240:
        halo(cx,680,528,'000B13',.98,.37)
    elif with_text:
        for offset in [342,760]:
            halo(offset,382,481,'01101A',.96,.78)
        g.c.drawRoundRect(R(156,185,840,401),38,38,paint('041421',.77))
    halo(cx,cy,r*1.48,'010911',.9)
    circle(cx,cy,r+13,'04111A',.96)
    for d,alpha in [(1.03,.35),(.99,.5),(.83,.22),(.45,.15)]:
        circle(cx,cy,r*d,'86BFBD',alpha,2)
    for j in range(60):
        a=j*tau/60
        line(*pt(cx,cy,r*.96,a), *pt(cx,cy,r*(.919 if j%5==0 else .94),a),
             'B8DAD3',.6 if j%5==0 else .24,2)
    half=math.acos(.94)
    arc(cx,cy,r,-half,half,au,1,11)
    for a in [-half,half]:
        line(*pt(cx,cy,r*.82,a),*pt(cx,cy,r*1.045,a),au,.9,3)
    g.c=old
    return layer.makeImageSnapshot()


def ring(cx,cy,r,data,with_text=True):
    co,si,ratio,lit,X,Y=data
    put(dial_base(cx,cy,r,with_text))
    for i in range(0,2000,4):
        a,b=si[i],co[i]
        rad=r*(.848+g.ff[i,7]*.082)
        x,y=cx+rad*a,cy-rad*b
        col='FFD067' if b>.94 else '9BEBEE'
        if i%52==0:
            line(cx,cy,x,y,col,.20,2)
        circle(x,y,4.6,col,.54)
    if ratio>.03:
        end=(cx+r*Y*.92,cy-r*X*.92)
        line(cx,cy,*end,iv,.97,5)
        lens(*end,25,.8)
    circle(cx,cy,10,au)
    circle(cx,cy,5,'102632')


def field(m, data, side=0):
    xx,yy,rr = g.pos(28+m/30)
    for i in data[3]:
        x=xx[i] if not side else xx[i]*.5+(960 if side==1 else 0)
        star(x,yy[i],rr[i]*(1.45 if not side else .94),.52+.48*(data[0][i]-.94)/.06)


def readout(n):
    put(forest)
    if n < 1110 or n >= 1350:
        compare=n>=1350
        pair=[(g.sim,330),(g.sim,349)] if compare else [(left,n-780),(g.sim,n-780)]
        for i,(group,m) in enumerate(pair):
            data=group[m]
            cx=[540,1320][i]
            field(m,data,i*2-1)
            ring(cx,320,240,data)
            if compare:
                tx(f'{len(data[3]):,} 盏',cx,658,72,iv,1,1,shadow=True)
                tx(f'同步度 {100*data[2]:.1f}%',cx,750,68,au,1,1,shadow=True)
            else:
                tx(['各走各的','互相影响'][i],cx,694,67,ice if not i else au,1,0,tr=6,shadow=True)
        line(930,142,930,693,'B1D5CA',.22,2)
    else:
        m=max(330,min(349,n-1260+330))
        data=g.sim[m]
        field(m,data)
        ring(1320,380,280,data,not 1260<=n<1279)
        if not 1260<=n<1279:
            for j,(name,value) in enumerate([
                    ('亮灯',f'{len(data[3]):,} 盏'),
                    ('同步度','？' if n<1200 else f'{100*data[2]:.1f}%')]):
                y=325+j*178
                tx(name,205,y,64,'CFE9E7',1,1,0,shadow=True)
                tx(value,935,y+4,100,au if j else iv,1,1,1,shadow=True)
            line(220,380,934,380,'CBE3D9',.36,2)


def dials(n, angles=None):
    put(room)
    g.motes(n/30,.66)
    t=(n-300)/30
    a,b=g.dbl[n-300] if angles is None else angles
    link=sm(6.15,6.72,t)
    if link:
        line(760,347,1160,347,au,link*.43,2)
        line(760,366,1160,366,ice,link*.43,2)
        u=(t-6.15)%1
        for x,y,col in [(760+400*u,347,au),(1160-400*u,366,ice)]:
            circle(x,y,6,col,link)
        if t<12:
            tx('虚线按原速走',960,254,54,'D4E4DF',link,3)
    for i,cx in enumerate([494,1426]):
        emph=sm(8.95+i*1.5,9.2+i*1.5,t)*sm(10.55+i*1.5,10.3+i*1.5,t)
        g.dial(cx,357,262,a[i],b[i],i,t+12,1)
        if emph:
            arc(cx,357,291,b[i],a[i],ice if i else au,emph,9)
        tx(['快钟','慢钟'][i],cx,755,65,ice if i else au,1,0,tr=8)
    if t>15:
        for cx in [494,1426]:
            arc(cx,357,270,-.34,.34,au,sm(15,16,t),7)


def draw(n,mode):
    s=surf()
    if n<780:
        dials(n)
    elif n<1440:
        readout(n)
    elif n<1620:
        bridge(n,mode=='B')
    else:
        street(n,forest)
    put(g.vig,0,0,.82)
    subtitle(n)
    return s.makeImageSnapshot()


def render(key):
    a,b,title=SHOTS[key]
    dest=ROOT/'星织-静音'/f'V3-{key}-{title}.mp4'
    dest.parent.mkdir(exist_ok=True)
    ff=os.environ['FFMPEG']
    proc=subprocess.Popen([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra',
        '-s','1920x1080','-r','30','-i','pipe:0','-an','-vf',
        'scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709',
        '-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','16',
        '-preset','veryfast','-threads','5','-g','60','-movflags','+faststart',str(dest)],
        stdin=subprocess.PIPE)
    start=time.time()
    for n in range(a,b):
        # Reuse pixels only during intentional holds.
        if not (1110<n<1200 or 1200<n<1260 or 1279<n<1350 or 1350<n<1440):
            raw=draw(n,key).tobytes()
        proc.stdin.write(raw)
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError(dest)
    print(dest,b-a,'frames',round(time.time()-start,2),'seconds',flush=True)


if __name__=='__main__':
    init()
    for arg in sys.argv[1:]:
        if arg in SHOTS:
            render(arg)
        else:
            k=arg.rstrip('B')
            g.save(draw(int(k),arg[len(k):]),f'test{arg}.jpg')
