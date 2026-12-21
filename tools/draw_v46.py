#!/usr/bin/env python3
"""v46 (siklus 13): model item Abu Arang.

Bahasa item v35 (kanvas 64 skala 2, volume 3 nilai, outline+rim,
tag belah ketupat Tudor) lalu grade v43 satu file ini. Abu Arang:
kantong kain abu berleher sempit, mulut terbuka berisi abu pucat,
tumpukan abu tumpah + bara kecil di kaki kantong — terbaca bahan
lempar pembuta, bukan garam (kristal) / jamur (tudung)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import draw_v34 as V
import draw_v35 as W
from draw_v34 import ART, QC, C, mat

def i_abu():
    cv = W.item_canvas()
    kain = mat("#6a6258"); abu = mat("#b8b2a4"); arang = mat("#2c2a28")
    # badan kantong bervolume
    cv.poly([(24, 22), (40, 22), (48, 38), (46, 54), (18, 54), (16, 38)], kain[1])
    cv.poly([(24, 22), (31, 22), (28, 54), (18, 54), (16, 38)], kain[2])
    cv.poly([(40, 22), (48, 38), (46, 54), (38, 54)], kain[0])
    # leher + tali ikat
    cv.poly([(25, 22), (39, 22), (37, 15), (27, 15)], kain[0])
    cv.line((24, 23), (40, 23), 2.2, mat("#8a5a34")[1])
    cv.line((40, 23), (46, 30), 1.8, mat("#8a5a34")[1])
    # mulut terbuka: abu pucat di dalam
    cv.ellipse(32, 15, 9, 3.6, abu[2])
    cv.ellipse(32, 15, 6, 2.2, abu[1])
    for (x, y) in [(28, 13), (34, 12), (38, 14)]:
        cv.ellipse(x, y, 1.6, 1.2, abu[2])
    # jahitan tambalan
    for yy in range(32, 50, 5):
        cv.line((22, yy), (27, yy + 2), 1.4, C("#d8c9a5"))
    # abu tumpah + potongan arang + bara
    cv.ellipse(32, 55, 15, 3.6, abu[1])
    cv.ellipse(24, 54, 7, 2.4, abu[2])
    for (x, y, r) in [(18, 52, 3), (44, 52, 3.4), (38, 56, 2.4)]:
        cv.ellipse(x, y, r, r * 0.7, arang[1])
    for (x, y) in [(20, 50), (45, 49), (33, 57)]:
        cv.ellipse(x, y, 1.5, 1.2, C("#e08a3c"))
    # debu abu melayang
    for (x, y) in [(12, 18), (52, 14), (56, 28), (9, 32)]:
        cv.ellipse(x, y, 1.7, 1.7, abu[2])
    return cv

def main():
    os.makedirs(os.path.join(QC, "v46-after"), exist_ok=True)
    cv = i_abu(); W.tag(cv)
    img, _ = cv.finish()
    path = os.path.join(ART, "item_abu.png")
    img.save(path)
    V.save_piskel("item_abu", [img])
    import draw_v43
    print("item_abu", img.size, "px opak", draw_v43.grade43(path))
    out = Image.new("RGB", (4 * 150, 180), (26, 23, 33))
    d = ImageDraw.Draw(out)
    for i, name in enumerate(["item_abu", "item_garam", "item_jamur", "item_kain"]):
        im = Image.open(os.path.join(ART, name + ".png"))
        im.thumbnail((130, 140))
        out.paste(im, (i * 150 + 10, 26), im)
        d.text((i * 150 + 8, 8), name, fill=(240, 220, 170))
    out.save(os.path.join(QC, "v46-after", "item-abu-v46.png"))
    print("contact ok")

if __name__ == "__main__":
    main()
