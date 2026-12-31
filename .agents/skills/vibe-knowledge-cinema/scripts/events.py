"""Render or check a frame-indexed, dry effects-only MP4. Requires numpy and ffmpeg."""
import argparse
import json
import os
from pathlib import Path
import subprocess as sp
import numpy as np

RATE = 48000

def run(*args, data=None):
    return sp.run([os.getenv("FFMPEG") or "ffmpeg", "-v", "error", "-xerror",
                   *map(str, args)], input=data, stdout=sp.PIPE, check=True).stdout

def decode(path, start=None, end=None):
    span = [] if start is None else ["-ss", start, "-t", end-start]
    raw = run(*span, "-i", path, "-map", "0:a:0", "-ac", 2, "-ar", RATE, "-f", "f32le", "-")
    return np.frombuffer(raw, dtype="<f4").reshape(-1, 2)

def video_hash(path):
    return run("-i",path,"-map","0:v:0","-c:v","copy","-f","hash","-hash","sha256","-")

def require(test, message):
    if not test:
        raise ValueError(message)

def prepare(sheet):
    cfg = json.loads(sheet.read_text(encoding="utf-8-sig"))
    fps, frames = cfg["fps"], cfg["frames"]
    require(fps > 0 and frames > 0, "Invalid frame count or rate")
    out = np.zeros((round(RATE*frames/fps),2), dtype="<f4")
    points = []
    cache = {}
    for e in sorted(cfg["events"], key=lambda x: x["frame"]):
        name = e["label"]
        require(type(e["frame"]) is int and 0 <= e["frame"] < frames, f"Invalid frame: {name}")
        cut = cfg["clips"][e["clip"]]
        file, start, end = cut
        require(0 <= start < end and end-start <= 1.001, f"Check clip length: {name}")
        if e["clip"] not in cache:
            cache[e["clip"]] = decode(sheet.parent/file, start, end).copy()
        sample = cache[e["clip"]].copy()
        n = len(sample)
        require(n >= 96 and n <= RATE+1, f"Invalid source range: {name}")
        ramp = min(n//4, 144)
        fade = min(n//3, 1440)
        sample[:ramp] *= np.linspace(0,1,ramp)[:,None]
        sample[-fade:] *= np.linspace(1,0,fade)[:,None]
        pan = e.get("pan",0)
        target = e["db"]
        require(abs(pan)<=1 and -65<=target<=0, f"Check dB/pan: {name}")
        sample *= [1-max(0,pan), 1+min(pan,0)]
        level = np.abs(sample).max(axis=1)
        require(level.max()>1e-6, f"Empty sound: {name}")
        sample *= 10**(target/20)/level.max()
        at = round(e["frame"]*RATE/fps)
        i = at-int(level.argmax())
        j = i+n
        require(i>=0 and j<=len(out), f"Outside film: {name}")
        require(not points or i>points[-1][1], f"Trim overlapping tails: {name}")
        out[i:j] = sample
        points.append((i,j,at,name))
    return out,points

def audit(path, out, points):
    raw = decode(path)
    require(abs(len(raw)-len(out)) < 2048, "Audio duration differs from cue sheet")
    level = np.abs(raw).max(axis=1)
    require(np.isfinite(level).all() and level.max()<1, "Invalid or clipped audio")
    outside = np.ones(len(raw),dtype=bool)
    for i,j,at,name in points:
        outside[max(0,i-2048):j+2048] = False  # AAC transform padding
    active = level > 10**(-70/20)
    leaked = np.flatnonzero(outside & active)
    print(f"{len(points)} cues | {active.sum()/RATE:.3f}s above -70 dBFS (samples)"
          f" | {len(leaked)} unexpected samples")
    if len(leaked):
        raise ValueError(f"Unexpected sound near {leaked[0]/RATE:.3f}s")
    for i,j,at,name in points:
        window = level[i:j]
        require(window.size and window.max()>1e-5,f"Missing effect: {name}")
        peak = int(window.argmax()) + i
        print(f"{name}  {peak/RATE:.3f}s  {20*np.log10(window.max()):.1f} dBFS")
        require(abs(peak-at)<=RATE*.0334, f"Peak moved: {name}")
    # Long uninterrupted spans can also hide inside densely packed event windows.
    bins = np.flatnonzero(np.maximum.reduceat(level,np.arange(0,len(raw),480))>10**(-70/20))
    groups = np.split(bins, np.where(np.diff(bins)>1)[0]+1)
    longest = max(map(len,groups))*.01
    print(f"Longest active run (10 ms blocks): {longest:.2f}s")
    require(longest<=1.10, "Review sustained sound / tail overlap")

def mux(video, dst, out):
    require(not dst.exists(), f"File exists: {dst}")
    run("-n","-i",video,"-f","f32le","-ar",RATE,"-ac",2,"-i","pipe:0",
        "-map","0:v:0","-map","1:a:0","-map_metadata","-1","-map_chapters","-1",
        "-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",
        dst, data=out.tobytes())
    require(video_hash(video)==video_hash(dst),"Video stream changed")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("sheet",type=Path)
    p.add_argument("video",type=Path)
    p.add_argument("--export",type=Path,help="New MP4. Without this option, audit input.")
    a = p.parse_args()
    out,points = prepare(a.sheet)
    dst = a.export or a.video
    if a.export:
        mux(a.video, dst, out)
        print("Video stream unchanged.")
    audit(dst,out,points)

if __name__=="__main__":
    main()
