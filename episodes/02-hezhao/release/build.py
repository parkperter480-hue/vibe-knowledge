"""Render the original V1.2 scene at 1080p and append the approved 4 s card."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'trial-v1.2'))
sys.path.insert(0, str(HERE.parent / 'trial-v1.1'))
from build_ending import effects, events, make_source, render, video_frames

NAME = '合照-1080p-事件音效.mp4'
BOUNDS = (0, 600, 1290, 1950, 2070)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('folder', type=Path)
    parser.add_argument('--jobs', type=int, choices=(1, 2, 3), default=2)
    args = parser.parse_args()
    folder = args.folder.resolve()
    if folder.is_relative_to(HERE.parents[2]) or (folder / NAME).exists():
        parser.error('Choose a new destination outside the repository.')
    work = folder / 'work'
    work.mkdir(parents=True, exist_ok=True)
    code, cues = make_source(work)
    scene = work / 'release.three.mjs'
    scene.write_text(code, encoding='utf8')
    sheet = effects(work, cues)
    cfg = json.loads(sheet.read_text(encoding='utf8'))
    cfg['frames'] = BOUNDS[-1]
    sheet.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding='utf8')
    pcm, points = events.prepare(sheet)
    parts = [work / f'part{i}.mp4' for i in range(4)]
    shutil.copyfile(HERE.parent / 'ending-preview' / 'afterglow.ass', work / 'afterglow.ass')

    def part(i):
        n = BOUNDS[i+1] - BOUNDS[i]
        out = parts[i]
        print(f'Rendering {i}: {BOUNDS[i]} + {n}', flush=True)
        if i == 3:
            # libass resolves an unescaped relative file name in the working directory.
            import subprocess
            subprocess.run([render.FF, '-v', 'error', '-n', '-f', 'lavfi', '-i',
                            'color=black:s=1920x1080:r=30:d=4', '-vf', 'ass=afterglow.ass',
                            '-an', '-c:v', 'libx264', '-crf', '15', '-preset', 'fast',
                            '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries',
                            'bt709', '-color_trc', 'bt709', out], cwd=work, check=True)
        else:
            render.pictures('three', scene, BOUNDS[i], n, 1920, 1080, work, out)
        if video_frames(out) != n:
            raise ValueError(f'Incomplete segment {i}')
        print(f'Checked {out.name}', flush=True)

    part(3)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(part, range(3)))
    manifest = work / 'cuts.txt'
    manifest.write_text(''.join(f"file '{p.name}'\n" for p in parts), encoding='ascii')
    picture = work / 'picture.mp4'
    events.run('-n', '-f', 'concat', '-safe', '1', '-i', manifest, '-c:v', 'copy', picture)
    result = work / 'checked.mp4'
    events.mux(picture, result, pcm)
    if video_frames(result) != BOUNDS[-1]:
        raise ValueError('Unexpected final duration')
    events.audit(result, pcm, points)
    result.rename(folder / NAME)
    print(folder / NAME)


if __name__ == '__main__':
    main()
