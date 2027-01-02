"""Preview the last 15 seconds of the V1.2 master plus a 4-second coda."""
import argparse
import os
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('master', type=Path)
    parser.add_argument('folder', type=Path)
    args = parser.parse_args()
    master = args.master.resolve(strict=True)
    folder = args.folder.resolve()
    if folder.is_relative_to(HERE.parents[2]):
        parser.error('Keep exports outside the repository.')
    folder.mkdir(parents=True, exist_ok=True)
    dst = folder / '合照-结尾金句-19秒-720p-事件音效.mp4'
    filters = (
        '[0:v]trim=end_frame=450,setpts=PTS-STARTPTS,setsar=1[story];'
        'color=black:s=1280x720:r=30:d=4,ass=afterglow.ass[card];'
        '[story][card]concat=n=2:v=1:a=0[v];'
        '[0:a]atrim=end=15,asetpts=PTS-STARTPTS,apad=whole_dur=19[a]'
    )
    subprocess.run([
        os.environ.get('FFMPEG', 'ffmpeg'), '-hide_banner', '-n',
        '-ss', '50', '-i', master, '-filter_complex', filters,
        '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '15',
        '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-r', '30',
        '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', dst
    ], cwd=HERE, check=True)


if __name__ == '__main__':
    main()
