"""V3 delivery checks. Run after episode.py finish. No render or file overwrite."""
import re
import subprocess as sp
import sys
import numpy as np
from episode import FF, CUTS, MOVIE, MASTER, OPEN, CHECK, timing, frame, trial
from mixdown import SHEET
import events
import story


def contacts():
    trial.init()
    recorded = {}
    def inspect(x,y,h,p,kind,**kw):
        if 'pose' in kw:
            feet = kw['pose'][2]
            recorded[kind] = (p,feet[round(p)%2])
    original = story.draw_person
    story.draw_person = inspect
    try:
        names = 'dad boy boy boy dad boy dad dad son son old old son'.split()
        steps = timing()[1][11:]
        assert len(names)==len(steps)
        for (n,_),who in zip(steps,names):
            recorded.clear()
            frame(n)
            phase,f = recorded[who]
            hit = max(f.point(i,0)[1] for i in (-17,39))
            assert abs(phase-round(phase))<1e-8 and f.support and abs(hit)<1e-7, (n,who,phase,hit)
            print('contact',n,who,round(phase))
    finally:
        story.draw_person = original


def verify():
    for path in (MASTER,MOVIE):
        log = sp.run([FF,'-hide_banner','-nostats','-xerror','-i',str(path),
                      '-map','0','-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode('utf8','replace')
        assert ('Audio:' in log)==(path==MOVIE)
        assert '1920x1080' in log and '30 fps' in log and '00:02:08.00' in log
        assert int(re.search(r'frame=\s*(\d+)',log)[1])==CUTS[-1]
        print(path,'full decode OK')
    assert events.video_hash(MASTER)==events.video_hash(MOVIE)
    def hashes(path,n):
        data = events.run('-i',path,'-map','0:v:0','-frames:v',n,'-f','framemd5','-')
        return [s.split(b',')[-1] for s in data.splitlines() if not s.startswith(b'#')]
    approved = hashes(OPEN,360)
    assert len(approved)==360 and approved==hashes(MOVIE,360)
    events.audit(MOVIE,*events.prepare(SHEET))
    a = events.decode(MOVIE)
    for start,end in ((6,18),(31,50),(51.5,56),(115,128)):
        assert np.max(np.abs(a[int(start*48000):end*48000]))==0
    print('Identical video streams, approved opening preserved, quiet intervals OK')


if __name__=='__main__':
    if 'audio' not in sys.argv:
        contacts()
    if 'feet' not in sys.argv:
        verify()
