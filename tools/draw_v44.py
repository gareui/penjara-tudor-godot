#!/usr/bin/env python3
"""v44 (siklus 11): model item Jamur Tudor + rumpun jamur dunia.

Bahasa item v35 (kanvas 64 skala 2, volume 3 nilai, outline+rim Canvas
v34, tag belah ketupat Tudor) lalu grade v43 satu file ini saja agar
sebahasa roster tergrade. Jamur: tudung krem berbercak cokelat, insang
gelap, batang pucat bengkok, spora hijau pucat melayang — terbaca
makanan berisiko, bukan roti/daun.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import draw_v34 as V
import draw_v35 as W
from draw_v34 import ART, QC, C, mat

def i_jamur():
    cv = W.item_canvas()
    stem = mat("#d8c9a5"); cap = mat("#a8763e"); gill = mat("#5c4630")
    # batang bengkok + akar tanah
    cv.poly([(27, 34), (36, 34), (38, 52), (25, 52)], stem[1])
    cv.poly([(27, 34), (31, 34), (30, 52), (25, 52)], stem[2])
    cv.poly([(36, 34), (38, 52), (34, 52), (33, 36)], stem[0])
    cv.ellipse(32, 53, 13, 4, mat("#4a3a28")[1])
    # insang gelap bawah tudung
    cv.poly([(12, 34), (52, 34), (46, 40), (18, 40)], gill[1])
    for xx in range(18, 48, 5):
        cv.line((xx, 35), (xx - 2, 39), 1.6, gill[0])
    # tudung besar bervolume
    cv.poly([(10, 34), (16, 18), (30, 11), (44, 15), (54, 34)], cap[1])
    cv.poly([(10, 34), (16, 18), (30, 11), (31, 34)], cap[2])
    cv.poly([(44, 15), (54, 34), (42, 34)], cap[0])
    # bercak krem khas (penanda aman bila tahu)
    for (x, y, r) in [(24, 20, 4), (38, 17, 3), (32, 26, 3), (46, 26, 2.4), (18, 28, 2.4)]:
        cv.ellipse(x, y, r, r * 0.7, C("#e8e2d2"))
    # jamur kecil pendamping
    cv.poly([(44, 44), (50, 44), (51, 53), (43, 53)], stem[1])
    cv.poly([(40, 44), (44, 36), (52, 36), (55, 44)], mat("#7a9a5a")[1])
    cv.ellipse(47, 39, 2.2, 1.6, C("#e8e2d2"))
    # spora hijau pucat
    for (x, y) in [(14, 14), (50, 10), (56, 22), (8, 24)]:
        cv.ellipse(x, y, 1.8, 1.8, C("#a8c48a"))
    return cv

def main():
    os.makedirs(os.path.join(QC, "v44-after"), exist_ok=True)
    cv = i_jamur(); W.tag(cv)
    img, _ = cv.finish()
    path = os.path.join(ART, "item_jamur.png")
    img.save(path)
    V.save_piskel("item_jamur", [img])
    # grade v43 hanya file baru ini (satu bahasa, alpha utuh)
    import draw_v43
    print("item_jamur", img.size, "px opak", draw_v43.grade43(path))
    # contact: jamur vs roti/daun/garam (uji beda siluet)
    out = Image.new("RGB", (4 * 150, 180), (26, 23, 33))
    d = ImageDraw.Draw(out)
    for i, name in enumerate(["item_jamur", "item_roti", "item_daun", "item_garam"]):
        im = Image.open(os.path.join(ART, name + ".png"))
        im.thumbnail((130, 140))
        out.paste(im, (i * 150 + 10, 26), im)
        d.text((i * 150 + 8, 8), name, fill=(240, 220, 170))
    out.save(os.path.join(QC, "v44-after", "item-jamur-v44.png"))
    print("contact ok")

if __name__ == "__main__":
    main()
