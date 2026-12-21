#!/usr/bin/env python3
"""v55 model item Lilin Segel: gambar 32x32 lalu upscale NEAREST ke 128.
Palet skill penjara-tudor-pixel-art: outline arang, lilin krem/tulang,
api amber lentera, segel merah kusam. Api lilin fisik, bukan jurus Seq.7."""
from PIL import Image, ImageDraw

OUT = "assets/art/item_lilin.png"
img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
INK = (16, 15, 18, 255)
WAX_D = (101, 85, 68, 255)
WAX_M = (161, 140, 107, 255)
WAX_L = (216, 201, 165, 255)
AMBER_D = (130, 68, 33, 255)
AMBER_M = (206, 129, 54, 255)
AMBER_L = (255, 211, 138, 255)
RED_D = (66, 31, 36, 255)
RED_M = (120, 52, 54, 255)

# bayangan kontak patah
d.ellipse([5, 27, 27, 31], fill=(0, 0, 0, 120))
# tiga batang lilin beda tinggi (siluet tidak seragam)
for x, top, w in [(7, 13, 6), (14, 9, 7), (22, 15, 5)]:
    d.rectangle([x, top, x + w - 1, 28], fill=WAX_M, outline=INK)
    d.rectangle([x + 1, top + 1, x + 2, 27], fill=WAX_L)          # sisi lentera
    d.rectangle([x + w - 2, top + 1, x + w - 1, 27], fill=WAX_D)  # sisi jauh
    d.ellipse([x, top - 2, x + w - 1, top + 2], fill=WAX_L, outline=INK)
    # lelehan wax
    d.rectangle([x + 1, top + 2, x + 2, top + 6], fill=WAX_L)
    # sumbu + api fisik kecil
    cx = x + w // 2
    d.line([cx, top - 2, cx, top - 4], fill=INK, width=1)
    d.polygon([(cx - 2, top - 4), (cx, top - 9), (cx + 2, top - 4), (cx, top - 3)], fill=AMBER_M)
    d.polygon([(cx - 1, top - 4), (cx, top - 7), (cx + 1, top - 4)], fill=AMBER_L)
# ikat segel merah kusam melintang bundel
d.rectangle([6, 21, 27, 24], fill=RED_M, outline=INK)
d.rectangle([6, 21, 27, 22], fill=(174, 85, 68, 255))
d.ellipse([14, 20, 19, 26], fill=RED_D, outline=INK)
d.polygon([(16, 21), (18, 23), (16, 25), (14, 23)], fill=AMBER_M)
# tetes wax di alas
for x in (8, 15, 23):
    d.ellipse([x, 27, x + 4, 29], fill=WAX_L)

img.resize((128, 128), Image.NEAREST).save(OUT)
print("saved", OUT)
