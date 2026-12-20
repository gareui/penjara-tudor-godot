#!/usr/bin/env python3
"""v24: model item baru (pisau sita, besi rongsok, jebakan besi) 128x128.
Digambar di grid 64 lalu upscale NEAREST 2x, bahasa sama dengan model lama:
siluet chunky, outline gelap, bayangan kontak, tag berlian amber Tudor.
Bentuk dari fungsi benda penjara: pisau sitaan berukir segel, besi rongsok
rantai/baut, jebakan rahang bergerigi. Orisinal, tanpa aset luar."""
from PIL import Image, ImageDraw
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "art")
INK = (16, 15, 18, 255)
STEEL_D = (48, 49, 54, 255)
STEEL = (81, 82, 87, 255)
STEEL_L = (133, 130, 123, 255)
CREAM = (216, 201, 165, 255)
WOOD_D = (55, 39, 32, 255)
WOOD = (103, 74, 54, 255)
RED = (120, 52, 54, 255)
AMBER = (206, 129, 54, 255)
SHADOW = (0, 0, 0, 110)


def canvas():
    im = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([8, 52, 54, 60], fill=SHADOW)  # bayangan kontak
    return im, d


def tag(d):
    # tag berlian amber khas model item Tudor
    d.polygon([(54, 48), (61, 55), (54, 62), (47, 55)], fill=INK)
    d.polygon([(54, 50), (59, 55), (54, 60), (49, 55)], fill=AMBER)
    d.polygon([(54, 53), (56, 55), (54, 57), (52, 55)], fill=RED)


def save(im, name):
    im.resize((128, 128), Image.NEAREST).save(os.path.join(OUT, name))
    print(name)


def pisau():
    im, d = canvas()
    # bilah diagonal kanan-atas, satu sisi tajam terang, punggung gelap
    d.polygon([(24, 40), (52, 10), (57, 8), (56, 15), (32, 44)], fill=INK)
    d.polygon([(26, 39), (52, 12), (55, 11), (54, 15), (31, 42)], fill=STEEL)
    d.polygon([(26, 39), (52, 12), (53, 14), (30, 41)], fill=STEEL_L)  # mata tajam
    d.line([(34, 36), (48, 20)], fill=STEEL_D, width=2)  # alur bilah
    d.polygon([(40, 30), (43, 27), (45, 30), (42, 33)], fill=RED)  # segel ukir
    # pelindung tangan kuningan kusam + gagang kayu berbalut kain merah
    d.polygon([(20, 38), (30, 46), (27, 50), (17, 42)], fill=INK)
    d.polygon([(21, 39), (29, 45), (27, 48), (19, 42)], fill=AMBER)
    d.polygon([(18, 42), (26, 48), (16, 58), (9, 52)], fill=INK)
    d.polygon([(18, 44), (24, 48), (15, 56), (11, 52)], fill=WOOD)
    for i in range(3):  # balutan
        d.line([(13 + i * 3, 54 - i * 2), (18 + i * 3, 49 - i * 2)], fill=RED, width=2)
    d.ellipse([7, 50, 14, 57], fill=STEEL_D, outline=INK)  # pommel
    tag(d)
    save(im, "item_pisau.png")


def besi():
    im, d = canvas()
    # tumpukan rongsok: mata rantai, baut, plat bengkok
    d.polygon([(10, 48), (34, 40), (52, 46), (46, 54), (16, 55)], fill=INK)
    d.polygon([(13, 47), (34, 41), (49, 46), (44, 52), (17, 53)], fill=STEEL_D)
    for cx, cy in [(20, 38), (30, 33), (41, 37)]:  # mata rantai
        d.ellipse([cx - 8, cy - 6, cx + 8, cy + 6], outline=INK, width=5)
        d.ellipse([cx - 8, cy - 6, cx + 8, cy + 6], outline=STEEL, width=3)
        d.arc([cx - 8, cy - 6, cx + 8, cy + 6], 180, 300, fill=STEEL_L, width=2)
    d.rectangle([44, 24, 50, 42], fill=INK)  # baut tegak
    d.rectangle([45, 25, 49, 41], fill=STEEL)
    d.polygon([(42, 24), (52, 24), (50, 18), (44, 18)], fill=STEEL_L, outline=INK)
    for y in (29, 34, 39):
        d.line([(45, y), (49, y)], fill=STEEL_D, width=1)
    d.polygon([(12, 34), (24, 28), (26, 33), (15, 39)], fill=STEEL, outline=INK)  # plat
    d.ellipse([17, 31, 21, 35], fill=INK)  # lubang plat
    d.line([(28, 46), (44, 49)], fill=AMBER, width=2)  # karat amber
    tag(d)
    save(im, "item_besi.png")


def jebakan():
    im, d = canvas()
    # rahang jebakan besi terbuka, gigi segitiga, pegas + rantai pendek
    d.ellipse([10, 34, 54, 56], outline=INK, width=6)
    d.ellipse([10, 34, 54, 56], outline=STEEL_D, width=4)
    d.arc([10, 34, 54, 56], 180, 330, fill=STEEL_L, width=2)
    for i in range(7):  # gigi atas
        x = 16 + i * 6
        d.polygon([(x, 38), (x + 4, 38), (x + 2, 28)], fill=STEEL, outline=INK)
    for i in range(6):  # gigi bawah berselang
        x = 19 + i * 6
        d.polygon([(x, 50), (x + 4, 50), (x + 2, 43)], fill=STEEL_D, outline=INK)
    d.ellipse([26, 40, 38, 50], fill=WOOD_D, outline=INK)  # pelat pemicu
    d.ellipse([29, 42, 35, 48], fill=RED)
    d.rectangle([30, 18, 34, 34], fill=INK)  # tuas pegas
    d.rectangle([31, 19, 33, 33], fill=STEEL)
    d.ellipse([27, 13, 37, 21], outline=INK, width=4)
    d.ellipse([27, 13, 37, 21], outline=AMBER, width=2)  # cincin tarik
    for cx in (52, 58):  # rantai jangkar
        d.ellipse([cx - 4, 46, cx + 4, 54], outline=STEEL, width=3)
    tag(d)
    save(im, "item_jebakan_besi.png")


if __name__ == "__main__":
    pisau(); besi(); jebakan()
