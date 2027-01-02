"""Decode the published file, check its frame clock, compare it with V1.2 and audit sound."""
import argparse
from pathlib import Path
import re
import subprocess
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / '.agents/skills/vibe-knowledge-cinema/scripts'))
import events
import render


def decode(movie, count, geometry):
    # Log original timestamps before downsizing; no resampling of the time axis.
    result = subprocess.run([
        render.FF, '-hide_banner', '-nostats', '-xerror', '-i', movie, '-an',
        '-vf', 'showinfo=checksum=0,scale=256:144:flags=area,format=gray',
        '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'
    ], capture_output=True, check=True)
    info = result.stderr.decode('utf8', errors='replace')
    stream = next(line for line in info.splitlines() if 'Video:' in line)
    print(stream)
    if geometry not in stream or '30 fps' not in stream:
        raise ValueError('Unexpected video format')
    num, den = map(int, re.search(r'config in time_base: (\d+)/(\d+)', info).groups())
    pts = np.array([int(t) for t in re.findall(r'\bn:\s*\d+\s+pts:\s*(-?\d+)', info)])
    if len(pts) != count or np.max(np.abs(pts*num*30 - np.arange(count)*den)) > 30*num:
        raise ValueError('Unexpected timestamps or frame count')
    return np.frombuffer(result.stdout, np.uint8).reshape(count, 144, 256)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('movie', type=Path)
    ap.add_argument('reference', type=Path, help='Original 65 s V1.2 trial')
    args = ap.parse_args()
    final = decode(args.movie, 2070, '1920x1080')
    ref = decode(args.reference, 1950, '1280x720')
    # Small variations in rasterization and font hinting are expected at 1080p.
    diff = np.array([np.abs(a.astype(np.int16)-b).mean() for a,b in zip(final,ref)])
    print(f'1950 aligned frames: mean luma change {diff.mean():.3f}, '
          f'max frame mean {diff.max():.3f} at F{diff.argmax()}')
    if diff.max() > 6:
        raise ValueError('Review scene alignment with V1.2')
    peaks = final.max(axis=(1,2))
    if peaks[1944:1956].max() > 4 or peaks[2061:].max() > 4 or peaks[1968:2043].min() < 180:
        raise ValueError('Check coda transition, legibility or last black frames')
    events.audit(args.movie, *events.prepare(args.movie.parent / 'work' / '事件表.json'))
    print('2070 frames, 30 fps, 69 s. Coda and audio checks passed.')


if __name__ == '__main__':
    main()
