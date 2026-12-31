"""Render a trusted, baked Blender shot via Blender CLI or a compatible bpy wheel."""
from pathlib import Path
import sys

import bpy


def main():
    file, folder, *numbers = sys.argv[sys.argv.index("--") + 1:]
    start, count, w, h = map(int, numbers)
    bpy.ops.wm.open_mainfile(filepath=file, load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    r = scene.render
    if scene.camera is None or r.fps / r.fps_base != 30:
        raise ValueError("需要活动相机和 30 fps 的 .blend")
    first = scene.frame_start + start
    if first + count - 1 > scene.frame_end:
        raise ValueError("取帧越过场景结尾")
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    r.pixel_aspect_x = r.pixel_aspect_y = 1
    r.use_border = r.use_multiview = r.film_transparent = False
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.color_depth = "8"
    r.use_file_extension = True
    for i in range(count):
        scene.frame_set(first + i)
        r.filepath = str(Path(folder) / f"{i:08d}.png")
        bpy.ops.render.render(write_still=True)
        if not Path(r.filepath).is_file():
            raise RuntimeError(f"未写出第 {first+i} 帧")


if __name__ == "__main__":
    main()
