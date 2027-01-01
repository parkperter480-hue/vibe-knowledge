"""Check the delivered MP4, not the scene in isolation. Does not render anything."""
import argparse
import json
import os
import re
import subprocess as sp
import sys
from pathlib import Path

import numpy as np
from build import ROOT, SKILL, STEM, TOTAL

sys.path.insert(0, str(SKILL))
import events


def check_text(sheet):
    script = (ROOT.parent / "03-脚本-v1.1.md").read_text(encoding="utf8")
    words = [re.sub(r"\s|<br>", "", s) for s in
             re.findall(r"\*\*\d\d\*\*(.*?)(?=\n\n)", script, re.S)]
    assert words == [text.replace("/", "") for _, _, _, text in sheet]
    assert sheet[11][1:3] == [1185, 1260]
    print(len(sheet), "caption strings match, interval of the difference label = 75 frames")


def inspect_movie(path, sheet):
    exe = os.getenv("FFMPEG", "ffmpeg")
    cmd = [exe, "-hide_banner", "-xerror", "-i", str(path), "-an", "-fps_mode",
           "passthrough", "-vf", "scale=480:270", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    # Use a stream to avoid keeping a minute of raw frames in memory.
    reference = None
    drift = []
    white = []
    checks = {}
    blue = []
    orange = []
    with sp.Popen(cmd, stdout=sp.PIPE, stderr=sp.PIPE) as proc:
        for f in range(TOTAL):
            a = np.frombuffer(proc.stdout.read(480*270*3), np.uint8).reshape(270, 480, 3)
            assert np.ptp(a) > 120, f"Blank at {f}"
            if f == 250:
                reference = a[78:153, 26:214].astype(np.int16)
            if 270 <= f < 840:
                # Look only at the crossing area. Exclude school lights and camera LED.
                left = a[78:153, 26:214].astype(np.int16)
                right = a[78:153, 250:438].astype(np.int16)
                red, green, b = right.transpose(2, 0, 1)
                blue.append(int(((b-red > 60) & (b > 155)).sum()))
                orange.append(int(((red-b > 65) & (red > 145)).sum()))
                if 450 <= f < 630:
                    drift.append(float(np.mean(np.abs(left-reference))))
                if f in (360, 720):
                    checks[f] = int(left[14:28, 87:101].max())
            if 1185 <= f < 1260:
                # The bracket text stays bright in its central dark gap.
                white.append(int((a[86:115, 274:357].min(axis=2) > 160).sum()))
        assert not proc.stdout.read(1), "Unexpected extra frames"
        log = proc.stderr.read().decode("utf8", errors="replace")
        assert proc.wait() == 0, log[-1500:]
        stream = next(line for line in log.splitlines() if "Video:" in line)
        print(stream)
        assert "1280x720" in stream and "30 fps" in stream
    print("Checked", TOTAL, "frames. Crossing peaks:", checks)
    print("450–629: max left drift", round(max(drift), 3),
          "min blue pixels", min(blue[180:360]), "max orange", max(orange[180:360]))
    print("Both tracks after exit:", min(blue[-30:]), min(orange[-30:]),
          "minimum bright area during reveal:", min(white))
    assert min(checks.values()) > 200 and max(drift) < 4
    assert min(blue[180:360]) > 100 and max(orange[180:360]) < 10
    assert min(blue[-30:]) > 100 and min(orange[-30:]) > 100
    assert min(white) > 130


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    opt = parser.parse_args()
    path = opt.folder / (STEM + ".mp4")
    work = opt.folder / "work"
    header = (work / "hezhao.three.mjs").read_text(encoding="utf8").splitlines()[0]
    sheet = json.loads(header.split("=", 1)[1].rstrip(";"))
    check_text(sheet)
    inspect_movie(path, sheet)
    events.audit(path, *events.prepare(work / "事件表.json"))
