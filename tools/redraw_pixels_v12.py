#!/usr/bin/env python3
"""Penjara Tudor v12: buat ulang pixel lebih jelas, ciri Tudor dipertahankan.

- floor_stone/wall_stone/props digambar ulang dari nol (bentuk terbaca:
  lempeng lantai, bata tembok, altar+lilin, tong, kasur, tulang, rantai,
  peti, obor).
- karakter dibersihkan: speckle noise dibuang (median+posterize), kontras
  dan warna dinaikkan, outline gelap + rim light amber, detail wajah /
  pakaian / senjata ditegaskan. Api bebas di tangan cultist battle diganti
  lilin (api hanya Pyromaniac Seq.7).
- palet tetap hitam/abu/sepia/lumut/krem/merah kusam, lentera amber.
- proyek .piskel diperbarui untuk semua sprite hasil.
"""
import base64
import io
import json
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "assets" / "art"
PISKEL = ROOT / "assets" / "piskel"
rng = random.Random(1207)

INK = (14, 12, 11, 255)
CREAM = (222, 208, 178, 255)
AMBER = (232, 154, 62, 255)
AMBER_LT = (255, 214, 140, 255)
BLOOD = (128, 32, 34, 255)
MOSS = (74, 96, 52, 255)


def save(name, im):
    im.save(ART / f"{name}.png")
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    layer = {"name": "Layer 1", "opacity": 1, "frameCount": 1,
             "chunks": [{"layout": [[0]], "base64PNG":
                         "data:image/png;base64," +
                         base64.b64encode(buf.getvalue()).decode()}]}
    proj = {"modelVersion": 2,
            "piskel": {"name": name, "description": "Penjara Tudor v12",
                       "fps": 12, "height": im.height, "width": im.width,
                       "layers": [json.dumps(layer)], "hiddenFrames": []}}
    PISKEL.mkdir(parents=True, exist_ok=True)
    (PISKEL / f"{name}.piskel").write_text(json.dumps(proj))
    print("redraw", name, im.size)


def load(name):
    return Image.open(ART / f"{name}.png").convert("RGBA")


# ---------- pembersih karakter ----------
def clean(im, outline=3, rim=0.45):
    a = im.split()[3].point(lambda v: 255 if v >= 40 else 0)
    rgb = Image.merge("RGB", im.split()[:3])
    rgb = rgb.filter(ImageFilter.MedianFilter(3))
    rgb = ImageOps.posterize(rgb, 5)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.16)
    rgb = ImageEnhance.Color(rgb).enhance(1.14)
    rgb = ImageEnhance.Brightness(rgb).enhance(1.05)
    out = rgb.convert("RGBA")
    out.putalpha(a)
    # outline gelap di belakang siluet
    if outline:
        dil = a.filter(ImageFilter.MaxFilter(outline))
        base = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sil = Image.new("RGBA", im.size, INK)
        base.paste(sil, (0, 0), dil)
        base.alpha_composite(out)
        out = base
    # rim light amber sisi kiri/atas (cahaya lentera)
    px = out.load()
    w, h = out.size
    src = out.copy().load()
    for y in range(h):
        for x in range(w):
            r, g, b, al = src[x, y]
            if al < 40 or (r, g, b) == INK[:3]:
                continue
            left_open = x == 0 or src[x - 1, y][3] < 40
            top_open = y == 0 or src[x, y - 1][3] < 40
            if left_open or top_open:
                s = rim if left_open else rim * 0.55
                px[x, y] = (int(r + (AMBER[0] - r) * s),
                            int(g + (AMBER[1] - g) * s),
                            int(b + (AMBER[2] - b) * s), al)
    return out


def bbox_frac(im, fx, fy):
    bb = im.getbbox() or (0, 0, im.width, im.height)
    return (bb[0] + fx * (bb[2] - bb[0]), bb[1] + fy * (bb[3] - bb[1]))


def dot(d, im, fx, fy, r, col):
    x, y = bbox_frac(im, fx, fy)
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)


def rect_frac(d, im, fx0, fy0, fx1, fy1, col):
    x0, y0 = bbox_frac(im, fx0, fy0)
    x1, y1 = bbox_frac(im, fx1, fy1)
    d.rectangle([x0, y0, x1, y1], fill=col)


def line_frac(d, im, fx0, fy0, fx1, fy1, col, w=3):
    x0, y0 = bbox_frac(im, fx0, fy0)
    x1, y1 = bbox_frac(im, fx1, fy1)
    d.line([x0, y0, x1, y1], fill=col, width=w)


