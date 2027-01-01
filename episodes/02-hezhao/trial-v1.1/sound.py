"""Short dry Foley, with deterministic noise and damped material responses. No score."""
import json
import wave
import numpy as np

FS = 48000


def sample(index, length):
    n = round(length * FS)
    t = np.arange(n) / FS
    rng = np.random.default_rng(2541 + index)
    tau = 2*np.pi

    def band(low, high):
        f = np.fft.rfftfreq(n, 1/FS)
        w = (1 - np.exp(-(f / low)**4)) * np.exp(-(f / high)**4)
        x = np.fft.irfft(w * np.fft.rfft(rng.standard_normal(n)), n)
        return x / np.std(x)

    def hit(when, decay, pitch, brightness, hardness):
        z = np.maximum(0, t - when)
        envelope = (1 - np.exp(-z / .0004))*np.exp(-z/decay)
        tone = sum(a*np.sin(tau*pitch*p*z) for a, p in
                   [(1, 1), (.54, 1.59), (.37, 2.68), (.12, 4.77)])
        return envelope * (tone + brightness * band(790, hardness)*np.exp(-z/(.6*decay)))

    if index < 2:
        # Release lever, shutter blades, damped return of the mirror.
        offset = .049 if index else .032
        x = .68*hit(.004, .007, 1115, 2, 9300)
        x += hit(offset, .014, 279 if index else 387, 2.4, 6400)
        x += .48*hit(offset+.009, .006, 1340, 2.3, 9300)
        x += .38*hit(offset+.028, .011, 609, 1.3, 5100)
        x += .31*band(880, 4600)*np.exp(-((t-offset+.012)/.023)**2)
    elif index == 2:
        x = hit(.004, .012, 516, .23, 3600)
    elif index == 4:
        # A phone vibrating against timber, with a short spin-up and stop.
        amp = (1-np.exp(-t/.009)) * np.exp(-np.maximum(t-.085, 0)/.012)
        phase = tau*(158*t + 17*.012*np.exp(-t/.012))
        x = (np.sin(phase)+.71*np.sin(phase*2)+.27*np.sin(phase*4)+
             .1*band(230, 1250)) * amp * (.76+.24*np.exp(-((t-.046)/.012)**2))
        x += .48*hit(.013, .015, 338, .16, 2400)
    else:
        thin = index == 3
        center = .129 if thin else .17
        env = np.exp(-((t-center+.035)/.065)**2)
        # Fast, irregular fibre friction plus a creasing transient or a desk tap.
        grit = band(810 if thin else 350, 7850 if thin else 3900)
        x = env*grit*(.25+.10*band(15, 138))*(1 if thin else .64)
        for _ in range(16):
            at = rng.uniform(.03, center+.014)
            x += grit * rng.uniform(.06, .24)*np.exp(-((t-at)/.0025)**2)
        if thin:
            x += .25*hit(center, .008, 620, 2.3, 6450)
            x += .16*hit(.205, .011, 366, 1.65, 3900)
        else:
            x += .93*hit(center, .012, 249, .56, 4200)
            x += .23*hit(center+.018, .009, 485, .24, 4250)
    x *= np.clip(t/.002, 0, 1)*np.clip((length-t)/.012, 0, 1)
    return np.round(x/np.max(np.abs(x))*30000).astype('<i2')


def effects(work, cues):
    sheet = {"fps": 30, "frames": 1800, "clips": {}, "events": []}
    entries = [
        ("开帘", .12, -10), ("合帘", .16, -8), ("木质轻扣", .08, -15),
        ("翻开节目单", .28, -11), ("消息短振", .15, -14), ("相纸落桌", .25, -10)]
    for j, (frame, (name, length, peak)) in enumerate(zip(cues, entries, strict=True)):
        filename = f"cue-{frame}.wav"
        with wave.open(str(work/filename), 'wb') as f:
            f.setparams((1, 2, FS, 0, 'NONE', 'NONE'))
            f.writeframes(sample(j, length).tobytes())
        sheet["clips"][name] = [filename, 0, length]
        sheet["events"].append({"clip": name, "label": name, "frame": frame, "db": peak})
    path = work / '事件表.json'
    path.write_text(json.dumps(sheet, ensure_ascii=False, indent=2), encoding='utf8')
    return path
