"""Make a single 48 kHz event track from the final frame list, with no base audio."""
import json
import sys
import numpy as np
from episode import timing, MASTER, MOVIE, CHECK, CUTS, SHIFT, trial, g
import events
from sound import shoe

SHEET = CHECK/'成片事件表.json'
GAIN = 1.5


def prepare():
    rows,hits = timing()
    angles = np.array([a for a,_ in g.pair()])
    write_cues(rows,hits,angles,CUTS[-1],SHIFT,1519,SHEET)


def write_cues(rows,hits,angles,frames,story_offset,flash,sheet):
    check = sheet.parent
    crossed = np.argwhere(np.diff(np.floor(angles/(2*np.pi)),axis=0))
    clocks = {int(n)+541:int(idx) for n,idx in crossed}
    assert list(clocks)==[n for n,_ in hits[2:10]]
    clips,entries = {},[]
    for f,length in hits:
        n = f-story_offset
        pan = 0
        if f==23:
            src,start,label,peak,pan = 'glint.wav',.25,'第一只亮起',-21,.16
        elif f==123:
            src,start,label,peak,pan = 'ticks.wav',1.158,'应答',-22,-.21
        elif f in clocks:
            right = clocks[f]
            src,peak = 'ticks.wav',-14
            start,label,pan = (1.158,'慢钟',.27) if right else (.14,'快钟',-.27)
        elif f==flash:
            src,start,label,peak = 'glint.wav',.245,'群亮',-9
        else:
            kind = ('scrape' if n in (1734,2772) else
                    'leather' if n in (1461,2040,2250,3075,3180) else 'rubber')
            label = {'scrape':'收步','leather':'皮鞋','rubber':'球鞋'}[kind]
            peak = -16 if kind=='leather' else -17
            src,start = shoe(n,length,kind,check),0
        path = trial.WORK/src if start else src
        clips[str(f)] = [str(path),start,start+length]
        entries.append(dict(frame=f,label=f'F{f} {label}',clip=str(f),db=peak+GAIN,pan=pan))
    cfg = dict(fps=30,frames=frames,clips=clips,events=entries)
    sheet.write_text(json.dumps(cfg,ensure_ascii=False,indent=2), encoding='utf-8')
    assert len(entries) == 24
    def stamp(n):
        seconds,ms = divmod(round(n*1000/30),1000)
        return f'00:{seconds//60:02}:{seconds%60:02},{ms:03}'
    lines = []
    for a,b,text in rows:
        if text!='—':
            lines += [str(1+len(lines)//4),stamp(a)+' --> '+stamp(b),
                      text.replace('**','').replace('<br>','\n'),'']
    (check/'字幕核对.srt').write_text('\n'.join(lines),encoding='utf-8-sig')
    print(len(rows),'shots,',len(lines)//4,'captions,',len(entries),'events')


def export():
    prepare()
    sys.argv = ['events.py',str(SHEET),str(MASTER),'--export',str(MOVIE)]
    events.main()


if __name__=='__main__':
    prepare()
