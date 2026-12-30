"""Create dry event-only variants. Entrypoint inputs match trial.py."""
import sys, json, wave
import numpy as np
from trial import SHOTS, ROOT, WORK, CUES
import events

RATE = events.RATE


def shoe(frame, length, kind, directory=WORK):
    """Sole contact plus a short scuff. No loop, room tone or musical bed."""
    rng=np.random.default_rng(frame)
    t=np.arange(round(length*RATE))/RATE
    noise=rng.normal(size=len(t))
    def soft(w):
        k=np.hanning(w)
        return np.convolve(noise,k,'same')/np.sqrt(k@k)
    attack=1-np.exp(-t*750)
    heel=soft(113 if kind=='leather' else 78)*np.exp(-t*51)
    sole=(soft(22)-.4*soft(37))*.32*np.exp(-t*65)
    if kind=='scrape':
        out=(soft(25)*.35+soft(8)*.08)*np.exp(-t*14)+heel*.6
    else:
        out=heel+sole+np.roll(sole,round(RATE*.028))*.51
    out*=attack*np.minimum(1,(length-t)*38)
    name=f'step-{frame}.wav'
    with wave.open(str(directory/name),'wb') as f:
        f.setparams((1,2,RATE,0,'NONE',''))
        f.writeframes((out*27000/max(abs(out))).astype('<i2').tobytes())
    return name


def cue_sheet(key):
    first,last,title=SHOTS[key]
    clips={}
    entries=[]
    for n,length in CUES:
        if not first<=n<last:
            continue
        if n<780:
            left=n in [316,424,549,671]
            start=.14 if left else 1.158
            source='ticks.wav'
            label='快钟过顶' if left else '慢钟过顶'
            peak,pan=-14,(-.27 if left else .27)
        elif n==1279:
            source,start='glint.wav',.245
            label,peak,pan='群亮定格',-9,0
        else:
            kind=('scrape' if n in [1734,2772] else
                  'leather' if n in [1461,2040,2250,3075,3180] else 'rubber')
            source,start=shoe(n,length,kind),0
            label={'scrape':'收步','leather':'皮鞋','rubber':'球鞋'}[kind]
            peak,pan=(-16 if kind=='leather' else -17),0
        clips[str(n)]=[source,start,start+length]
        entries.append(dict(frame=n-first,label=f'F{n} {label}',clip=str(n),db=peak,pan=pan))
    sheet=WORK/f'V3-{key}.json'
    sheet.write_text(json.dumps(dict(fps=30,frames=last-first,clips=clips,events=entries),
                                ensure_ascii=False,indent=2),encoding='utf-8')
    name=f'V3-{key}-{title}.mp4'
    src=ROOT/'星织-静音'/name
    dest=ROOT/'Park-事件音效'/name
    dest.parent.mkdir(exist_ok=True)
    print(name, flush=True)
    sys.argv=['events.py',str(sheet),str(src),'--export',str(dest)]
    events.main()


if __name__=='__main__':
    for key in sys.argv[1:]:
        cue_sheet(key)
