#!/usr/bin/env python3
"""Grandpa napping through his own birthday surprise.

One square picture, standard library drawing: grandpa
asleep in his armchair at the calm centre, family frozen
mid-shout around him, cake with lit candles, balloons,
party hats and a banner. Warm first, busy second.
Same bytes on every run.
"""

import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        at = (y * W + x) * 3
        px[at:at + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, rgb)


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, rgb)


def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)


def line(x0, y0, x1, y1, w, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        circle(x0 + (x1 - x0) * i // steps,
               y0 + (y1 - y0) * i // steps, w, rgb)


def tri(ax, ay, bx, by, cx, cy, rgb):
    area = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
    if area == 0:
        return
    for y in range(min(ay, by, cy), max(ay, by, cy) + 1):
        for x in range(min(ax, bx, cx), max(ax, bx, cx) + 1):
            u = ((bx - x) * (cy - y) - (cx - x) * (by - y)) / area
            v = ((cx - x) * (ay - y) - (ax - x) * (cy - y)) / area
            if u >= 0 and v >= 0 and u + v <= 1:
                put(x, y, rgb)


def balloon(cx, cy, rgb):
    ellipse(cx, cy, 52, 66, rgb)
    ellipse(cx - 18, cy - 24, 16, 24, (255, 255, 255))
    tri(cx - 10, cy + 66, cx + 10, cy + 66, cx, cy + 84, rgb)
    line(cx, cy + 84, cx - 14, cy + 170, 3, (90, 80, 80))


def person(cx, base, skin, shirt, hat, arm_up=True):
    # Simple frozen family member: head, party hat, body,
    # one arm up mid-cheer, other hand over the mouth.
    ellipse(cx, base - 120, 62, 120, shirt)
    circle(cx, base - 285, 46, skin)
    tri(cx - 42, base - 318, cx + 42, base - 318, cx, base - 420, hat)
    circle(cx, base - 420, 14, (255, 240, 180))
    if arm_up:
        line(cx - 50, base - 200, cx - 130, base - 330, 20, shirt)
        circle(cx - 134, base - 338, 18, skin)
    line(cx + 50, base - 200, cx + 34, base - 272, 20, shirt)
    circle(cx + 30, base - 276, 17, skin)   # hand over mouth
    circle(cx - 16, base - 292, 6, (40, 32, 30))
    circle(cx + 16, base - 292, 6, (40, 32, 30))


def scene():
    rect(0, 0, W, 760, (246, 231, 205))
    rect(0, 760, W, H, (172, 128, 92))
    ellipse(512, 920, 480, 110, (150, 70, 66))
    # Banner across the top with pennants.
    line(40, 70, 984, 70, 5, (120, 90, 70))
    colours = [(214, 84, 84), (240, 178, 84), (96, 168, 140),
               (92, 140, 205), (190, 110, 190)]
    for i in range(12):
        x = 70 + i * 78
        tri(x, 72, x + 64, 72, x + 32, 150, colours[i % 5])
    balloon(120, 300, (214, 84, 84))
    balloon(905, 285, (92, 140, 205))
    balloon(845, 430, (240, 178, 84))
    balloon(175, 455, (96, 168, 140))
    # Family frozen on both sides.
    person(215, 900, (240, 196, 160), (92, 140, 205), (214, 84, 84))
    person(815, 900, (196, 140, 104), (214, 120, 90), (96, 168, 140))
    person(120, 960, (240, 196, 160), (240, 178, 84), (92, 140, 205),
           arm_up=False)
    person(910, 960, (222, 168, 128), (150, 110, 190), (240, 178, 84))
    # Cake on a side table, candles lit, nobody singing yet.
    rect(700, 700, 880, 730, (120, 84, 60))
    rect(730, 730, 752, 880, (120, 84, 60))
    rect(828, 730, 850, 880, (120, 84, 60))
    rect(715, 640, 865, 702, (250, 244, 230))
    rect(715, 640, 865, 668, (240, 170, 190))
    rect(745, 592, 835, 642, (250, 244, 230))
    rect(745, 592, 835, 616, (240, 170, 190))
    for x in (765, 790, 815):
        rect(x - 4, 548, x + 4, 594, (250, 250, 250))
        ellipse(x, 536, 9, 16, (252, 196, 84))
        ellipse(x, 540, 4, 8, (255, 240, 190))
    # Grandpa's armchair, calm centre.
    rect(330, 430, 694, 860, (128, 84, 66))
    rect(330, 430, 694, 560, (142, 96, 74))
    rect(300, 600, 400, 880, (116, 74, 58))
    rect(624, 600, 724, 880, (116, 74, 58))
    ellipse(512, 470, 182, 70, (154, 108, 82))
    # Grandpa asleep: head tipped, blanket, slippers.
    ellipse(512, 720, 150, 150, (96, 130, 160))     # cardigan
    ellipse(512, 800, 170, 95, (190, 84, 80))       # blanket
    ellipse(512, 800, 170, 40, (205, 105, 100))
    line(380, 790, 644, 790, 6, (160, 64, 62))
    line(380, 830, 644, 830, 6, (160, 64, 62))
    circle(500, 540, 82, (240, 196, 160))           # head
    ellipse(500, 478, 84, 38, (235, 235, 232))      # white hair
    ellipse(430, 540, 26, 60, (235, 235, 232))
    ellipse(570, 540, 26, 60, (235, 235, 232))
    line(452, 545, 486, 545, 6, (90, 70, 60))       # closed eyes
    line(518, 545, 552, 545, 6, (90, 70, 60))
    ellipse(502, 600, 44, 20, (235, 235, 232))      # moustache
    ellipse(502, 622, 20, 12, (210, 150, 130))      # open mouth
    ellipse(420, 760, 40, 26, (240, 196, 160))      # hands on blanket
    ellipse(604, 760, 40, 26, (240, 196, 160))
    ellipse(430, 905, 62, 26, (90, 110, 150))       # slippers
    ellipse(594, 905, 62, 26, (90, 110, 150))
    # Party hat slipped over one eye, still on.
    tri(455, 470, 545, 455, 520, 340, (214, 84, 84))
    circle(522, 336, 16, (255, 240, 180))
    # Zzz drifting up.
    for cx, cy, s in ((640, 430, 22), (690, 370, 30), (752, 295, 40)):
        line(cx - s, cy - s, cx + s, cy - s, 7, (110, 130, 180))
        line(cx + s, cy - s, cx - s, cy + s, 7, (110, 130, 180))
        line(cx - s, cy + s, cx + s, cy + s, 7, (110, 130, 180))
    # Confetti in the air, held mid-fall.
    for i, (x, y) in enumerate(((300, 250), (420, 200), (600, 230),
                                (720, 190), (250, 380), (780, 360),
                                (360, 320), (660, 320))):
        rect(x, y, x + 22, y + 10, colours[i % 5])


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(kind, data):
        body = kind + data
        return (struct.pack(">I", len(data)) + body
                + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as handle:
        handle.write(png)


def main():
    scene()
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    write_png(os.path.join(target, "entry.png"))
    print("grandpa asleep, party frozen, candles lit")


if __name__ == "__main__":
    main()

# Second revision Dec 25: rendered locally at 1024x1024;
# slipped party hat and drifting Zzz keep grandpa the
# calm centre while the family freezes around him.
