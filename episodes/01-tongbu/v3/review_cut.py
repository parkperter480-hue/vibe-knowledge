"""V3.2: 720p by default, --hd for native 1080p. Only one A/V output."""
import os
import sys
import subprocess as sp
import re
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np

os.environ.setdefault('OPENING_OUT',os.environ['V3_OUT'])
import episode
from episode import trial, g, FF
from mixdown import write_cues
import events
import story

OUT = Path(os.environ['REVIEW_DIR']).resolve()
CHECK = OUT/'验片'
HD = '--hd' in sys.argv[1:]
WIDTH, HEIGHT = (1920,1080) if HD else (1280,720)
MOVIE = OUT/f'同步-V3.2-{HEIGHT}p-事件音效.mp4'
SHEET = CHECK/'事件表.json'
SCRIPT = Path(__file__).resolve().parent.parent/'05-审片分镜-v3.1.md'
TOTAL = 3510
# Source frames, end exclusive, and destination start. No rate change in these shots.
LOCKED = ((0,540,0), (1020,1350,900), (1680,2040,1410), (2340,3570,2070))
REDRAW = ((540,900),(1230,1410),(1770,2070),(3300,TOTAL))


def timing():
    rows, hits = [], []
    end = 0
    for line in SCRIPT.read_text(encoding='utf-8-sig').splitlines():
        if not re.match(r'^\| \d\d:\d\d:\d\d',line):
            continue
        times, text, _, sound, _ = map(str.strip,line[1:-1].split('|'))
        a,b = map(trial.tc,times.split(' → '))
        assert end == a < b and text!='同步', line
        end = b
        rows.append((a,b,text))
        for f in re.findall(r'F(\d+)',sound):
            assert a <= int(f) < b
            hits.append((int(f),float(re.search(r'0\.\d+',sound)[0])))
    prior, cues = episode.timing()
    for start,stop,first in (*LOCKED,(2040,2340,1770)):
        delta = first-start
        kept = [(a+delta,b+delta,s) for a,b,s in prior if start<=a<stop]
        assert kept==[r for r in rows if first<=r[0]<stop+delta]
    assert hits[11:]==[(f-270,d) for f,d in cues[11:]]
    assert hits[10]==(1320,.55) and end==TOTAL
    assert rows[-1]==(3390,TOTAL,prior[-1][2])
    return rows,hits


def clock_at(i):
    # Interpolate unwrapped angles. Both hands and their original-speed ghosts
    # share the same clock. Keep the first and last pairs of ticks at 1x.
    t = i+50*g.sm(36,312,i)
    j = int(t)
    pair = [g.mix(a,b,t-j) for a,b in zip(g.dbl[j],g.dbl[j+1])]
    return t,pair


def compare():
    g.put(trial.forest)
    for m,side,x in [(330,-1,540),(349,1,1320)]:
        data = g.sim[m]
        trial.field(m,data,side)
        trial.ring(x,320,240,data)
        g.halo(x,685,420,'010C16',.98,.35)
        g.halo(x,720,358,'010C16',.78,.3)
        g.tx(f'{len(data[3]):,} 盏',x,655,75,g.iv,1,1,shadow=True)
        g.tx(f'同步度 {100*data[2]:.1f}%',x,750,69,g.au,1,1,shadow=True)
    g.halo(930,320,204,'01111B',.94,.95)
    g.halo(930,359,168,'01111B',.85,1.35)
    g.tx('同一组灯',930,279,48,g.iv,1,0,shadow=True)
    g.line(851,318,1009,318,g.au,.89,4)
    for y in [303,333]:
        g.line(987,y,1009,318,g.au,.89,4)
    g.tx('0.63 秒后',930,394,49,g.iv,1,1,shadow=True)


def image(f,rows):
    if 1770<=f<2070:
        scene = story.draw(f+30)
        if HD:
            return scene
        s = g.surf(WIDTH,HEIGHT)
        g.box(scene,0,0,WIDTH,HEIGHT)
        return s.makeImageSnapshot()
    s = g.surf(WIDTH,HEIGHT)
    g.c.scale(WIDTH/1920,HEIGHT/1080)
    if 540<=f<900:
        t,angles = clock_at(f-540)
        trial.dials(300+t,angles)
        for x in [494,1426]:
            g.arc(x,357,270,-.34,.34,g.au,g.sm(861,892,f),7)
    elif 1230<=f<1301:
        trial.readout(1110)
    elif 1301<=f<1320:
        trial.readout(1260+f-1301)
    elif 1320<=f<1410:
        compare()
    elif 3300<=f<TOTAL:
        story.ending(f+30,skip_title=True)
        return s.makeImageSnapshot()
    else:
        raise ValueError(f)
    g.put(g.vig,0,0,.82)
    text = next(text for a,b,text in rows if a<=f<b)
    if text!='—':
        g.put(trial.type_layer(text))
    return s.makeImageSnapshot()


