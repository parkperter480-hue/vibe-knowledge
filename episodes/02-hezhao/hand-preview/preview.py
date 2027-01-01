"""Preview only the two approved time positions. Never encode or touch either movie."""
import argparse
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "trial-v1.2"))
from build_ending import make_source, original


def with_grip(source, design="grip.js"):
    # Swap only the live-side prop, upstream of the common scene compositor.
    start = source.index("  function stick(f){")
    stop = source.index("  function space(f){", start)
    return source[:start] + (HERE / design).read_text(encoding='utf8') + '\n' + source[stop:]


def main(folder, version):
    if folder.is_relative_to(original.ROOT.parents[2]):
        raise ValueError("Keep stills outside the repository")
    folder.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=folder) as tmp:
        work = Path(tmp)
        source, _ = make_source(work)
        stills = {378: '蓝棒-12.6秒-F378.png', 744: '橘棒-24.8秒-F744.png'}
        design = 'grip.js' if version == 1 else f'grip-v{version}.js'
        original.still(work, with_grip(source, design), list(stills))
        for f, name in stills.items():
            (work / f'frame{f}.png').replace(folder / name)
            print(folder / name)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('folder', type=Path)
    parser.add_argument('--version', type=int, choices=(1, 2, 3), default=1)
    args = parser.parse_args()
    main(args.folder.resolve(), args.version)
