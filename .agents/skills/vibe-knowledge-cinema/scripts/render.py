"""Plan a shot, or render a trusted scene with a frame-indexed effects sheet."""
import argparse
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess as sp
import sys
import tempfile

HERE = Path(__file__).resolve().parent
FF = os.environ.get("FFMPEG") or "ffmpeg"
EXT = {"skia": ".py", "canvas": ".canvas.mjs", "three": ".three.mjs", "blender": ".blend"}
# Explicit shot requirements outrank topic hints. Existing work takes precedence.
NEEDS = {"physical": "blender", "depth": "three", "web": "canvas", "flat": "skia",
         "cloud": "three"}
HINTS = [
    ("canvas", "网页交互 网页响应 可拖动"),
    ("skia", "固定注视 注视点 注视实验"),
    ("blender", "写实材质 光线追踪 真实折射 真实反射 焦散 刚体碰撞 流体仿真 布料模拟 电影级写实 cycles blender"),
    ("three", "空间几何 三维 3d 透视遮挡 环绕镜头 绕到背面 绕到月背 转到月背 遮挡关系 体积剖切 拆装 机械剖面 webgl three.js 空间视差 纵深视差 镜头绕行 绕拍 体积粒子 粒子隧道 粒子穿越 从侧面看"),
    ("canvas", "交互 网页 浏览器 动态排版 字形变换 时间轴拖动 canvas"),
    ("skia", "二维 2d 平面 轨迹图 曲线 统计图 投影图 数据对照 模型计算 步态 字幕卡"),
    ("three", "粒子云 点云 粒子聚合 粒子成形 粒子场 粒子星河 行星 月球 天体 太阳系 宇宙 齿轮 立方体"),
    ("skia", "光点 拖尾 线条"),
]


def choose(topic, engine="auto", scene=None, need=None):
    source = None
    if scene is not None:
        source = next((k for k, suffix in EXT.items()
                       if scene.name.lower().endswith(suffix)), None)
        if not source:
            raise ValueError("场景接口须为 " + ", ".join(EXT.values()))
    if engine != "auto":
        if source and source != engine:
            raise ValueError("指定引擎与场景格式冲突，请先适配场景")
        return engine, "明确指定"
    if source:
        return source, "沿用已有场景"
    if need:
        return NEEDS[need], "镜头要求 " + need
    for key, words in HINTS:
        for word in words.split():
            if word in topic.lower():
                return key, "题材提示 " + word
    return "skia", "无特殊空间或交互要求，默认二维"


def skia_frames(scene, start, count, width, height, pipe):
    import skia
    draw = runpy.run_path(str(scene))["draw"]

    def frame(f):
        surface = skia.Surface(width, height)
        canvas = surface.getCanvas()
        canvas.clear(skia.ColorBLACK)
        draw(canvas, f, width, height)
        return surface.makeImageSnapshot().toarray(colorType=skia.ColorType.kBGRA_8888_ColorType).tobytes()

    first = frame(start)
    frame(start + count - 1)
    if first != frame(start):
        raise ValueError("Skia 乱序复画不一致")
    for f in range(start, start + count):
        pipe.write(first if f == start else frame(f))


def blend_frames(scene, start, count, width, height, folder):
    helper = HERE / "blend.py"
    exe = os.getenv("BLENDER") or shutil.which("blender")
    cmd = ([exe, "--background", "--factory-startup", "--disable-autoexec",
            "--python-exit-code", "1", "--python", str(helper)] if exe else
           [sys.executable, str(helper)])
    sp.run([*cmd, "--", str(scene), str(folder), *map(str, (start, count, width, height))],
           check=True)
    return ["-framerate", "30", "-start_number", "0", "-i", str(folder / "%08d.png")]


def pictures(engine, scene, start, count, width, height, folder, dest):
    if engine == "skia":
        source = ["-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{width}x{height}",
                  "-framerate", "30", "-i", "pipe:0"]
    elif engine == "blender":
        source = blend_frames(scene, start, count, width, height, folder)
    else:
        source = ["-f", "image2pipe", "-framerate", "30", "-i", "pipe:0"]
    cmd = [FF, "-v", "error", "-xerror", "-n", *source, "-an", "-vf",
           "scale=out_color_matrix=bt709,format=yuv420p", "-colorspace", "bt709",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264",
           "-crf", "15", "-preset", "fast", str(dest)]
    if engine == "blender":
        sp.run(cmd, check=True)
        return
    with sp.Popen(cmd, stdin=sp.PIPE) as encoder:
        with encoder.stdin as pipe:
            if engine == "skia":
                skia_frames(scene, start, count, width, height, pipe)
            else:
                sp.run(["node", str(HERE / "browser.cjs"), engine, str(scene),
                        *map(str, (start, count, width, height))], stdout=pipe, check=True)
        if encoder.wait():
            raise RuntimeError("FFmpeg 编码失败")


def render(args, engine):
    from events import prepare, audit, run, mux
    dst = args.out.resolve()
    if dst.suffix.lower() != ".mp4" or dst.exists():
        raise ValueError("请使用未占用的 .mp4 路径")
    sheet = json.loads(args.events.read_text(encoding="utf-8-sig"))
    count = sheet["frames"]
    if sheet["fps"] != 30 or type(count) is not int or count < 1 or args.start < 0:
        raise ValueError("需要 30 fps、正整数总帧数、非负起帧")
    if not sheet["events"]:
        raise ValueError("交片需含事件音。纯留白镜头请连同相邻有声段导出")
    pcm, points = prepare(args.events)
    width, height = (1920, 1080) if args.final else (1280, 720)
    dst.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dst.parent) as tmp:
        folder = Path(tmp)
        picture = folder / "picture.mp4"
        video = folder / "event.mp4"
        pictures(engine, args.scene.resolve(strict=True), args.start, count,
                 width, height, folder, picture)
        mux(picture, video, pcm)
        decoded = run("-i", video, "-an", "-vf", "scale=1:1", "-fps_mode", "passthrough",
                      "-pix_fmt", "gray", "-f", "rawvideo", "-")
        if len(decoded) != count:
            raise ValueError(f"解码得到 {len(decoded)} 帧，预期 {count}")
        audit(video, pcm, points)
        with video.open("rb") as src, dst.open("xb") as out:
            shutil.copyfileobj(src, out)
    print(f"{dst} | {width}x{height} | {count} frames @30")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("topic", nargs="+", help="选型时可分开传入多个镜头")
    p.add_argument("--engine", choices=["auto", *EXT], default="auto")
    p.add_argument("--need", choices=NEEDS)
    p.add_argument("--scene", type=Path)
    p.add_argument("--events", type=Path)
    p.add_argument("--start", type=int, default=0)
    p.add_argument("--out", type=Path)
    p.add_argument("--final", action="store_true", help="Park 确认高清输出后才使用")
    args = p.parse_args()
    if len(args.topic) > 1 and (args.scene or args.out):
        p.error("批量选型时不要指定场景或导出路径")
    for topic in args.topic:
        engine, why = choose(topic, args.engine, args.scene, args.need)
        print(f"{topic} → {engine} | {why} | {EXT[engine]}", flush=True)
    if args.out:
        if not args.scene or not args.events:
            p.error("--out 需要 --scene 和 --events")
        render(args, engine)
    elif args.events or args.final or args.start:
        p.error("导出参数需要 --out")


if __name__ == "__main__":
    main()