def render(rows,pcm):
    if MOVIE.exists():
        raise FileExistsError(MOVIE)
    # Supply the changed pictures as one raw stream. Independent input
    # seeks keep the untouched spans frame-accurate without staging video files.
    cmd = [FF,'-xerror','-v','error','-n']
    filters = []
    for i,(a,b,_) in enumerate(LOCKED):
        cmd += ['-ss',str(a//30),'-t',str((b-a)//30),'-i',str(episode.MOVIE)]
        filters.append(f'[{i}:v]scale={WIDTH}:{HEIGHT}:flags=lanczos,setsar=1,format=yuv420p,setpts=PTS-STARTPTS[k{i}]')
    cmd += ['-f','rawvideo','-pix_fmt','bgra','-s',f'{WIDTH}x{HEIGHT}','-r','30','-i','pipe:0',
            '-f','f32le','-ar','48000','-ac','2','-i',str(pcm)]
    count = len(LOCKED)
    assert count==len(REDRAW)
    outputs = ''.join(f'[x{i}]' for i in range(count))
    filters.append(f'[{count}:v]scale=out_color_matrix=bt709,format=yuv420p,setsar=1,split={count}{outputs}')
    first = 0
    for i,(a,b) in enumerate(REDRAW):
        last = first+(b-a)
        filters.append(f'[x{i}]trim=start_frame={first}:end_frame={last},setpts=PTS-STARTPTS[r{i}]')
        first = last
    inputs = ''.join(f'[k{i}][r{i}]' for i in range(count))
    filters.append(f'{inputs}concat=n={2*count}:v=1:a=0[v]')
    cmd += ['-filter_complex',';'.join(filters),'-map','[v]','-map',f'{count+1}:a:0',
            '-r','30','-c:v','libx264','-crf','15','-preset','fast','-threads','5','-g','60',
            '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
            '-c:a','aac','-b:a','256k','-movflags','+faststart',str(MOVIE)]
    with sp.Popen(cmd,stdin=sp.PIPE) as enc:
        for start,stop in REDRAW:
            for f in range(start,stop):
                if not (1230<f<1301 or 1320<f<1410):
                    raw = image(f,rows).tobytes()
                enc.stdin.write(raw)
                if f%90==0:
                    print('frame',f,flush=True)
        enc.stdin.close()
        if enc.wait():
            raise RuntimeError(MOVIE)


def check_afternoons():
    """Track a patch of coat cloth in the encoded wide, close and tracking shots."""
    raw = events.run('-ss',59,'-i',MOVIE,'-frames:v',300,'-an',
                     '-vf','scale=480:270:flags=area','-pix_fmt','rgb24','-f','rawvideo','-')
    frames = np.frombuffer(raw,np.uint8).reshape(300,270,480,3)
    samples = []
    for n,im in enumerate(frames,1800):
        x = 968
        if n<1920:
            cx,cy,z = 960,540,1
        elif n<2010:
            cx,cy,z = 844,571,1.53+.19*g.sm(1920,2010,n)
        else:
            cx,cy,z = 877+161*g.sm(2010,2100,n),608,1.45
            x = story.location(n,'dad',404,2040,968,86,18,'leave')[0]
        u = round((960+z*(x+6-cx))/4)
        v = round((540+z*(523-cy))/4)
        cloth = im[v-6:v+6,u-6:u+6].reshape(-1,3).astype(float)
        r,green,b = np.median(cloth,axis=0)
        assert green-r>20 and b-r>20, (n-30,r,green,b)
        samples.append((r,green,b))
    print('Coat RGB median range across 300 frames:',np.min(samples,axis=0),np.max(samples,axis=0))
    # The window changes over 24 frames while the standing pose remains fixed.
    pane = frames[18:43,45:138,236:322].astype(float)
    change = np.abs(pane-pane[0]).mean(axis=(1,2,3))
    assert change[-1]>5 and np.abs(np.diff(change)).max()<change[-1]*.15,change
    print('Dissolve OK, window change:',round(change[-1],2))


def verify():
    log = sp.run([FF,'-hide_banner','-nostats','-xerror','-i',str(MOVIE),
                  '-map','0','-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode('utf8','replace')
    assert all(x in log for x in (f'{WIDTH}x{HEIGHT}','30 fps','00:01:57.00','Audio: aac','48000 Hz')),log
    assert int(re.search(r'frame=\s*(\d+)',log)[1])==TOTAL,log
    print(f'{WIDTH}x{HEIGHT}, 30 fps, 3510 frames, 117 s, AAC 48 kHz')
    events.audit(MOVIE,*events.prepare(SHEET))
    track = events.decode(MOVIE)
    for a,b in [(6,18),(30,43.9),(45,47),(106,TOTAL/30)]:
        assert not np.any(track[round(a*48000):round(b*48000)])
    print('Quiet intervals OK')
    check_afternoons()


if __name__=='__main__':
    CHECK.mkdir(parents=True,exist_ok=True)
    rows,hits = timing()
    trial.init()
    args = [x for x in sys.argv[1:] if x!='--hd']
    if args==['render']:
        angles = np.array([clock_at(i)[1][0] for i in range(360)])
        write_cues(rows,hits,angles,TOTAL,-30,1320,SHEET)
        with TemporaryDirectory(dir=CHECK) as tmp:
            pcm = Path(tmp)/'fx.f32'
            events.prepare(SHEET)[0].tofile(pcm)
            render(rows,pcm)
        verify()
    elif args==['verify']:
        verify()
    else:
        for arg in args:
            g.save(image(int(arg),rows),str(CHECK/f'f{arg}.jpg'),97)
