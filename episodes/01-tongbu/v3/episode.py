"""Assemble V3 at 30 fps. Keep the original shot-local animation clocks."""
from pathlib import Path
import os
import re
import sys
import subprocess as sp
import time
from math import sin
import trial
import film as g
from film import surf, put, sm, mix, lens, pt
from concurrent.futures import ThreadPoolExecutor

OUT = Path(os.environ['V3_OUT']).resolve()
CHECK = OUT/'验片'
FF = os.environ['FFMPEG']
OPEN = Path(os.environ['OPENING_OUT'])/'同步-V3-开头12秒-静音.mp4'
MASTER = OUT/'同步-V3-全片-静音.mp4'
MOVIE = OUT/'同步-V3-全片-事件音效.mp4'
SCRIPT = Path(__file__).resolve().parent.parent/'04-成片分镜-v3.md'
CUTS = (360, 540, 1020, 1680, 1950, 2340, 2730, 3120, 3480, 3840)
SHIFT = 240


def timing():
    rows, hits = [], []
    end = 0
    for row in SCRIPT.read_text(encoding='utf-8-sig').splitlines():
        if not re.match(r'^\| \d\d:\d\d:\d\d', row):
            continue
        span, text, _, sound, _ = map(str.strip, row[1:-1].split('|'))
        a, b = map(trial.tc, span.split(' → '))
        assert end == a < b, row
        end = b
        rows.append((a, b, text))
        for hit in re.findall(r'F(\d+)', sound):
            assert a <= int(hit) < b
            hits.append((int(hit), float(re.search(r'0\.\d+', sound).group())))
    assert end == CUTS[-1] and rows[4:] == [(a+SHIFT,b+SHIFT,t) for a,b,t in trial.ROWS[1:]]
    assert rows[3] == (300,360,trial.ROWS[0][2])
    assert hits == [(23,.26),(123,.127)] + [(f+SHIFT,d) for f,d in trial.CUES[2:]]
    return rows, hits


def twilight(f):
    # Continue the approved last frame at t=2. Fade the valley to the clock room.
    t = (f-300)/30
    s = surf()
    v = sm(5,7.99,t)
    g.valley(t,.07+sm(0,11.65,t)*.92)
    g.wilderness(t,sm(4,3.4,t))
    g.motes(t)
    put(trial.room,a=v)
    if t>=5:
        g.motes((f-SHIFT)/30,.66*v)
        for i,cx in enumerate((494,1426)):
            ex,ey = pt(cx,357,195*262/224,g.dbl[0][0][i])
            k = sm(5.14+i*.44,5.56+i*.44,t)
            x = mix(503+755*i+44*sin(t*2+i),ex,v)
            y = mix(437+92*i+40*sin(t*3),ey,v)
            lens(x,y,mix(112,57,v),k*(.79+.21*sin(t*6+i*2)*(1-v)),bool(i))
    put(g.vig,0,0,.82*v)
    trial.subtitle(f-SHIFT)
    return s.makeImageSnapshot()


def frame(f):
    if 360 <= f < 540:
        return twilight(f)
    if 540 <= f < 1680:
        return trial.draw(f-SHIFT,'A')
    if 1680 <= f < 3840:
        import story
        return story.draw(f-SHIFT)
    raise ValueError(f)


def segment(a):
    return CHECK/f'part-{a}.mp4'


def render(a):
    b = CUTS[CUTS.index(a)+1]
    dest = segment(a)
    if dest.exists():
        raise FileExistsError(dest)
    tmp = dest.with_suffix('.tmp.mp4')
    cmd = [FF,'-v','error','-n','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080',
           '-r','30','-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709,format=yuv420p',
           '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
           '-c:v','libx264','-crf','15','-preset','veryfast','-threads','3','-g','60',
           '-movflags','+faststart',str(tmp)]
    start = time.time()
    with sp.Popen(cmd,stdin=sp.PIPE) as p:
        for f in range(a,b):
            if not (1350<f<1440 or 1440<f<1500 or 1519<f<1590 or 1590<f<1680):
                raw = frame(f).tobytes()
            p.stdin.write(raw)
            if (f-a)%120 == 0:
                print('shot',a,'at',f,'elapsed',int(time.time()-start),flush=True)
        p.stdin.close()
        if p.wait():
            raise RuntimeError(dest)
    tmp.rename(dest)


def job(a):
    sp.run([sys.executable,'-B',str(Path(__file__).resolve()),'part',str(a)],check=True)


def assemble():
    parts = [OPEN] + [segment(a) for a in CUTS[:-1]]
    assert all(p.is_file() for p in parts)
    playlist = CHECK/'片段.txt'
    playlist.write_text(''.join("file '"+p.as_posix().replace("'","'\\''")+"'\n" for p in parts),encoding='utf-8')
    sp.run([FF,'-v','warning','-n','-f','concat','-safe','0','-i',str(playlist),
            '-map','0:v:0','-c:v','copy','-movflags','+faststart',str(MASTER)],check=True)


if __name__ == '__main__':
    CHECK.mkdir(exist_ok=True,parents=True)
    op = sys.argv[1]
    if op in ('part','check'):
        trial.init()
        if op=='part':
            render(int(sys.argv[2]))
        else:
            for arg in sys.argv[2:]:
                g.save(frame(int(arg)),str(CHECK/f'f{arg}.jpg'),97)
    elif op in ('knowledge','people'):
        with ThreadPoolExecutor(3) as pool:
            list(pool.map(job,CUTS[:3] if op=='knowledge' else CUTS[3:-1]))
    elif op=='finish':
        timing()
        assemble()
        import mixdown
        mixdown.export()
    else:
        raise ValueError(op)
