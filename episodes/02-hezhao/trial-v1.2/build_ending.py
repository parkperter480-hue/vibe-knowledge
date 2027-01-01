"""Make the 65 s V1.2 cut. An unchanged V1.1 master permits an exact GOP copy to 50 s."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'trial-v1.1'))
import build as original
from sound import effects

sys.path.insert(0, str(original.SKILL))
import events
import render

END = 1950
CUT = 1500
PREVIOUS = 'de5824a6145ce7d34574532c3286c1964be71a8e379a9329ec778922705a2b7f'
NAME = '合照-V1.2-720p-事件音效.mp4'
LINES = [
    [16, 1605, 1656, '「这张，算吗？」'],
    [17, 1656, 1695, '「算。」'],
    [18, 1725, 1770, '我洗了两张。'],
    [19, 1770, 1860, '隔着12秒，我们有了第一张合照。'],
    [20, 1860, 1935, '也是最后一张。'],
]


def make_source(work):
    code, cues = original.prepare(work)
    code = code.replace('export async function setup(', 'async function originalSetup(')
    code += 'const ENDING=' + json.dumps(LINES, ensure_ascii=False) + ';\n'
    code += (HERE / 'ending.js').read_text(encoding='utf8')
    return code, cues


def video_frames(movie):
    data = events.run('-i', movie, '-an', '-vf', 'scale=1:1', '-fps_mode', 'passthrough',
                      '-pix_fmt', 'gray', '-f', 'rawvideo', '-')
    return len(data)


def assemble(scene, master, tmp):
    picture = tmp / 'picture.mp4'
    if master is None:
        render.pictures('three', scene, 0, END, 1280, 720, tmp, picture)
        return picture
    if hashlib.sha256(master.read_bytes()).hexdigest() != PREVIOUS:
        raise ValueError('Unknown prefix source. Omit --master for a full render.')
    # F1500 starts a closed GOP in this master. Cut the video only, before the phone.
    head, tail = tmp / 'head.mp4', tmp / 'tail.mp4'
    events.run('-i', master, '-map', '0:v:0', '-frames:v', CUT, '-c:v', 'copy', head)
    assert video_frames(head) == CUT
    render.pictures('three', scene, CUT, END-CUT, 1280, 720, tmp, tail)
    manifest = tmp / 'edit.txt'
    manifest.write_text("file 'head.mp4'\nfile 'tail.mp4'\n", encoding='ascii')
    events.run('-f', 'concat', '-safe', '1', '-i', manifest, '-c:v', 'copy', '-an', picture)
    return picture


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('folder', type=Path)
    ap.add_argument('--master', type=Path)
    ap.add_argument('--inspect', nargs='+', type=int)
    args = ap.parse_args()
    folder = args.folder.resolve()
    if folder.is_relative_to(original.ROOT.parents[2]):
        ap.error("Use a folder outside the repository")
    work = folder/'work'
    code, cues = make_source(work)
    if args.inspect:
        original.still(work, code, args.inspect)
        return
    dst = folder / NAME
    if dst.exists():
        ap.error("Use a new output folder")
    scene = work / 'hezhao12.three.mjs'
    scene.write_text(code, encoding='utf8')
    sheet = effects(work, cues)
    cfg = json.loads(sheet.read_text(encoding='utf8'))
    cfg['frames'] = END
    sheet.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding='utf8')
    pcm, peaks = events.prepare(sheet)
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        picture = assemble(scene, args.master, Path(tmp))
        out = Path(tmp) / 'event.mp4'
        events.mux(picture, out, pcm)
        assert video_frames(out) == END
        events.audit(out, pcm, peaks)
        out.rename(dst)
    print(dst, '1950 frames | 30 fps | 65 s')


if __name__ == '__main__':
    main()
