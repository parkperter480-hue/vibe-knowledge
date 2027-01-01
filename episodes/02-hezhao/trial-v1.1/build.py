"""Build the local browser scene from this episode and its signed-off timing sheet."""
import argparse
import json
import re
import subprocess as sp
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT.parents[2] / ".agents/skills/vibe-knowledge-cinema/scripts"
FPS = 30
TOTAL = 1800
STEM = "合照-V1.1-720p-事件音效"


def prepare(work):
    work.mkdir(parents=True, exist_ok=True)
    source = (ROOT.parent / "04-分镜-v1.1.md").read_text(encoding="utf8")
    subs, cues = [], []
    prev = 0
    for line in source.splitlines():
        if re.match(r'^\|(\d\d|—)\|', line):
            n, _, bounds, text, _, sound, _ = line.strip('|').split('|')
            a, b = map(int, bounds.split('–'))
            assert a == prev and a < b
            prev = b
            if n != "—":
                subs.append([int(n), a, b, text.split('　')[0]])
            if sound.startswith("F"):
                cues.append(int(sound.split()[0][1:]))
    assert prev == TOTAL and len(subs) == 17
    assert cues == [240, 840, 1185, 1365, 1512, 1710]
    src = "const FRAME_SUBTITLES=" + json.dumps(subs, ensure_ascii=False) + ";\n"
    for name in ["paint", "space", "set", "film"]:
        src += (ROOT / (name + ".js")).read_text(encoding="utf8") + "\n"
    return src, cues


def still(work, code, frames):
    probe = work / "inspect.three.mjs"
    probe.write_text(code.replace("export async function setup", "async function init") +
                     "export async function setup(opts){const d=await init(opts);return f=>d(" +
                     str(frames) + "[f])}", encoding="utf8")
    data = sp.check_output(["node", SKILL / "browser.cjs", "three", probe, "0",
                            str(len(frames)), "1280", "720"])
    parts = data.split(b'\x89PNG\r\n\x1a\n')
    assert len(parts) == 1 + len(frames)
    for f, png in zip(frames, parts[1:]):
        (work / f'frame{f}.png').write_bytes(b'\x89PNG\r\n\x1a\n' + png)


def main():
    par = argparse.ArgumentParser()
    par.add_argument("folder", type=Path)
    par.add_argument("--inspect", type=int, nargs="+")
    par.add_argument("--sound", action="store_true")
    opt = par.parse_args()
    folder = opt.folder.resolve()
    if folder.is_relative_to(ROOT.parents[2]):
        par.error("Choose a destination outside the repository.")
    work = folder / "work"
    src, cues = prepare(work)
    if opt.inspect:
        still(work, src, opt.inspect)
        return
    from sound import effects
    sheet = effects(work, cues)
    if opt.sound:
        return
    scene = work / "hezhao.three.mjs"
    scene.write_text(src, encoding="utf8")
    sp.run([sys.executable, SKILL / "render.py", "合照", "--engine", "three", "--scene",
            scene, "--events", sheet, "--out", folder / (STEM + ".mp4")], check=True)


if __name__ == "__main__":
    main()
