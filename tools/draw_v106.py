#!/usr/bin/env python3
"""v106 siklus 73: environment — lantai/tembok batu gelap gambar ulang.

Audit v105: floor_stone lempeng tan terang datar, wall_stone abu terang;
di bawah LUT keduanya melompat terang di inti lentera dan pola berulang
terbaca. Digambar ulang grid kasar 128 -> upscale NEAREST 2x (256):
- lantai 2x2 lempeng besar, nilai batu hangat gelap, retak/lumut/noda
  beda tiap lempeng, tepi adukan gelap, kilau basah tipis satu sisi.
- tembok ashlar baris bata bergeser, muka atas terang tipis, kaki lumut
  lembap, retak gugus (bukan tiap tile), jelaga atas.
- props: merah terang (selimut kasur, atap sumur, panji altar) dikusamkan
  ke merah Tudor agar tidak melompat dari palet gelap.
Pencahayaan lentera anti-pusing ada di scripts/main.gd (radius stabil,
tanpa Bayer titik/tile, falloff halus) — bukan di aset ini.
"""
from PIL import Image, ImageDraw
import os, random

ROOT = os.path.join(os.path.dirname(__file__), "..")
ART = os.path.join(ROOT, "assets/art")
rng = random.Random(20261221)

FLOOR = [(86, 76, 66), (78, 68, 60), (92, 80, 68), (72, 64, 58)]
FLOOR_LT = (112, 98, 82); FLOOR_SH = (48, 42, 38); GROUT = (30, 27, 26)
MOSS = (62, 76, 48); MOSS_DK = (42, 54, 36); WET = (96, 104, 108)
WALL = [(104, 96, 86), (96, 88, 80), (112, 102, 90), (90, 84, 76)]
WALL_LT = (138, 126, 106); WALL_SH = (58, 52, 48); SOOT = (40, 36, 36)


def floor():
    im = Image.new("RGBA", (128, 128), GROUT + (255,))
    d = ImageDraw.Draw(im)
    for q in range(4):
        x0, y0 = (q % 2) * 64, (q // 2) * 64
        base = FLOOR[q]
        d.rectangle([x0 + 2, y0 + 2, x0 + 61, y0 + 61], fill=base + (255,))
        d.rectangle([x0 + 2, y0 + 2, x0 + 61, y0 + 5], fill=FLOOR_LT + (255,))
        d.rectangle([x0 + 2, y0 + 2, x0 + 5, y0 + 61], fill=tuple(min(255, c + 14) for c in base) + (255,))
        d.rectangle([x0 + 2, y0 + 57, x0 + 61, y0 + 61], fill=FLOOR_SH + (255,))
        d.rectangle([x0 + 57, y0 + 2, x0 + 61, y0 + 61], fill=tuple(max(0, c - 16) for c in base) + (255,))
        # bintik batu deterministik, berkelompok bukan noise rata
        for _ in range(10):
            x, y = x0 + rng.randrange(6, 58), y0 + rng.randrange(6, 58)
            c = tuple(max(0, min(255, v + rng.choice((-12, -8, 8, 12)))) for v in base)
            d.rectangle([x, y, x + rng.choice((1, 2, 3)), y + 1], fill=c + (255,))
        # retak satu gugus per lempeng
        cx, cy = x0 + rng.randrange(14, 44), y0 + rng.randrange(12, 40)
        pts = [(cx, cy)]
        for i in range(4):
            cx += rng.choice((-5, -2, 3, 6)); cy += rng.choice((3, 5, 7))
            pts.append((cx, cy))
        d.line(pts, fill=(34, 30, 28, 255), width=1)
        # lumut di sudut bawah + noda basah
        for _ in range(9):
            x, y = x0 + rng.randrange(4, 56), y0 + rng.randrange(46, 60)
            d.rectangle([x, y, x + rng.choice((2, 3, 4)), y + 1], fill=rng.choice((MOSS, MOSS_DK)) + (255,))
        if q in (1, 2):
            d.ellipse([x0 + 22, y0 + 38, x0 + 44, y0 + 46], fill=(62, 64, 62, 255))
            d.arc([x0 + 24, y0 + 39, x0 + 42, y0 + 45], 200, 320, fill=WET + (255,), width=1)
    return im.resize((256, 256), Image.NEAREST)


def wall():
    im = Image.new("RGBA", (128, 128), GROUT + (255,))
    d = ImageDraw.Draw(im)
    rows = [(0, 0), (21, -18), (42, 0), (63, -18), (84, 0), (105, -18)]
    for ri, (y0, off) in enumerate(rows):
        x = off
        bi = 0
        while x < 128:
            w = 42
            base = WALL[(ri + bi) % 4]
            d.rectangle([x + 2, y0 + 2, x + w - 3, y0 + 18], fill=base + (255,))
            d.rectangle([x + 2, y0 + 2, x + w - 3, y0 + 4], fill=WALL_LT + (255,))
            d.rectangle([x + 2, y0 + 15, x + w - 3, y0 + 18], fill=WALL_SH + (255,))
            for _ in range(10):
                px, py = x + rng.randrange(4, max(5, w - 6)), y0 + rng.randrange(5, 16)
                c = tuple(max(0, min(255, v + rng.choice((-10, 8, 12)))) for v in base)
                d.rectangle([px, py, px + 2, py + 1], fill=c + (255,))
            if (ri * 3 + bi) % 5 == 2:  # takik pecah sesekali
                d.polygon([(x + w - 10, y0 + 18), (x + w - 3, y0 + 11), (x + w - 3, y0 + 18)], fill=GROUT + (255,))
            x += w; bi += 1
    # jelaga atas, lumut lembap kaki, retak gugus bawah jendela
    for y in range(14):
        d.line([(0, y), (127, y)], fill=SOOT + (max(0, 90 - y * 7),))
    for _ in range(46):
        x, y = rng.randrange(0, 124), rng.randrange(104, 127)
        d.rectangle([x, y, x + rng.choice((2, 3, 5)), y + 1], fill=rng.choice((MOSS, MOSS_DK)) + (255,))
    pts = [(86, 30), (90, 46), (84, 60), (89, 76), (85, 92)]
    d.line(pts, fill=(34, 30, 28, 255), width=1)
    d.line([(89, 76), (98, 84)], fill=(34, 30, 28, 255), width=1)
    return im.resize((256, 256), Image.NEAREST)


def mute_reds():
    for name in ("bed", "sumur", "altar"):
        p = os.path.join(ART, name + ".png")
        im = Image.open(p).convert("RGBA")
        px = im.load()
        for y in range(im.height):
            for x in range(im.width):
                r, g, b, a = px[x, y]
                if a and r > 130 and r > g * 1.7 and r > b * 1.7:
                    px[x, y] = (int(r * 0.62), int(g * 0.8 + 8), int(b * 0.8 + 10), a)
        im.save(p); print("mute", name)


if __name__ == "__main__":
    floor().save(os.path.join(ART, "floor_stone.png")); print("floor_stone 256")
    wall().save(os.path.join(ART, "wall_stone.png")); print("wall_stone 256")
    mute_reds()
    qc = Image.new("RGB", (512, 256), (24, 20, 28))
    qc.paste(Image.open(os.path.join(ART, "floor_stone.png")), (0, 0))
    qc.paste(Image.open(os.path.join(ART, "wall_stone.png")), (256, 0))
    os.makedirs(os.path.join(ROOT, "qc/v106-after"), exist_ok=True)
    qc.save(os.path.join(ROOT, "qc/v106-after/lantai-tembok-v106.png"))
