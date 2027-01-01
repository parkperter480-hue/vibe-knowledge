"""Skia interface example. Small-angle pendulums, length ratio 1:4."""
import math
import skia


def draw(c, f, width, height):
    c.scale(width / 1280, height / 720)
    c.clear(0xff0c1928)
    arm = skia.Paint(Color=0xff94b5c2, AntiAlias=True, StrokeWidth=3)
    c.drawLine(180, 150, 1100, 150, arm)
    for x, period, color in [(380, 1, 0xfff7c17c), (880, 2, 0xff7dc9d3)]:
        a = 0.22 * math.cos(2 * math.pi * f / (period * 30))
        length = 96 * period ** 2
        tip = (x + length * math.sin(a), 150 + length * math.cos(a))
        c.drawLine(x, 150, *tip, arm)
        c.drawCircle(x, 150, 7, arm)
        c.drawCircle(*tip, 21, skia.Paint(Color=color, AntiAlias=True))
