"""Extract specific zero-based display frames to a new inspection sheet."""
import argparse
import os
from pathlib import Path
import subprocess as sp

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("movie", type=Path)
    parser.add_argument("sheet", type=Path)
    parser.add_argument("frames", nargs="+", type=int)
    parser.add_argument("--columns", type=int, default=3)
    args = parser.parse_args()
    ids = sorted(set(args.frames))
    if min(ids)<0 or args.columns<1:
        parser.error("Expected nonnegative indices and positive column count")
    exe = os.getenv("FFMPEG") or "ffmpeg"
    pick = "+".join(f"eq(n,{f})" for f in ids)
    raw = sp.check_output([exe,"-v","error","-xerror","-i",str(args.movie),"-an",
        "-vf",f"select='{pick}',scale=480:270","-fps_mode","passthrough",
        "-pix_fmt","rgb24","-f","rawvideo","-"])
    if len(raw) != len(ids)*480*270*3:
        parser.error("Not all requested frames exist")
    cols = min(args.columns,len(ids))
    rows = (len(ids)+cols-1)//cols
    sp.run([exe,"-v","error","-n","-f","rawvideo","-s","480x270","-pix_fmt","rgb24",
        "-i","pipe:0","-vf",f"tile={cols}x{rows}:padding=3","-frames:v","1",
        "-q:v","2","-update","1",str(args.sheet)],input=raw,check=True)
    print("Row-major indices:", ids)

if __name__=="__main__":
    main()