def candle(d, cx, cy, s=1.0):
    """Lilin krem + nyala amber kecil: terbaca lilin, bukan sihir api."""
    d.ellipse([cx - 9 * s, cy - 26 * s, cx + 9 * s, cy - 2 * s],
              fill=(255, 190, 92, 90))
    d.polygon([(cx, cy - 24 * s), (cx - 5 * s, cy - 8 * s),
               (cx + 5 * s, cy - 8 * s)], fill=AMBER)
    d.polygon([(cx, cy - 17 * s), (cx - 2.5 * s, cy - 8 * s),
               (cx + 2.5 * s, cy - 8 * s)], fill=AMBER_LT)
    d.rectangle([cx - 5 * s, cy - 7 * s, cx + 5 * s, cy + 16 * s],
                fill=CREAM, outline=INK, width=max(1, int(2 * s)))
    d.rectangle([cx + 2 * s, cy - 7 * s, cx + 5 * s, cy + 16 * s],
                fill=(168, 154, 124, 255))


def character(name):
    im = clean(load(name), outline=5 if im_big(name) else 3)
    d = ImageDraw.Draw(im, "RGBA")
    big = im.height >= 300
    u = max(2, im.height // 110)  # ketebalan detail
    if name.startswith("hero"):
        # pita topi merah, syal, lentera amber di sisi
        if name == "hero_portrait":
            rect_frac(d, im, 0.34, 0.205, 0.66, 0.245, BLOOD)
            rect_frac(d, im, 0.40, 0.50, 0.60, 0.57, (150, 44, 40, 255))
        else:
            rect_frac(d, im, 0.30, 0.115, 0.72, 0.155, BLOOD)
            rect_frac(d, im, 0.38, 0.30, 0.62, 0.36, (150, 44, 40, 255))
        lx, ly = bbox_frac(im, 0.80, 0.58)
        d.rectangle([lx - 4 * u, ly - 5 * u, lx + 4 * u, ly + 5 * u],
                    fill=INK)
        d.rectangle([lx - 2.5 * u, ly - 3 * u, lx + 2.5 * u, ly + 3 * u],
                    fill=AMBER_LT)
        if name == "hero_portrait":
            dot(d, im, 0.44, 0.335, u * 1.1, INK)
            dot(d, im, 0.57, 0.335, u * 1.1, INK)
            line_frac(d, im, 0.45, 0.43, 0.56, 0.43, (70, 48, 38, 255), u)
            line_frac(d, im, 0.30, 0.72, 0.72, 0.92, (58, 40, 28, 255), u * 2)
        if name == "hero_battle":
            line_frac(d, im, 0.55, 0.42, 0.97, 0.38, (190, 196, 200, 255), u)
    elif name.startswith(("guard", "boss", "sipir")):
        # mata visor menyala + garis dada armor + kunci di sabuk
        dot(d, im, 0.43, 0.16, u * 1.3, (255, 92, 48, 255))
        dot(d, im, 0.58, 0.16, u * 1.3, (255, 92, 48, 255))
        line_frac(d, im, 0.50, 0.30, 0.50, 0.62, (40, 42, 48, 255), u)
        line_frac(d, im, 0.28, 0.44, 0.74, 0.44, (52, 55, 62, 255), u)
        kx, ky = bbox_frac(im, 0.50, 0.70)
        d.ellipse([kx - 2 * u, ky - 3 * u, kx + 2 * u, ky + u],
                  outline=AMBER, width=u)
        d.line([kx, ky + u, kx, ky + 5 * u], fill=AMBER, width=u)
        if name.startswith("boss"):
            rect_frac(d, im, 0.46, 0.0, 0.55, 0.07, BLOOD)
    elif name.startswith("cultist"):
        dot(d, im, 0.43, 0.20, u * 1.2, AMBER_LT)
        dot(d, im, 0.57, 0.20, u * 1.2, AMBER_LT)
        cx, cy = bbox_frac(im, 0.50, 0.42)
        d.polygon([(cx, cy - 5 * u), (cx + 4 * u, cy), (cx, cy + 5 * u),
                   (cx - 4 * u, cy)], outline=AMBER, width=u)
        dot(d, im, 0.50, 0.42, u, AMBER)
        if name == "cultist_battle":
            # hapus api bebas lama di tangan kanan -> lilin
            fx0, fy0 = bbox_frac(im, 0.62, 0.06)
            fx1, fy1 = bbox_frac(im, 1.0, 0.46)
            d.rectangle([fx0, fy0, fx1, fy1], fill=(0, 0, 0, 0))
            hx, hy = bbox_frac(im, 0.76, 0.42)
            candle(d, hx, hy, s=3.0)
    elif name.startswith("prisoner"):
        dot(d, im, 0.45, 0.14, u, INK)
        dot(d, im, 0.56, 0.14, u, INK)
        line_frac(d, im, 0.50, 0.30, 0.50, 0.58, (120, 88, 66, 255), u)
        rect_frac(d, im, 0.36, 0.62, 0.64, 0.72, (92, 76, 54, 255))
    elif name.startswith("sela") and "wraith" not in name:
        dot(d, im, 0.45, 0.20, u, INK)
        dot(d, im, 0.56, 0.20, u, INK)
        rect_frac(d, im, 0.38, 0.34, 0.63, 0.44, (150, 96, 74, 255))
        line_frac(d, im, 0.30, 0.66, 0.72, 0.66, (52, 40, 30, 255), u)
    elif "wraith" in name and name.startswith("sela"):
        dot(d, im, 0.45, 0.22, u * 1.2, INK)
        dot(d, im, 0.56, 0.22, u * 1.2, INK)
        dot(d, im, 0.50, 0.30, u, INK)
    elif name.startswith("wraith"):
        dot(d, im, 0.45, 0.20, u * 1.2, (255, 92, 48, 255))
        dot(d, im, 0.56, 0.20, u * 1.2, (255, 92, 48, 255))
        cx, cy = bbox_frac(im, 0.50, 0.50)
        d.polygon([(cx, cy - 6 * u), (cx + 5 * u, cy), (cx, cy + 6 * u),
                   (cx - 5 * u, cy)], outline=AMBER, width=u)
    elif name.startswith("dog"):
        dot(d, im, 0.16, 0.34, u * 1.4, (255, 92, 48, 255))
        for i in range(4):  # gigi
            tx, ty = bbox_frac(im, 0.06 + i * 0.035, 0.52)
            d.polygon([(tx, ty), (tx + u * 1.6, ty), (tx + u * 0.8, ty + u * 3)],
                      fill=CREAM)
        for i in range(3):  # rusuk
            line_frac(d, im, 0.52 + i * 0.09, 0.34, 0.50 + i * 0.09, 0.62,
                      (206, 192, 164, 255), u)
    return im


def im_big(name):
    return load(name).height >= 300


# ---------- lantai & tembok digambar ulang ----------
def shade(base, f):
    return tuple(min(255, int(c * f)) for c in base[:3]) + (255,)


def floor_stone():
    im = Image.new("RGBA", (256, 256), (30, 28, 25, 255))
    d = ImageDraw.Draw(im)
    # 2x2 lempeng besar, bevel terang atas-kiri, bayangan bawah-kanan
    for sy in range(2):
        for sx in range(2):
            x, y = sx * 128, sy * 128
            tone = 0.92 + 0.10 * ((sx + sy * 2) % 3) / 2
            d.rectangle([x, y, x + 127, y + 127],
                        fill=shade((60, 57, 50), tone))
            d.rectangle([x, y, x + 127, y + 5], fill=shade((98, 92, 78), tone))
            d.rectangle([x, y, x + 5, y + 127], fill=shade((104, 98, 84), tone))
            d.rectangle([x, y + 120, x + 127, y + 127], fill=(26, 24, 21, 255))
            d.rectangle([x + 120, y, x + 127, y + 127], fill=(32, 30, 26, 255))
            # retak + lumut + kerikil secukupnya, tidak noise
            cx, cy = x + 34 + (sx * 37 + sy * 19) % 50, y + 40 + (sx * 23) % 40
            d.line([cx, cy, cx + 22, cy + 14, cx + 40, cy + 10],
                   fill=(34, 32, 28, 255), width=3)
            d.line([cx + 22, cy + 14, cx + 30, cy + 34],
                   fill=(34, 32, 28, 255), width=2)
            for i in range(5):
                mx = x + 14 + (i * 53 + sx * 29 + sy * 11) % 100
                my = y + 16 + (i * 41 + sy * 31) % 96
                d.rectangle([mx, my, mx + 9, my + 5], fill=MOSS)
            for i in range(6):
                px_ = x + 12 + rng.randrange(104)
                py_ = y + 12 + rng.randrange(104)
                d.rectangle([px_, py_, px_ + 4, py_ + 3],
                            fill=shade((96, 90, 78), tone))
    return im


def wall_stone():
    im = Image.new("RGBA", (256, 256), (24, 22, 20, 255))
    d = ImageDraw.Draw(im)
    bh, bw = 32, 64
    for row in range(8):
        y = row * bh
        off = -bw // 2 if row % 2 else 0
        for col in range(-1, 5):
            x = off + col * bw
            tone = 0.88 + 0.16 * ((row * 3 + col) % 4) / 3
            d.rectangle([x + 2, y + 2, x + bw - 3, y + bh - 3],
                        fill=shade((84, 77, 66), tone))
            d.rectangle([x + 2, y + 2, x + bw - 3, y + 6],
                        fill=shade((120, 111, 92), tone))
            d.rectangle([x + 2, y + bh - 8, x + bw - 3, y + bh - 3],
                        fill=shade((58, 52, 44), tone))
            d.rectangle([x + 2, y + 2, x + 6, y + bh - 3],
                        fill=shade((122, 114, 96), tone))
            if (row + col) % 5 == 0:
                d.rectangle([x + 12, y + 18, x + 24, y + 23], fill=MOSS)
            if (row * 2 + col) % 7 == 0:
                d.line([x + 40, y + 6, x + 34, y + 18, x + 42, y + 28],
                       fill=(36, 33, 29, 255), width=2)
    return im


# ---------- props digambar ulang ----------
def canvas():
    return Image.new("RGBA", (96, 96), (0, 0, 0, 0))


def prop_altar():
    im = canvas(); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([10, 34, 86, 44], fill=(104, 98, 86, 255), outline=INK, width=3)
    d.rectangle([16, 44, 80, 88], fill=(72, 67, 58, 255), outline=INK, width=3)
    d.rectangle([16, 44, 80, 52], fill=(92, 86, 72, 255))
    # kain merah + berlian amber di muka altar
    d.polygon([(34, 52), (62, 52), (58, 84), (38, 84)], fill=BLOOD)
    d.polygon([(48, 60), (55, 68), (48, 76), (41, 68)], outline=AMBER, width=3)
    for cx in (24, 48, 72):
        candle(d, cx, 30, s=0.85)
    return im


def prop_barrel():
    im = canvas(); d = ImageDraw.Draw(im, "RGBA")
    d.ellipse([22, 8, 74, 26], fill=(122, 92, 58, 255), outline=INK, width=3)
    d.rectangle([20, 17, 76, 84], fill=(104, 76, 46, 255))
    d.ellipse([20, 72, 76, 90], fill=(84, 60, 36, 255), outline=INK, width=3)
    for x in (32, 44, 56, 68):  # papan tong
        d.line([x, 18, x - 2, 82], fill=(66, 46, 28, 255), width=3)
    for y in (30, 58):  # gelang besi
        d.rectangle([19, y, 77, y + 7], fill=(52, 54, 60, 255), outline=INK, width=2)
        d.rectangle([19, y, 77, y + 2], fill=(120, 126, 134, 255))
    d.line([24, 20, 24, 80], fill=(150, 112, 70, 255), width=4)
    return im


def prop_crate():
    im = canvas(); d = ImageDraw.Draw(im, "RGBA")
    d.polygon([(18, 30), (34, 16), (86, 16), (70, 30)], fill=(128, 98, 60, 255),
              outline=INK, width=3)
    d.polygon([(70, 30), (86, 16), (86, 68), (70, 82)], fill=(92, 68, 40, 255),
              outline=INK, width=3)
    d.rectangle([18, 30, 70, 82], fill=(112, 84, 50, 255), outline=INK, width=3)
    for y in (43, 56, 69):
        d.line([19, y, 69, y], fill=(70, 50, 30, 255), width=3)
    d.line([20, 32, 68, 80], fill=(84, 60, 34, 255), width=6)
    d.line([68, 32, 20, 80], fill=(84, 60, 34, 255), width=6)
    d.rectangle([18, 30, 70, 36], fill=(140, 108, 66, 255))
    return im


def prop_bed():
    im = canvas(); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([4, 16, 13, 86], fill=(70, 50, 32, 255), outline=INK, width=2)
    d.rectangle([83, 28, 92, 86], fill=(70, 50, 32, 255), outline=INK, width=2)
    d.rectangle([9, 50, 90, 68], fill=(196, 186, 162, 255), outline=INK, width=3)
    d.rectangle([13, 36, 40, 54], fill=(226, 216, 192, 255), outline=INK, width=3)
    # selimut merah kusam menutup separuh kasur
    d.rectangle([42, 48, 90, 78], fill=(110, 44, 42, 255), outline=INK, width=3)
    d.rectangle([42, 48, 90, 55], fill=(138, 58, 54, 255))
    d.line([56, 55, 56, 76], fill=(80, 30, 30, 255), width=3)
    d.line([72, 55, 72, 76], fill=(80, 30, 30, 255), width=3)
    d.rectangle([11, 68, 88, 80], fill=(84, 60, 38, 255), outline=INK, width=2)
    return im


def prop_bones():
    im = canvas(); d = ImageDraw.Draw(im, "RGBA")
    bone = (214, 200, 170, 255)
    # tengkorak
    d.ellipse([30, 12, 66, 52], fill=bone, outline=INK, width=3)
    d.rectangle([38, 46, 58, 60], fill=bone, outline=INK, width=3)
    d.ellipse([38, 28, 46, 40], fill=INK)
    d.ellipse([51, 28, 59, 40], fill=INK)
    d.polygon([(48, 40), (44, 48), (52, 48)], fill=INK)
    for x in (42, 47, 52):
        d.line([x, 52, x, 59], fill=INK, width=2)
    d.line([56, 16, 52, 26, 58, 34], fill=(90, 80, 64, 255), width=2)
    # rusuk + tulang panjang menyilang
    for i in range(3):
        d.arc([24 + i * 6, 58 + i * 4, 72 - i * 6, 92], 200, 340,
              fill=bone, width=4)
    d.line([14, 86, 44, 66], fill=bone, width=7)
    d.ellipse([8, 80, 20, 92], fill=bone, outline=INK, width=2)
    d.line([82, 86, 54, 66], fill=bone, width=7)
    d.ellipse([76, 80, 88, 92], fill=bone, outline=INK, width=2)
    return im


def prop_chains():
    im = canvas(); d = ImageDraw.Draw(im, "RGBA")
    for sx, ln in ((24, 78), (48, 92), (72, 66)):
        d.rectangle([sx - 5, 2, sx + 5, 10], fill=(52, 54, 60, 255),
                    outline=INK, width=2)
        y = 8
        flip = False
        while y < ln:
            box = [sx - 7, y, sx + 7, y + 16] if flip else [sx - 5, y, sx + 5, y + 16]
            d.ellipse(box, outline=(158, 164, 172, 255), width=4)
            d.ellipse(box, outline=INK, width=1)
            y += 12
            flip = not flip
        # kait di ujung
        d.arc([sx - 8, ln, sx + 8, ln + 16], 300, 140,
              fill=(158, 164, 172, 255), width=4)
    return im


def prop_torch():
    im = canvas(); d = ImageDraw.Draw(im, "RGBA")
    # nyala berlapis: merah -> amber -> krem
    d.polygon([(48, 2), (34, 34), (40, 52), (56, 52), (62, 34)],
              fill=(168, 62, 30, 255))
    d.polygon([(48, 14), (39, 36), (43, 50), (53, 50), (57, 36)], fill=AMBER)
    d.polygon([(48, 26), (43, 40), (46, 50), (50, 50), (53, 40)], fill=AMBER_LT)
    for x, y in ((30, 18), (66, 12), (60, 30), (36, 6)):
        d.rectangle([x, y, x + 4, y + 4], fill=AMBER)
    # mangkuk besi + gagang kayu + braket dinding
    d.polygon([(34, 52), (62, 52), (56, 64), (40, 64)], fill=(52, 54, 60, 255),
              outline=INK, width=2)
    d.rectangle([44, 64, 52, 92], fill=(92, 64, 38, 255), outline=INK, width=2)
    d.line([48, 78, 24, 90], fill=(52, 54, 60, 255), width=5)
    return im


CHARACTERS = ["hero_explore", "hero_battle", "hero_portrait",
              "guard_explore", "guard_battle", "boss_battle",
              "cultist_explore", "cultist_battle",
              "prisoner_explore", "prisoner_battle",
              "sela_explore", "sela_battle",
              "sela_wraith_explore", "sela_wraith_battle",
              "sipir_explore", "sipir_battle",
              "wraith_explore", "wraith_battle",
              "dog_explore", "dog_battle"]


def main():
    save("floor_stone", floor_stone())
    save("wall_stone", wall_stone())
    save("altar", prop_altar())
    save("barrel", prop_barrel())
    save("crate", prop_crate())
    save("bed", prop_bed())
    save("bones", prop_bones())
    save("chains", prop_chains())
    save("torch", prop_torch())
    for name in CHARACTERS:
        save(name, character(name))


if __name__ == "__main__":
    main()
