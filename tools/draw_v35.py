#!/usr/bin/env python3
"""Penjara Tudor v35: lingkungan/props/item/ikon menyusul bahasa karakter v34.

Audit v34: lantai tekstur mean RGB ~40 lalu ditint LUT gelap lagi = eksplorasi
nyaris hitam; lantai & tembok pola bata sama; props/item gaya lama kecil
tanpa volume; NPC Bram/petugas/garam/tahanan2/pemuja memakai sheet aktor
terdekat; portrait satu ekspresi.

v35 (dimensi file TIDAK berubah, save aman):
- floor_stone 256: lempeng besar 2x2 berbevel (atas terang, bawah gelap),
  nilai tengah terang agar tint LUT yang bekerja, retak/lumut jarang.
- wall_stone 256: balok ashlar besar baris berselang, bevel + bayang bawah,
  lebih dingin/gelap dari lantai -> karakter & lantai terbaca di depannya.
- props 96/128 + item 128: siluet besar bervolume 3 nilai (bidang atas
  terang, muka tengah, sisi gelap), outline bakar + rim amber kiri (Canvas
  v34), bayangan kontak, penanda fungsi jelas (timbangan meja sita, segel,
  jeruji jendela, ember sumur, gigi kunci patah, segel dokumen...).
- sheet eksplorasi NPC khusus: bram/petugas/garam/tahanan2/pemuja
  (konfigurasi aktor sendiri di atas painter v34, bukan tint sheet lain).
- portrait ekspresi waspada/lelah untuk hero/sela/bram/petugas/tahanan2/
  pemuja/garam: alis+mulut digambar ulang parameter portrait v34 +
  kelopak/bawah mata lelah; tengkorak/kostum/arah cahaya tetap.
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import draw_v34 as V
from draw_v34 import C, mat, shade, Canvas, ART, QC, PISKEL

def h2(x, y, seed=0):
    return ((x * 374761393 + y * 668265263 + seed * 974634211) >> 13) & 1023

def speckle(d, box, n, colors, seed, s=2, rmax=3):
    x0, y0, x1, y1 = box
    for i in range(n):
        x = x0 + h2(i, seed) % max(1, x1 - x0)
        y = y0 + h2(seed, i) % max(1, y1 - y0)
        r = 1 + h2(i, i + seed) % rmax
        d.rectangle([x, y, x + r * s, y + r], fill=colors[i % len(colors)])

# ---------------- lantai & tembok (256, ditint LUT runtime) ----------------
def floor_stone():
    im = Image.new("RGBA", (256, 256), C("#8a7c66"))
    d = ImageDraw.Draw(im)
    # lempeng 2x2, tiap lempeng nilai sendiri + bevel 4 sisi
    tones = ["#97876d", "#8d7d64", "#84745e", "#9c8c70"]
    for ty in range(2):
        for tx in range(2):
            x, y = tx * 128, ty * 128
            base = C(tones[ty * 2 + tx])
            d.rectangle([x, y, x + 127, y + 127], fill=base)
            d.rectangle([x, y, x + 127, y + 7], fill=shade(base, 1.18))       # bibir atas terang
            d.rectangle([x, y + 118, x + 127, y + 127], fill=shade(base, 0.62))  # bayang bawah
            d.rectangle([x, y, x + 6, y + 127], fill=shade(base, 1.10))
            d.rectangle([x + 120, y, x + 127, y + 127], fill=shade(base, 0.72))
            # bidang aus tengah (jalur kaki) lebih pucat, bukan noise
            d.ellipse([x + 26, y + 34, x + 102, y + 96], fill=shade(base, 1.03))
            speckle(d, (x + 10, y + 12, x + 116, y + 112), 26,
                    [shade(base, 0.86), shade(base, 1.12)], tx * 7 + ty * 13)
    # sambungan lempeng gelap tegas (grid terbaca, bukan bata kecil)
    d.rectangle([0, 124, 255, 131], fill=C("#3d352a"))
    d.rectangle([124, 0, 131, 255], fill=C("#3d352a"))
    d.rectangle([0, 0, 255, 3], fill=C("#463d30"))
    d.rectangle([0, 0, 3, 255], fill=C("#463d30"))
    # retak jarang + lumut di sambungan saja
    for (x, y, seed) in [(30, 40, 1), (170, 150, 2), (60, 190, 3)]:
        pts = [(x + i * 11, y + (h2(i, seed) % 17) - 8) for i in range(5)]
        d.line(pts, fill=C("#4a4033"), width=3)
    for i in range(14):
        x = h2(i, 41) % 240; y = 118 + h2(41, i) % 22
        d.rectangle([x, y, x + 9, y + 4], fill=C("#5c6b42"))
    return im

def wall_stone():
    im = Image.new("RGBA", (256, 256), C("#6e6a63"))
    d = ImageDraw.Draw(im)
    # balok ashlar: 4 baris x 2 balok berselang, lebih dingin dari lantai
    tones = ["#7b766c", "#716c62", "#7f7a6e", "#68635a"]
    for row in range(4):
        y = row * 64
        off = -64 if row % 2 else 0
        for bx in range(3):
            x = off + bx * 128
            base = C(tones[(row + bx) % 4])
            d.rectangle([x, y, x + 127, y + 63], fill=base)
            d.rectangle([x, y, x + 127, y + 6], fill=shade(base, 1.16))
            d.rectangle([x, y + 54, x + 127, y + 63], fill=shade(base, 0.58))
            d.rectangle([x, y, x + 5, y + 63], fill=shade(base, 1.08))
            d.rectangle([x + 121, y, x + 127, y + 63], fill=shade(base, 0.70))
            speckle(d, (max(4, x + 8), y + 9, min(248, x + 118), y + 52), 18,
                    [shade(base, 0.85), shade(base, 1.10)], row * 11 + bx * 5)
    for row in range(5):
        d.rectangle([0, row * 64 - 3, 255, row * 64 + 2], fill=C("#35322c"))
    for row in range(4):
        off = -64 if row % 2 else 0
        for bx in range(3):
            x = off + bx * 128
            d.rectangle([x - 3, row * 64, x + 2, row * 64 + 63], fill=C("#3a372f"))
    # lumut lembap menumpuk di kaki baris + retak satu
    for i in range(20):
        x = h2(i, 77) % 244; y = 226 + h2(77, i) % 26
        d.rectangle([x, y, x + 10, y + 5], fill=C("#4e5c3c"))
    pts = [(188 + (h2(i, 9) % 13) - 6, 20 + i * 22) for i in range(6)]
    d.line(pts, fill=C("#2e2b26"), width=3)
    return im

# ---------------- props bervolume (kanvas logis 48, skala 2 = 96px) ----------------
def prop_canvas(w=48, h=48):
    return Canvas(w, h, 2)

def contact(cv, cx, cy, rx):
    cv.ellipse(cx, cy, rx, rx * 0.22, (10, 8, 12, 150))

def box3(cv, x, y, w, h, material, top=5):
    """Kotak bervolume: bidang atas terang miring, muka tengah, sisi gelap."""
    cv.poly([(x, y), (x + top, y - top), (x + w, y - top), (x + w - top, y)],
            material[2])                                     # atas
    cv.rect(x, y, w - top, h, material[1])                   # muka
    cv.poly([(x + w - top, y), (x + w, y - top), (x + w, y - top + h),
             (x + w - top, y + h)], material[0])             # sisi kanan gelap
    cv.rect(x, y + h - 3, w - top, 3, material[0])           # bayang kaki

WOOD = mat("#7a5a38"); WOOD_D = mat("#5c4630"); STONE = mat("#8a8478")
IRON = mat("#6d7278"); BRASS = mat("#b08d3e"); CLOTH = mat("#8d7c5c")
BONE = mat("#d8c9a5"); RED = mat("#8f2f24"); MOSS = mat("#5c6b42")

def p_barrel():
    cv = prop_canvas(); contact(cv, 24, 44, 15)
    cv.poly([(11, 12), (37, 12), (40, 26), (37, 43), (11, 43), (8, 26)], WOOD[1])
    cv.poly([(11, 12), (20, 12), (18, 43), (11, 43), (8, 26)], WOOD[2])
    cv.poly([(31, 12), (37, 12), (40, 26), (37, 43), (31, 43)], WOOD[0])
    cv.ellipse(24, 12, 13, 4.5, WOOD[2]); cv.ellipse(24, 12, 9, 3, WOOD_D[1])
    for yy in (19, 34):
        cv.poly([(9, yy), (39, yy), (39.6, yy + 3.4), (8.4, yy + 3.4)], IRON[0])
        cv.rect(10, yy, 8, 1.6, IRON[2])
    for xx in (17, 24, 31):
        cv.line((xx, 14), (xx - 1, 42), 1.4, WOOD_D[0])
    return cv.finish()

def p_crate():
    cv = prop_canvas(); contact(cv, 24, 44, 17)
    box3(cv, 7, 16, 34, 27, WOOD, top=6)
    for yy in (23, 31):
        cv.rect(7, yy, 28, 1.8, WOOD_D[0])
    cv.line((9, 18), (33, 41), 3.4, WOOD_D[1]); cv.line((33, 18), (9, 41), 3.4, WOOD_D[1])
    cv.rect(7, 16, 28, 3, WOOD_D[2]); cv.rect(7, 40, 28, 3, WOOD_D[0])
    cv.rect(18, 25, 6, 5, BRASS[1]); cv.ellipse(21, 27.5, 1.6, 1.6, IRON[0])
    return cv.finish()

def p_bed():
    cv = prop_canvas(); contact(cv, 24, 43, 20)
    box3(cv, 4, 27, 40, 13, WOOD_D, top=5)                    # rangka
    cv.poly([(4, 27), (9, 22), (44, 22), (39, 27)], CLOTH[2])  # kasur atas
    cv.rect(4, 27, 35, 6, CLOTH[1]); cv.rect(4, 31, 35, 2.4, CLOTH[0])
    cv.poly([(7, 22), (19, 22), (17, 27), (6, 27)], BONE[1])   # bantal
    cv.poly([(24, 22), (40, 22), (36, 33), (22, 33)], RED[0])  # selimut
    cv.poly([(24, 22), (31, 22), (29, 33), (22, 33)], RED[1])
    cv.rect(5, 14, 4, 20, WOOD_D[1]); cv.rect(5, 14, 4, 3, WOOD[2])  # sandaran
    cv.line((7, 17), (7, 32), 1.6, WOOD_D[0])
    return cv.finish()

def p_altar():
    cv = prop_canvas(); contact(cv, 24, 45, 18)
    box3(cv, 8, 24, 32, 20, STONE, top=6)
    cv.rect(11, 29, 26, 12, shade(STONE[1], 0.8))
    cv.poly([(24, 30), (29, 35), (24, 40), (19, 35)], RED[1])  # emblem belah ketupat
    cv.poly([(24, 32.4), (26.8, 35), (24, 37.6), (21.2, 35)], BRASS[2])
    for xx in (13, 24, 35):                                    # lilin
        cv.rect(xx - 1.8, 13, 3.6, 8, BONE[1]); cv.rect(xx - 1.8, 13, 1.4, 8, BONE[2])
        cv.poly([(xx, 6), (xx + 2.2, 11), (xx, 13), (xx - 2.2, 11)], C("#f0b45e"))
        cv.ellipse(xx, 10.6, 1.1, 1.8, C("#ffd38a"))
    cv.rect(17, 19, 14, 3, RED[0])                             # kain altar
    return cv.finish()

def p_bones():
    cv = prop_canvas(); contact(cv, 24, 42, 17)
    cv.ellipse(17, 30, 8.5, 7.5, BONE[1])                      # tengkorak
    cv.poly([(11, 26), (17, 22), (17, 37), (12, 36)], BONE[2])
    cv.ellipse(14.5, 30, 2.4, 2.8, C("#17131e")); cv.ellipse(20.5, 30, 2.4, 2.8, C("#17131e"))
    cv.poly([(17.5, 32), (19, 35), (16, 35)], C("#17131e"))
    cv.rect(13, 36, 9, 3.4, BONE[0])
    for xx in (15, 18, 21):
        cv.line((xx, 36), (xx, 39.4), 1.1, C("#4a4033"))
    for (x1, y1, x2, y2) in [(26, 38, 40, 33), (27, 41, 39, 40), (30, 35, 41, 39)]:
        cv.line((x1, y1), (x2, y2), 3.4, BONE[1])
        cv.ellipse(x1, y1, 2.6, 2.6, BONE[2]); cv.ellipse(x2, y2, 2.6, 2.6, BONE[0])
    for i in range(3):                                         # rusuk
        cv.line((28 + i * 4, 30), (31 + i * 4, 38), 1.8, BONE[0])
    return cv.finish()

def p_chains():
    cv = prop_canvas()
    cv.rect(6, 2, 36, 4, IRON[0]); cv.rect(6, 2, 36, 1.6, IRON[2])
    for xx in (13, 24, 35):
        for i in range(7):
            yy = 8 + i * 5.2
            cv.ellipse(xx + (1.6 if i % 2 else -1.6), yy, 3.4, 4.2, IRON[1])
            cv.ellipse(xx + (1.6 if i % 2 else -1.6), yy, 1.7, 2.4, C("#141118"))
            cv.ellipse(xx - 1.6 + (1.6 if i % 2 else -1.6), yy - 2, 1.0, 1.4, IRON[2])
    cv.poly([(19, 43), (29, 43), (27, 47), (21, 47)], IRON[0])  # belenggu bawah
    cv.ellipse(24, 45, 2.2, 1.8, C("#141118"))
    return cv.finish()

def p_torch():
    cv = prop_canvas()
    cv.poly([(20, 46), (28, 46), (26, 24), (22, 24)], WOOD_D[1])  # gagang
    cv.poly([(20, 46), (23, 46), (23, 24), (22, 24)], WOOD[1])
    cv.rect(19, 21, 10, 4.4, IRON[0]); cv.rect(19, 21, 4, 1.8, IRON[2])
    cv.poly([(24, 2), (31, 12), (28, 21), (20, 21), (17, 12)], C("#ce8136"))
    cv.poly([(24, 6), (28.5, 13), (26, 20), (21, 20), (19.5, 13)], C("#f0b45e"))
    cv.ellipse(24, 15, 2.6, 4.2, C("#ffd38a"))
    for (x, y) in [(15, 8), (33, 6), (30, 16)]:
        cv.rect(x, y, 1.8, 1.8, C("#f0b45e"))
    return cv.finish()

def p_meja():
    cv = prop_canvas(); contact(cv, 24, 45, 20)
    for xx in (8, 36):
        cv.rect(xx, 28, 4.4, 16, WOOD_D[1]); cv.rect(xx, 28, 1.8, 16, WOOD[1])
    box3(cv, 4, 20, 40, 9, WOOD, top=6)                        # daun meja
    cv.rect(6, 32, 32, 3, WOOD_D[0])                           # laci
    cv.ellipse(22, 33.5, 2.2, 1.6, BRASS[2])
    # timbangan bersegel: tiang + palang + dua piring
    cv.rect(22.6, 6, 2.8, 13, BRASS[1]); cv.ellipse(24, 5.4, 2.4, 2.4, BRASS[2])
    cv.line((11, 8), (37, 8), 2.2, BRASS[1])
    for xx in (11, 37):
        cv.line((xx, 8), (xx - 4, 15), 1.2, IRON[1]); cv.line((xx, 8), (xx + 4, 15), 1.2, IRON[1])
        cv.poly([(xx - 5.5, 15), (xx + 5.5, 15), (xx + 3, 18.4), (xx - 3, 18.4)], BRASS[0])
        cv.rect(xx - 5.5, 15, 11, 1.6, BRASS[2])
    cv.ellipse(11, 13.6, 3.4, 2.2, RED[1])                     # segel di piring kiri
    cv.rect(31, 15.5, 7, 4.6, BONE[1]); cv.ellipse(34.5, 17.8, 1.8, 1.8, RED[1])  # berkas
    return cv.finish()

def p_lemari():
    cv = prop_canvas(); contact(cv, 24, 45, 16)
    box3(cv, 10, 8, 28, 36, WOOD_D, top=5)
    cv.rect(12, 11, 10, 30, WOOD[1]); cv.rect(24, 11, 9, 30, WOOD[0])  # dua pintu
    for yy in (18, 27):
        cv.rect(12, yy, 21, 1.8, WOOD_D[0])
    cv.ellipse(21, 25, 1.8, 1.8, BRASS[2]); cv.ellipse(25, 25, 1.8, 1.8, BRASS[1])
    cv.rect(13, 13, 8, 4, BONE[1]); cv.rect(25, 13, 7, 4, CLOTH[1])    # label arsip
    cv.line((14, 15), (19, 15), 1.2, WOOD_D[0])
    cv.poly([(10, 44), (38, 44), (36, 47), (12, 47)], WOOD_D[0])      # kaki miring
    return cv.finish()

def p_rak():
    cv = prop_canvas(); contact(cv, 24, 45, 17)
    cv.rect(7, 6, 3.4, 38, WOOD_D[1]); cv.rect(37, 6, 3.4, 38, WOOD_D[0])
    for yy in (8, 20, 32, 42):
        cv.rect(7, yy, 33.4, 3, WOOD[1]); cv.rect(7, yy, 33.4, 1.3, WOOD[2])
    books = [RED, mat("#40305c"), mat("#44584c"), CLOTH, mat("#333f55"), RED]
    for shelf, yy in enumerate((20, 32, 42)):
        x = 11.5
        for i in range(6):
            m = books[(i + shelf * 2) % len(books)]
            hgt = 9 + (h2(i, shelf) % 3)
            cv.rect(x, yy - hgt, 3.6, hgt, m[1]); cv.rect(x, yy - hgt, 1.4, hgt, m[2])
            x += 4.6
    cv.rect(30, 12, 7, 6, BONE[1]); cv.ellipse(33.5, 15, 1.7, 1.7, RED[1])
    return cv.finish()

def p_jendela():
    cv = prop_canvas()
    cv.rect(9, 3, 30, 42, STONE[0]); cv.rect(11, 5, 26, 38, C("#1c2733"))
    cv.poly([(11, 5), (24, 5), (17, 43), (11, 43)], C("#33465a"))  # cahaya malam
    cv.ellipse(29, 13, 3.4, 3.4, BONE[2])                          # bulan
    for xx in (16, 22, 28, 34):
        cv.rect(xx, 4, 2.6, 40, IRON[1]); cv.rect(xx, 4, 1.1, 40, IRON[2])
    for yy in (15, 28):
        cv.rect(10, yy, 28, 2.6, IRON[0])
    cv.rect(7, 43, 34, 4, STONE[1]); cv.rect(7, 43, 34, 1.6, STONE[2])  # ambang
    for i in range(5):
        cv.rect(10 + i * 6, 45.6, 4, 1.6, MOSS[1])
    return cv.finish()

def p_sumur():
    cv = Canvas(64, 64, 2); contact(cv, 32, 58, 24)
    cv.poly([(12, 34), (52, 34), (48, 56), (16, 56)], STONE[1])   # badan sumur
    cv.poly([(12, 34), (24, 34), (22, 56), (16, 56)], STONE[2])
    cv.poly([(42, 34), (52, 34), (48, 56), (42, 56)], STONE[0])
    cv.ellipse(32, 34, 20, 7, STONE[2]); cv.ellipse(32, 34, 15.5, 5, C("#0d141c"))
    cv.ellipse(28, 33, 7, 2, C("#2c4256"))                          # pantulan air
    for yy in (42, 50):
        cv.line((14, yy), (50, yy), 1.8, shade(STONE[1], 0.6))
    for xx in (14, 46):                                             # tiang + atap
        cv.rect(xx, 12, 4, 24, WOOD_D[1]); cv.rect(xx, 12, 1.8, 24, WOOD[1])
    cv.poly([(8, 14), (32, 4), (56, 14), (50, 16), (32, 8), (14, 16)], RED[0])
    cv.poly([(8, 14), (32, 4), (32, 8), (14, 16)], RED[1])
    cv.line((16, 20), (48, 20), 3, WOOD_D[1])                       # poros
    cv.line((32, 20), (32, 30), 1.8, IRON[1])                       # tali
    cv.poly([(26, 30), (38, 30), (36, 38), (28, 38)], WOOD[1])     # ember
    cv.poly([(26, 30), (31, 30), (30, 38), (28, 38)], WOOD[2])
    cv.rect(26, 33.4, 12, 2, IRON[0])
    for i in range(6):
        cv.rect(15 + h2(i, 3) % 34, 52 + h2(3, i) % 5, 5, 2.4, MOSS[1])
    return cv.finish()

PROPS = {"barrel": p_barrel, "crate": p_crate, "bed": p_bed, "altar": p_altar,
         "bones": p_bones, "chains": p_chains, "torch": p_torch,
         "meja_sita": p_meja, "lemari_arsip": p_lemari, "rak_arsip": p_rak,
         "jendela_jeruji": p_jendela, "sumur": p_sumur}

# ---------------- item model/ikon (kanvas logis 64, skala 2 = 128px) ----------------
def item_canvas():
    cv = Canvas(64, 64, 2)
    contact(cv, 32, 55, 17)
    return cv

def tag(cv):
    cv.poly([(52, 50), (57, 55), (52, 60), (47, 55)], BRASS[1])  # tag belah ketupat Tudor
    cv.poly([(52, 52.6), (54.4, 55), (52, 57.4), (49.6, 55)], C("#e8a34e"))

def i_roti():
    cv = item_canvas()
    cv.ellipse(32, 38, 21, 14, mat("#b07a3e")[1])
    cv.ellipse(27, 33, 15, 9, mat("#c98d4a")[2])
    cv.poly([(14, 42), (50, 42), (46, 52), (18, 52)], mat("#b07a3e")[0])
    for xx in (22, 32, 42):
        cv.line((xx - 4, 30), (xx + 3, 36), 3, mat("#8a5a2c")[0])
    return cv

def i_penenang():
    cv = item_canvas(); glass = mat("#3f6b5c")
    cv.poly([(24, 22), (40, 22), (44, 34), (44, 52), (20, 52), (20, 34)], glass[1])
    cv.poly([(24, 22), (30, 22), (27, 52), (20, 52), (20, 34)], glass[2])
    cv.rect(27, 12, 10, 11, glass[0]); cv.rect(26, 8, 12, 6, WOOD[1])  # gabus
    cv.rect(24, 36, 16, 11, BONE[1]); cv.line((27, 40), (37, 40), 1.6, WOOD_D[0])
    cv.ellipse(32, 44, 2.4, 2.4, RED[1])
    cv.rect(23, 27, 3, 20, C("#cfe4d8"))
    return cv

def i_kain():
    cv = item_canvas()
    for i, yy in enumerate((26, 34, 42)):
        m = [CLOTH, mat("#7a6a4e"), CLOTH][i]
        cv.poly([(14, yy), (48, yy - 3), (50, yy + 6), (16, yy + 9)], m[1])
        cv.poly([(14, yy), (30, yy - 1.4), (30, yy + 7.6), (16, yy + 9)], m[2])
    cv.line((18, 30), (46, 27), 1.6, RED[1])  # jahitan merah
    for xx in range(20, 46, 6):
        cv.line((xx, 44), (xx + 3, 41), 1.4, WOOD_D[0])
    return cv

def i_minyak():
    cv = item_canvas(); glass = mat("#8a5a24")
    cv.poly([(26, 20), (38, 20), (42, 32), (42, 52), (22, 52), (22, 32)], glass[1])
    cv.poly([(26, 20), (31, 20), (28, 52), (22, 52), (22, 32)], glass[2])
    cv.rect(28, 11, 8, 10, IRON[0]); cv.rect(26, 8, 12, 5, BRASS[1])
    cv.ellipse(32, 40, 6, 8, C("#f0b45e")); cv.ellipse(32, 42, 3, 4.6, C("#ffd38a"))  # tetes amber
    cv.rect(25, 26, 2.6, 18, C("#e8c98a"))
    return cv

def i_daging():
    cv = item_canvas(); meat = mat("#9c3a34")
    cv.ellipse(34, 36, 18, 14, meat[1]); cv.ellipse(29, 31, 12, 8, meat[2])
    cv.poly([(20, 44), (48, 44), (42, 52), (26, 52)], meat[0])
    cv.ellipse(36, 36, 7, 5, mat("#c97a6a")[1])
    cv.line((22, 44), (13, 53), 5, BONE[1])                       # tulang
    cv.ellipse(11, 54, 4.4, 4.4, BONE[2]); cv.ellipse(16, 56, 4, 4, BONE[1])
    return cv

def i_daun():
    cv = item_canvas(); leaf = mat("#4a6b3a")
    cv.line((32, 54), (32, 18), 3.4, mat("#5c4630")[1])
    for (sgn, yy) in [(-1, 24), (1, 28), (-1, 34), (1, 38), (-1, 44)]:
        cv.poly([(32, yy), (32 + sgn * 17, yy - 8), (32 + sgn * 19, yy + 3), (32, yy + 6)], leaf[1])
        cv.poly([(32, yy), (32 + sgn * 17, yy - 8), (32 + sgn * 10, yy + 1)], leaf[2])
    cv.ellipse(32, 14, 5, 8, leaf[2])
    cv.rect(26, 48, 12, 5, RED[0])                                 # ikatan
    return cv

def i_peluru():
    cv = item_canvas(); silver = mat("#b9bec6")
    for xx in (20, 32, 44):
        cv.poly([(xx - 4.4, 34), (xx, 14), (xx + 4.4, 34)], silver[2])
        cv.poly([(xx, 14), (xx + 4.4, 34), (xx, 34)], silver[1])
        cv.rect(xx - 4.4, 34, 8.8, 16, BRASS[1]); cv.rect(xx - 4.4, 34, 3, 16, BRASS[2])
        cv.rect(xx - 5.4, 50, 10.8, 4, BRASS[0])
    return cv

def i_perak():
    cv = item_canvas(); silver = mat("#b9bec6")
    for (cx, cy) in [(24, 46), (40, 46), (32, 36)]:
        cv.ellipse(cx, cy, 11, 11, silver[1]); cv.ellipse(cx - 2, cy - 2, 8, 8, silver[2])
        cv.poly([(cx, cy - 5), (cx + 4, cy), (cx, cy + 5), (cx - 4, cy)], silver[0])
    return cv

def i_kunci():
    cv = item_canvas()
    cv.ellipse(24, 24, 13, 13, BRASS[1]); cv.ellipse(24, 24, 7.6, 7.6, C("#141118"))
    cv.ellipse(20, 19, 4, 3, BRASS[2])
    cv.line((32, 32), (50, 50), 7, BRASS[1]); cv.line((32, 32), (50, 50), 2.6, BRASS[2])
    cv.rect(42, 44, 9, 5.4, BRASS[1])                              # gigi utuh
    cv.poly([(48, 50), (54, 54), (50, 57), (45, 53)], BRASS[0])    # gigi patah
    return cv

def i_characteristic():
    cv = item_canvas(); flesh = mat("#7a2430")
    cv.ellipse(32, 36, 15, 17, flesh[1]); cv.ellipse(27, 30, 9, 11, flesh[2])
    cv.poly([(20, 46), (44, 46), (38, 54), (26, 54)], flesh[0])
    for (x, y) in [(26, 26), (38, 30), (30, 42), (40, 44)]:
        cv.ellipse(x, y, 3, 2.2, C("#e06a5a"))
    cv.line((32, 20), (30, 34), 2.4, C("#3d1018"))
    cv.line((30, 34), (38, 44), 2.2, C("#3d1018"))
    cv.ellipse(32, 36, 3.4, 3.4, C("#f0b45e"))                     # inti berdenyut
    return cv

def i_senapan():
    cv = item_canvas()
    cv.line((12, 50), (44, 24), 6, WOOD[1]); cv.line((12, 50), (44, 24), 2.4, WOOD[2])
    cv.poly([(8, 44), (20, 40), (18, 54), (8, 56)], WOOD_D[1])     # popor
    cv.line((38, 28), (56, 12), 4.6, IRON[1]); cv.line((38, 28), (56, 12), 1.8, IRON[2])
    cv.rect(52, 8, 7, 5, IRON[0])                                  # moncong
    cv.ellipse(32, 34, 4.4, 4.4, BRASS[1]); cv.ellipse(32, 34, 2, 2, IRON[0])
    cv.line((26, 40), (30, 46), 2.6, IRON[0])                      # pelatuk
    return cv

def i_perangkap():
    cv = item_canvas()
    cv.ellipse(32, 44, 20, 8, IRON[0]); cv.ellipse(32, 42, 20, 8, IRON[1])
    cv.ellipse(32, 42, 13, 5, C("#141118"))
    for i in range(7):                                             # gigi perangkap
        x = 15 + i * 5.6
        cv.poly([(x, 40), (x + 2.6, 28), (x + 5.2, 40)], IRON[2])
    cv.ellipse(32, 42, 5, 3.4, BRASS[1])                           # pelat pemicu
    cv.line((48, 46), (58, 52), 3, IRON[1])
    return cv

def i_jebakan_besi():
    cv = item_canvas()
    cv.rect(14, 40, 36, 9, IRON[0]); cv.rect(14, 40, 36, 3.4, IRON[2])
    for i in range(6):
        x = 17 + i * 5.8
        cv.poly([(x, 40), (x + 2.4, 26), (x + 4.8, 40)], IRON[1])
    cv.line((20, 26), (44, 26), 3.4, IRON[0])
    cv.ellipse(32, 44.5, 4.4, 3, RED[1])
    for xx in (18, 46):
        cv.ellipse(xx, 44.5, 2, 2, BRASS[2])
    return cv

def i_panji():
    cv = item_canvas()
    cv.line((18, 8), (18, 56), 4.6, WOOD_D[1])
    cv.ellipse(18, 7, 3.4, 3.4, BRASS[2])
    cv.poly([(20, 10), (52, 16), (46, 30), (52, 42), (20, 38)], RED[0])
    cv.poly([(20, 10), (36, 13), (32, 36), (20, 38)], RED[1])
    cv.poly([(33, 18), (40, 25), (33, 32), (26, 25)], BRASS[1])
    cv.poly([(44, 34), (50, 40), (43, 41)], C("#17131e"))          # hangus
    return cv

def i_artefak():
    cv = item_canvas(); stone = mat("#4a4458")
    cv.poly([(32, 8), (46, 26), (40, 52), (24, 52), (18, 26)], stone[1])
    cv.poly([(32, 8), (32, 52), (24, 52), (18, 26)], stone[2])
    cv.poly([(32, 8), (46, 26), (32, 34)], stone[0])
    cv.ellipse(32, 32, 6.4, 8.4, C("#8fb0d8")); cv.ellipse(32, 32, 3, 4.4, C("#141824"))
    cv.line((24, 46), (40, 46), 2.2, BRASS[1])
    return cv

def i_dokumen():
    cv = item_canvas()
    cv.poly([(18, 12), (44, 8), (48, 46), (22, 52)], BONE[0])
    cv.poly([(16, 14), (42, 10), (46, 44), (20, 50)], BONE[1])
    cv.poly([(16, 14), (30, 12), (28, 48), (20, 50)], BONE[2])
    cv.poly([(42, 10), (46, 44), (38, 40), (38, 16)], shade(BONE[1], 0.82))  # lipatan
    for i in range(4):
        cv.line((22, 22 + i * 6), (38, 20 + i * 6), 1.8, WOOD_D[0])
    cv.ellipse(38, 44, 5, 5, RED[1]); cv.ellipse(38, 44, 2.4, 2.4, RED[2])   # segel
    cv.line((20, 48), (34, 42), 2.6, RED[0])                       # ikat miring
    return cv

def i_pisau():
    cv = item_canvas(); steel = mat("#b9bec6")
    cv.poly([(20, 44), (46, 12), (52, 10), (48, 22), (30, 48)], steel[2])
    cv.poly([(30, 48), (48, 22), (52, 10), (40, 34)], steel[1])
    cv.line((24, 42), (46, 16), 1.8, C("#e8ecf2"))
    cv.rect(16, 42, 10, 5, BRASS[1])                               # pelindung tangan
    cv.line((18, 46), (10, 56), 6.4, WOOD_D[1]); cv.line((18, 46), (10, 56), 2.4, WOOD[1])
    cv.ellipse(9, 57, 3.2, 3.2, BRASS[2])
    return cv

def i_besi():
    cv = item_canvas()
    cv.poly([(14, 44), (34, 30), (50, 38), (44, 52), (20, 52)], IRON[1])
    cv.poly([(14, 44), (34, 30), (30, 52), (20, 52)], IRON[2])
    cv.poly([(34, 30), (50, 38), (44, 52), (30, 52)], IRON[0])
    cv.line((20, 40), (42, 34), 2.2, mat("#a85a34")[1])            # karat
    cv.ellipse(38, 44, 4, 3, mat("#a85a34")[0])
    cv.line((24, 30), (40, 20), 5, IRON[0]); cv.line((24, 30), (40, 20), 2, IRON[2])
    return cv

ITEMS = {"item_roti": i_roti, "item_penenang": i_penenang, "item_kain": i_kain,
         "item_minyak": i_minyak, "item_daging": i_daging, "item_daun": i_daun,
         "item_peluru": i_peluru, "item_perak": i_perak, "item_kunci": i_kunci,
         "item_characteristic": i_characteristic, "item_senapan": i_senapan,
         "item_perangkap": i_perangkap, "item_jebakan_besi": i_jebakan_besi,
         "item_panji": i_panji, "item_artefak": i_artefak,
         "item_dokumen": i_dokumen, "item_pisau": i_pisau, "item_besi": i_besi}

# ---------------- NPC khusus + portrait ekspresi ----------------
NPC_ACTORS = {
    "bram": dict(sh=26, hip=17, hs=0.97, head=(13, 15), hunch=3, coat=30,
                 coat_c="#5c4a38", accent="#b08d3e", skin="#bd8a5e",
                 hair="#6b5f47", pants="#4a3a28", gear="hat_brim",
                 weapon="baton_key", beard=True),
    "petugas": dict(sh=20, hip=12, hs=1.0, head=(12, 15), hunch=0, coat=34,
                    coat_c="#333f55", accent="#b08d3e", skin="#d8b28c",
                    hair="#2c2c34", pants="#2e3648", gear="cap",
                    weapon="dagger", epaulette=True),
    "garam": dict(sh=17, hip=10, hs=0.95, head=(12, 14), hunch=7, coat=30,
                  coat_c="#7a6f57", accent="#e8e2d2", skin="#c9a878",
                  hair="#4a4033", pants="#5c5340", gear="hood",
                  weapon="dagger", beard=False, ragged=True),
    "tahanan2": dict(sh=21, hip=13, hs=0.94, head=(12, 14), hunch=6, coat=27,
                     coat_c="#5f5340", accent="#77694f", skin="#b98a62",
                     hair="#33291d", pants="#554a38", gear="messy",
                     weapon="shackles", beard=True, ragged=True),
    "pemuja": dict(sh=18, hip=12, hs=0.90, head=(12, 15), hunch=9, coat=46,
                   coat_c="#4a1c26", accent="#b08d3e", skin="#e3d3b8",
                   hair="#4a1822", pants="#3d1620", gear="hood",
                   weapon="lantern", mask_face=True, pendant="sun"),
}
EXPR = {  # waspada: alis turun rapat + bibir rapat; lelah: alis naik lemah + mulut turun
    "waspada": dict(brow_add=1.6, mouth=-0.85),
    "lelah": dict(brow_add=-0.9, mouth=-0.95),
}
EXPR_NAMES = ["hero", "sela", "bram", "petugas", "tahanan2", "pemuja", "garam"]

def portrait_expr(name, expr):
    spec = dict(V.PORTRAITS[name])
    base_brow = spec.get("brow", 0)
    spec["brow"] = base_brow + EXPR[expr]["brow_add"]
    spec["mouth"] = EXPR[expr]["mouth"]
    old = V.PORTRAITS[name]
    V.PORTRAITS[name] = spec
    try:
        img = V.draw_portrait(name)
    finally:
        V.PORTRAITS[name] = old
    if expr == "lelah":
        # kelopak turun + bidang gelap bawah mata (koordinat file 288x360,
        # wajah tengah; digambar tipis agar tidak menutup mata)
        d = ImageDraw.Draw(img, "RGBA")
        for cx in (118, 170):
            d.rectangle([cx - 16, 130, cx + 16, 135], fill=(58, 44, 40, 110))
            d.rectangle([cx - 14, 148, cx + 14, 155], fill=(58, 44, 40, 80))
    else:
        d = ImageDraw.Draw(img, "RGBA")
        d.line([(96, 116), (134, 128)], fill=(23, 19, 30, 200), width=5)
        d.line([(192, 116), (154, 128)], fill=(23, 19, 30, 200), width=5)
    return img

def contact_sheet35(images, fname, cell, cols, bg=(26, 23, 33)):
    rows = (len(images) + cols - 1) // cols
    out = Image.new("RGB", (cell[0] * cols, cell[1] * rows), bg)
    for i, (label, im) in enumerate(images):
        t = im.copy(); t.thumbnail((cell[0] - 8, cell[1] - 8))
        x = (i % cols) * cell[0] + (cell[0] - t.width) // 2
        y = (i // cols) * cell[1] + (cell[1] - t.height) // 2
        out.paste(t, (x, y), t if t.mode == "RGBA" else None)
    out.save(os.path.join(QC, fname))

def main():
    os.makedirs(QC, exist_ok=True)
    report = {}
    floor_stone().save(os.path.join(ART, "floor_stone.png"))
    wall_stone().save(os.path.join(ART, "wall_stone.png"))
    V.save_piskel("floor_stone", [floor_stone()])
    V.save_piskel("wall_stone", [wall_stone()])
    print("lantai+tembok")
    prop_imgs = []
    for name, fn in PROPS.items():
        img, _ = fn()
        img.save(os.path.join(ART, name + ".png"))
        V.save_piskel(name, [img])
        prop_imgs.append((name, img))
        report[name] = list(img.size)
    print("props", len(prop_imgs))
    item_imgs = []
    for name, fn in ITEMS.items():
        cv = fn(); tag(cv)
        img, _ = cv.finish()
        img.save(os.path.join(ART, name + ".png"))
        V.save_piskel(name, [img])
        item_imgs.append((name, img))
        report[name] = list(img.size)
    print("item", len(item_imgs))
    # NPC: daftarkan aktor lalu bangun sheet eksplorasi saja
    V.ACTORS.update(NPC_ACTORS)
    npc_imgs = []
    for name in NPC_ACTORS:
        sheet, _mask, frames = V.build_sheet(name, "explore")
        sheet.save(os.path.join(ART, name + "_explore_sheet.png"))
        V.save_piskel(name + "_explore", frames)
        npc_imgs.append((name, frames[0]))
        report[name + "_explore_sheet"] = list(sheet.size)
    print("npc", len(npc_imgs))
    expr_imgs = []
    for name in EXPR_NAMES:
        neutral = Image.open(os.path.join(ART, name + "_portrait.png"))
        expr_imgs.append((name, neutral))
        for expr in EXPR:
            img = portrait_expr(name, expr)
            img.save(os.path.join(ART, f"{name}_portrait_{expr}.png"))
            V.save_piskel(f"{name}_portrait_{expr}", [img])
            expr_imgs.append((f"{name}_{expr}", img))
            report[f"{name}_portrait_{expr}"] = list(img.size)
    print("portrait ekspresi", len(expr_imgs))
    contact_sheet35([("floor", floor_stone()), ("wall", wall_stone())] + prop_imgs,
            "lingkungan-v35.png", (150, 150), 5)
    contact_sheet35(item_imgs, "item-v35.png", (140, 140), 6)
    contact_sheet35(npc_imgs, "npc-v35.png", (160, 220), 5)
    contact_sheet35(expr_imgs, "portrait-ekspresi-v35.png", (150, 190), 7)
    with open(os.path.join(QC, "manifest-v35.json"), "w") as fh:
        json.dump(report, fh, indent=1)
    print("selesai", len(report), "aset")

if __name__ == "__main__":
    main()
