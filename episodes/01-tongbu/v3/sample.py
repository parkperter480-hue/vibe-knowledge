"""Render only a three-second test and matched stills. No episode export."""
import os
import sys
import subprocess
from pathlib import Path
from math import pi, cos, sin, hypot

work=Path(os.environ['V3_WORK']).resolve()
dest=Path(os.environ['GAIT_DEST']).resolve()
sys.path[:0]=[str(work),str(work/'.deps')]
import film as g
from film import sk, surf, put, box, tx, iv, au, halo, grad, C, R
from street import rect
from gait import draw_person, TRAVEL, DAD, BOY, FPS, COUNT, foot, body
from night import shop, walkway, skyline
from trial import subtitle

LOOKS={'暮色':(.79,.81,.93,1.0),'深夜':(.63,.65,.80,.96)}
TIMES={'童年':1757,'成年街景':2530,'面包店':3119}


def grade(image,look):
    s=surf()
    sat,*channels=LOOKS[look]
    matrix=[]
    for i,v in enumerate(channels):
        matrix.extend(v*((1-sat)*y+sat*(i==j)) for j,y in enumerate([.213,.715,.072]))
        matrix.extend([0,[0,.005,.013][i]])
    matrix.extend([0,0,0,1,0])
    p=sk.Paint(ColorFilter=sk.ColorFilters.Matrix(matrix))
    g.c.drawImage(image,0,0,g.sample,p)
    put(vignette)
    return s


def frame(n):
    sky,bg=skyline(),walkway()
    s=surf()
    shift=n*TRAVEL/COUNT
    for i in range(4):
        put(sky,(i*TRAVEL-shift)*.5,0)
    for i in range(3):
        put(bg,i*TRAVEL-shift,0)
    # The boy closes some of the gap. Use the same displacement to time his
    # steps, otherwise varying the distance between the two makes feet skate.
    t=n/COUNT
    draw_person(1280,872,DAD,6*t,'dad',nod=1.5+1.8*sin(2*pi*t),blink=64<=n<67)
    gain=-46*cos(2*pi*t)
    draw_person(636+gain,892,BOY,10*t+.29+gain/(TRAVEL/10),'boy',
                nod=-10-6*cos(2*pi*t),blink=26<=n<29)
    return grade(s.makeImageSnapshot(),'暮色').makeImageSnapshot()


def still(era,look):
    bg=shop(era)
    s=surf()
    put(bg)
    if era=='童年':
        draw_person(968,764,404,0,'dad',still=True,nod=-18)
        draw_person(710,789,267,.32,'boy',nod=-19)
    elif era=='成年街景':
        draw_person(646,764,369,.4,'old',still=True,nod=7)
        draw_person(885,772,418,0,'son',still=True,nod=8,back=True)
    else:
        draw_person(695,764,369,0,'old',still=True,nod=-8)
        draw_person(885,772,418,0,'son',still=True,nod=9,back=True)
    canvas=grade(s.makeImageSnapshot(),look)
    raw=canvas.makeImageSnapshot()
    subtitle(TIMES[era])
    subbed=canvas.makeImageSnapshot()
    subbed.save(str(dest/f'{look}-{era}.png'),sk.kPNG)
    return raw


def boards():
    shots={(era,look):still(era,look) for era in TIMES for look in LOOKS}
    sheet=surf(1640,1500)
    g.c.clear(C('06131C'))
    for col,look in enumerate(LOOKS):
        x=24+col*804
        tx(look,x+394,80,45,iv,1,0,tr=6)
        for row,era in enumerate(TIMES):
            box(shots[era,look],x,112+row*455,788,443.25)
    sheet.makeImageSnapshot().save(str(dest/'童年与成年-选色对照.jpg'),sk.kJPEG,96)
    viewer=Path(__file__).resolve().with_name('看步态.html')
    (dest/viewer.name).write_bytes(viewer.read_bytes())


def validate():
    for run in (False,True):
        h,steps=(BOY,10) if run else (DAD,6)
        step=TRAVEL*400/(steps*h)
        error=0
        reach=0
        flight=0
        for i in range(2000):
            p=i/1000
            f=foot(p,step,run)
            if not f.support and not foot(p+1,step,run).support:
                flight+=1
            heel=f.point(-17,0)
            toe=f.point(39,0)
            assert max(heel[1],toe[1])<=1.e-6
            if f.support:
                pivot=-17 if f.angle<0 else 39
                x,y=f.point(pivot,0)
                error=max(error,abs(y),abs(x+step*p-pivot-(39 if run else 78)))
            x,y=f.point(0,-18)
            reach=max(reach,hypot(x-5*cos(pi*p),y-body(p,run)[0]))
        assert error<1.e-6 and reach<178 and bool(flight)==run
        print('boy' if run else 'father', 'step',TRAVEL/steps, 'contact error',error,
              'max reach',reach,'flight fraction',flight/2000)
    assert frame(COUNT).tobytes()==frame(0).tobytes()


def movie():
    video=dest/'V3-父亲稳步与男孩小跑-3秒.mp4'
    cmd=[os.environ['FFMPEG'],'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra',
         '-s','1920x1080','-r',str(FPS),'-i','pipe:0','-an','-vf',
         'scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709',
         '-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','15',
         '-preset','veryfast','-threads','4','-g',str(COUNT),'-movflags','+faststart',str(video)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for n in range(COUNT):
            proc.stdin.write(frame(n).tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError('encode failed')
    print(video)


def init_grade():
    global vignette
    surface=surf()
    halo(0,530,440,'020C14',.47,2.4)
    halo(1920,530,440,'020C14',.47,2.4)
    g.c.drawRect(R(0,770,1920,310),grad(0,770,0,1080,[C('020C15',0),C('020C15',.91)]))
    vignette=surface.makeImageSnapshot()


if __name__=='__main__':
    dest.mkdir(exist_ok=True,parents=True)
    init_grade()
    validate()
    for arg in sys.argv[1:]:
        if arg=='stills':
            boards()
        elif arg=='loop':
            movie()
        else:
            g.save(frame(int(arg)),str(dest/'验片'/f'walk{arg}.jpg'))
