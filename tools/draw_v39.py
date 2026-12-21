#!/usr/bin/env python3
"""v39 (siklus 6): bust ekspresi GAMBAR-ULANG boss/miniboss/elite/hero/Sela.

Audit v38 (qc/laporan-qc-v38.md, batas jujur): ekspresi waspada/lelah masih
lapisan alis/kelopak/grade di atas bust dasar yang sama — tengkorak, bahu,
dan pose tidak berubah, jadi di portrait besar bedanya halus.
V39 menggambar ulang tiap bust per ekspresi dari geometri sendiri:
- waspada: kepala maju+naik, bahu terangkat tegang, alis V curam, mata
  melebar menatap ke kiri (ke hero), mulut membuka/menyeringai, aksesori
  terangkat, cahaya jendela lebih keras, arsiran rapat.
- lelah: kepala merosot+miring, bahu jatuh, kelopak berat + kantung mata,
  alis dalam terangkat, mulut turun/terbuka kecil, tatapan ke bawah,
  cahaya redup dingin, lipatan kain kendur.
- netral: pose dasar baru (bukan salinan v38) sebagai pembanding.
Identitas per tokoh dipertahankan: topeng retak boss, helm ember Sipir
Sumur, celemek+gulungan Penakar, topi crest+slempang Penjaga Elite,
rahang+kalung duri Anjing Elite, tudung+emblem matahari Pemuja Elite,
corong dengar+kerak garam Sipir Isolasi, topi+syal+luka pipi hero,
kerudung ungu+bandul sabit Sela. Dimensi 288x360 tidak berubah; save aman.
Deterministik, tanpa aset luar. Contact sheet qc/v39-after/bust-v39.png +
diff piksel antar-ekspresi dicetak (bukti geometri berubah, bukan grade).
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from draw_v34 import C, mat, shade, Canvas, RIM

ROOT = os.path.join(os.path.dirname(__file__), "..")
ART = os.path.join(ROOT, "assets/art")
QC = os.path.join(ROOT, "qc/v39-after")
os.makedirs(QC, exist_ok=True)

# parameter ekspresi: geometri kepala/bahu/wajah, bukan sekadar grade
EXPR = {
    "netral":  dict(hx=72, hy=68, tilt=0.0, sh_y=122, brow=0.0, lid=0.0,
                    mouth="flat", gaze=(0, 0), eye=1.0, light=1.0, hatch=16),
    "waspada": dict(hx=76, hy=63, tilt=-2.5, sh_y=113, brow=1.0, lid=-0.35,
                    mouth="snarl", gaze=(-3.0, -0.5), eye=1.25, light=1.18,
                    hatch=24),
    "lelah":   dict(hx=69, hy=76, tilt=3.0, sh_y=131, brow=-0.7, lid=0.55,
                    mouth="down", gaze=(0.5, 2.5), eye=0.8, light=0.78,
                    hatch=10),
}

IDENT = {
    "hero":         dict(coat="#5c4630", skin="#c99a72", hair="#3a2a1c"),
    "sela":         dict(coat="#4a3670", skin="#d8b490", hair="#3d2c5c"),
    "boss":         dict(coat="#34284e", skin="#e6ddc8", hair="#1c1626"),
    "sipir_sumur":  dict(coat="#46544c", skin="#b98a62", hair="#2c3430"),
    "penakar":      dict(coat="#6e5638", skin="#c08a5e", hair="#4a3826"),
    "guard_elite":  dict(coat="#2e4460", skin="#c99a72", hair="#241c14"),
    "cultist_elite":dict(coat="#6e2430", skin="#e2d4bc", hair="#3a1620"),
    "sipir_isolasi":dict(coat="#54655c", skin="#b98a62", hair="#3a3f47"),
}


def _bg(cv, e):
    lt = e["light"]
    cv.rect(0, 0, 144, 180, shade(C("#241e2a"), lt))
    cv.poly([(0, 0), (62, 0), (34, 180), (0, 180)], shade(C("#3a3230"), lt))
    cv.poly([(8, 0), (44, 0), (24, 130), (4, 130)], shade(C("#54483c"), lt))
    for i in range(e["hatch"]):
        x = 96 + (i % 5) * 9
        y = 40 + i * 7
        cv.line((x, y), (x + 16, y - 9), 1.6, shade(C("#17131e"), lt))
    cv.rect(0, 158, 144, 22, shade(C("#17131e"), lt))


def _shoulders(cv, name, e):
    coat = mat(IDENT[name]["coat"])
    sy = e["sh_y"]
    droop = 6 if e["mouth"] == "down" else (-3 if e["mouth"] == "snarl" else 0)
    cv.poly([(4, 180), (16, sy + 12 + droop), (42, sy - 4), (102, sy - 2),
             (128, sy + 14 + droop), (140, 180)], coat[1])
    cv.poly([(4, 180), (16, sy + 12 + droop), (42, sy - 4), (70, sy),
             (70, 180)], coat[2])
    cv.poly([(102, sy - 2), (128, sy + 14 + droop), (140, 180), (102, 180)],
            coat[0])
    for i in range(5):  # lipatan kain: kendur saat lelah, tegang saat waspada
        x = 30 + i * 9
        sag = 5 if e["mouth"] == "down" else 0
        cv.line((x, sy + 22 + i * 3), (x - 8, 178 - sag), 2.2, coat[0])
    for i in range(7):
        cv.line((104 + i * 4, sy + 24 + i * 5), (118 + i * 3, sy + 18 + i * 5),
                1.8, shade(coat[0], 0.7))
    cv.line((22, sy + 16 + droop), (10, 176), 3.4, RIM)
    return coat


def _face(cv, name, e, fw=27, fh=37):
    """Wajah 3/4: bidang terang kiri, bayangan kanan, alis/kelopak/mulut
    digambar dari parameter ekspresi (geometri berubah per ekspresi)."""
    skin = mat(IDENT[name]["skin"])
    hx, hy, tilt = e["hx"], e["hy"], e["tilt"]
    # leher
    cv.poly([(hx - 11, hy + fh - 10), (hx + 12, hy + fh - 10),
             (hx + 10, e["sh_y"] + 4), (hx - 9, e["sh_y"] + 4)], skin[0])
    cv.poly([(hx - 11, hy + fh - 10), (hx + 1, hy + fh - 10),
             (hx + 1, e["sh_y"] + 4), (hx - 9, e["sh_y"] + 4)], skin[1])
    # tengkorak: dahi lebar, rahang menyempit; tilt menggeser puncak
    cv.poly([(hx - fw + tilt, hy - fh + 12), (hx - fw * 0.55 + tilt, hy - fh),
             (hx + fw * 0.6 + tilt, hy - fh), (hx + fw + tilt, hy - fh + 14),
             (hx + fw * 0.82, hy + fh * 0.45), (hx + fw * 0.42, hy + fh),
             (hx - fw * 0.4, hy + fh), (hx - fw * 0.85, hy + fh * 0.4)],
            skin[1])
    cv.poly([(hx - fw + tilt, hy - fh + 12), (hx - fw * 0.55 + tilt, hy - fh),
             (hx + tilt, hy - fh), (hx, hy + fh), (hx - fw * 0.4, hy + fh),
             (hx - fw * 0.85, hy + fh * 0.4)], skin[2])
    cv.poly([(hx + fw * 0.45 + tilt, hy - fh), (hx + fw * 0.6 + tilt, hy - fh),
             (hx + fw + tilt, hy - fh + 14), (hx + fw * 0.82, hy + fh * 0.45),
             (hx + fw * 0.42, hy + fh), (hx + fw * 0.45, hy + fh)], skin[0])
    # telinga
    cv.ellipse(hx - fw - 1, hy + 4, 4.5, 7, skin[1])
    cv.ellipse(hx + fw + 1, hy + 4, 4.5, 7, skin[0])
    # hidung: pangkal + bayangan sisi kanan
    cv.poly([(hx + 1, hy - 2), (hx + 6, hy + 13), (hx - 2, hy + 15)], skin[0])
    cv.line((hx - 1, hy - 4), (hx - 2, hy + 13), 2.2, skin[2])
    brow_c = C("#241812")
    for sgn in (-1, 1):
        ex = hx + sgn * fw * 0.42
        ey = hy - 3
        # rongga mata
        cv.ellipse(ex, ey, 8.5, 6.5, shade(skin[0], 0.82))
        # bola mata + pupil mengikuti tatapan ekspresi
        er = 4.6 * e["eye"]
        cv.ellipse(ex, ey, er + 1.6, er, C("#e8dfc8"))
        cv.ellipse(ex + e["gaze"][0], ey + e["gaze"][1], 2.6, 3.2,
                   C("#181008"))
        cv.ellipse(ex + e["gaze"][0] - 1, ey + e["gaze"][1] - 1.4, 1.0, 1.0,
                   C("#fff4d8"))
        # kelopak: waspada terangkat, lelah menutup separuh mata
        lid_y = ey - er - 1 + e["lid"] * 7
        cv.poly([(ex - 8, lid_y - 4), (ex + 8, lid_y - 4), (ex + 7, lid_y),
                 (ex - 7, lid_y)], skin[1] if sgn < 0 else skin[0])
        cv.line((ex - 7.5, lid_y), (ex + 7.5, lid_y), 2.0, brow_c)
        if e["mouth"] == "down":  # kantung mata lelah
            cv.line((ex - 6, ey + 8), (ex + 6, ey + 9.5), 2.4,
                    shade(skin[0], 0.62))
        # alis: V curam waspada / dalam terangkat lelah / datar netral
        inner_y = ey - 13 - e["brow"] * 2 + (5 if e["brow"] > 0 else
                                            (-4 if e["brow"] < 0 else 0))
        outer_y = ey - 13 + (e["brow"] * 4 if e["brow"] > 0 else 0)
        cv.line((ex - sgn * 9, outer_y), (ex + sgn * 8, inner_y), 4.2, brow_c)
    # mulut per ekspresi
    my = hy + fh * 0.62
    lip = mat("#8a5548")
    if e["mouth"] == "snarl":  # terbuka, gigi atas terlihat, sudut tertarik
        cv.poly([(hx - 11, my - 2), (hx + 11, my - 3), (hx + 8, my + 7),
                 (hx - 8, my + 7)], C("#2a1210"))
        for i in range(4):
            cv.rect(hx - 9 + i * 5, my - 2, 4, 4.5, C("#e8ddc4"))
        cv.line((hx - 13, my - 4), (hx - 9, my), 2.6, shade(skin[0], 0.7))
        cv.line((hx + 13, my - 5), (hx + 9, my - 1), 2.6, shade(skin[0], 0.7))
    elif e["mouth"] == "down":  # sudut turun, bibir bawah menonjol
        cv.line((hx - 9, my + 3), (hx, my), 3.0, lip[0])
        cv.line((hx, my), (hx + 9, my + 3.5), 3.0, lip[0])
        cv.ellipse(hx, my + 5, 6, 2.6, lip[2])
    else:
        cv.line((hx - 9, my), (hx + 9, my - 0.5), 3.0, lip[0])
        cv.ellipse(hx, my + 3.4, 6.5, 2.4, lip[1])
    # garis rahang + arsiran pipi kanan mengikuti kurva
    cv.line((hx + fw * 0.7, hy + fh * 0.3), (hx + fw * 0.4, hy + fh - 2),
            2.0, shade(skin[0], 0.75))
    for i in range(4):
        cv.line((hx + fw * 0.55, hy + 6 + i * 6),
                (hx + fw * 0.8, hy + 2 + i * 6), 1.5, shade(skin[0], 0.8))
    return skin


def _identity(cv, name, e, coat):
    hx, hy, tilt = e["hx"], e["hy"], e["tilt"]
    brass = mat("#b08d3e")
    if name == "hero":
        # syal merah (kendur saat lelah, terangkat saat waspada)
        sag = 7 if e["mouth"] == "down" else (-3 if e["mouth"] == "snarl" else 0)
        cv.poly([(hx - 26, e["sh_y"] - 2), (hx + 26, e["sh_y"] - 2),
                 (hx + 18, e["sh_y"] + 22 + sag), (hx - 18, e["sh_y"] + 22 + sag)],
                mat("#8f2f24")[1])
        cv.poly([(hx - 26, e["sh_y"] - 2), (hx, e["sh_y"] - 2),
                 (hx, e["sh_y"] + 22 + sag), (hx - 18, e["sh_y"] + 22 + sag)],
                mat("#c44a38")[1])
        # topi cokelat pita merah, miring mengikuti kepala
        cv.ellipse(hx + tilt, hy - 34, 40, 8, mat("#4a3826")[1])
        cv.poly([(hx - 26 + tilt, hy - 34), (hx - 20 + tilt, hy - 56),
                 (hx + 22 + tilt, hy - 56), (hx + 27 + tilt, hy - 34)],
                mat("#5c4630")[1])
        cv.poly([(hx - 24 + tilt, hy - 42), (hx + 25 + tilt, hy - 42),
                 (hx + 26 + tilt, hy - 35), (hx - 25 + tilt, hy - 35)],
                mat("#8f2f24")[1])
        # bekas luka pipi kiri layar (tetap sisi anatomis sama)
        cv.line((hx - 20, hy + 8), (hx - 13, hy + 18), 2.4, mat("#b98a7a")[1])
        # lentera kecil di bahu kiri bawah
        lx, ly = 26, 148 + (4 if e["mouth"] == "down" else 0)
        cv.rect(lx - 10, ly - 14, 20, 28, mat("#3a3f47")[1])
        cv.ellipse(lx, ly, 6, 9, C("#ffd38a"))
        cv.line((lx - 10, ly - 14), (lx + 10, ly + 14), 2, mat("#3a3f47")[0])
    elif name == "sela":
        hair = mat(IDENT["sela"]["hair"])
        # rambut/kerudung ungu membingkai wajah, ujung berayun per ekspresi
        sway = -5 if e["mouth"] == "snarl" else (4 if e["mouth"] == "down" else 0)
        cv.poly([(hx - 34 + tilt, hy + 44), (hx - 36 + tilt, hy - 26),
                 (hx - 18 + tilt, hy - 44), (hx + 20 + tilt, hy - 44),
                 (hx + 36 + tilt, hy - 24), (hx + 33 + tilt, hy + 46),
                 (hx + 24, hy + 30), (hx + 26 + tilt, hy - 20),
                 (hx + 14 + tilt, hy - 34), (hx - 16 + tilt, hy - 34),
                 (hx - 27 + tilt, hy - 18), (hx - 24, hy + 32)], hair[1])
        cv.poly([(hx - 36 + tilt, hy - 26), (hx - 18 + tilt, hy - 44),
                 (hx - 6 + tilt, hy - 44), (hx - 20, hy + 40),
                 (hx - 34 + tilt, hy + 44)], hair[2])
        for i in range(3):
            cv.line((hx - 30 + i * 4, hy + 6 + i * 10),
                    (hx - 26 + sway, hy + 40 + i * 6), 2.2, hair[0])
            cv.line((hx + 30 - i * 4, hy + 6 + i * 10),
                    (hx + 26 - sway, hy + 40 + i * 6), 2.2, hair[0])
        # jepit bulan + bandul sabit
        cv.ellipse(hx - 24 + tilt, hy - 38, 7, 7, brass[2])
        cv.ellipse(hx - 21 + tilt, hy - 40, 6, 6, hair[1])
        px, py = hx, e["sh_y"] + 26 + (5 if e["mouth"] == "down" else 0)
        cv.line((hx - 15, e["sh_y"] + 2), (px, py - 8), 2.6, mat("#8a8f99")[1])
        cv.line((hx + 15, e["sh_y"] + 2), (px, py - 8), 2.6, mat("#8a8f99")[1])
        cv.ellipse(px, py + 4, 12, 12, brass[2])
        cv.ellipse(px + 6, py, 10, 10, coat[1])
        # untaian rantai bahu kanan
        for i in range(5):
            cv.ellipse(hx + 34 + i * 5, e["sh_y"] + 16 + i * 9, 5, 5,
                       mat("#8a8f99")[1])
    elif name == "boss":
        # kerah tinggi + permata darah
        cv.poly([(hx - 40, e["sh_y"] + 26), (hx - 34, hy - 6), (hx - 22, hy + 8),
                 (hx - 24, e["sh_y"] + 26)], mat("#241a38")[1])
        cv.poly([(hx + 40, e["sh_y"] + 26), (hx + 34, hy - 6), (hx + 22, hy + 8),
                 (hx + 24, e["sh_y"] + 26)], mat("#1a1228")[1])
        cv.ellipse(hx, e["sh_y"] + 30, 13, 15, mat("#b02a30")[1])
        cv.ellipse(hx - 4, e["sh_y"] + 24, 5, 6, mat("#e06a5a")[2])
        # mahkota jeruji di atas topeng
        for i in range(5):
            x = hx - 26 + i * 13 + tilt
            cv.poly([(x, hy - 40), (x + 4, hy - 58 - (6 if i == 2 else 0)),
                     (x + 9, hy - 40)], mat("#3a3f47")[1])
        cv.rect(hx - 28 + tilt, hy - 42, 58, 6, mat("#3a3f47")[0])
        # topeng putih belah: retak merah mata-ke-rahang (geometri per ekspresi:
        # waspada retak melebar + mata merah membesar; lelah topeng merosot)
        widen = 3 if e["mouth"] == "snarl" else 0
        drop = 4 if e["mouth"] == "down" else 0
        cv.poly([(hx - 24 + tilt, hy - 36 + drop), (hx - 2 + tilt, hy - 38 + drop),
                 (hx - 4, hy + 34 + drop), (hx - 20, hy + 26 + drop),
                 (hx - 26 + tilt, hy - 6 + drop)], C("#e6ddc8"))
        cv.poly([(hx + 4 + tilt, hy - 38 + drop), (hx + 24 + tilt, hy - 34 + drop),
                 (hx + 25 + tilt, hy - 4 + drop), (hx + 18, hy + 28 + drop),
                 (hx + 5, hy + 34 + drop)], C("#cbbfa4"))
        pts = [(hx + tilt, hy - 38 + drop), (hx - 3 - widen, hy - 12 + drop),
               (hx + 2 + widen, hy + 8 + drop), (hx - 2, hy + 34 + drop)]
        for a, b in zip(pts, pts[1:]):
            cv.line(a, b, 3.4 + widen, mat("#8f1f24")[1])
        # mata: kiri gelap, kanan merah dalam
        cv.ellipse(hx - 13, hy - 4 + drop, 5, 4, C("#14100e"))
        er = 6.5 if e["mouth"] == "snarl" else (3.6 if e["mouth"] == "down" else 5)
        cv.ellipse(hx + 13, hy - 4 + drop, er, er * 0.85, mat("#b02a30")[1])
        cv.ellipse(hx + 13, hy - 4 + drop, 2, 2.6, C("#1a0505"))
        cv.line((hx - 10, hy + 22 + drop), (hx + 10, hy + 21 + drop), 2.6,
                C("#4a3a30"))
    elif name == "sipir_sumur":
        steel = mat("#5c6e64")
        # helm ember: waspada tegak, lelah miring merosot menutup mata
        drop = 7 if e["mouth"] == "down" else (-3 if e["mouth"] == "snarl" else 0)
        cv.poly([(hx - 30 + tilt, hy - 44 + drop), (hx + 30 + tilt, hy - 44 + drop),
                 (hx + 27, hy + 30 + drop), (hx - 27, hy + 30 + drop)], steel[1])
        cv.poly([(hx - 30 + tilt, hy - 44 + drop), (hx - 4 + tilt, hy - 44 + drop),
                 (hx - 4, hy + 30 + drop), (hx - 27, hy + 30 + drop)], steel[2])
        cv.poly([(hx + 16 + tilt, hy - 44 + drop), (hx + 30 + tilt, hy - 44 + drop),
                 (hx + 27, hy + 30 + drop), (hx + 16, hy + 30 + drop)], steel[0])
        cv.rect(hx - 32 + tilt, hy - 48 + drop, 64, 7, steel[0])
        # celah mata + mata amber (membesar waspada, meredup lelah)
        cv.rect(hx - 24, hy - 8 + drop, 48, 7, C("#0d0a10"))
        er = 6 if e["mouth"] == "snarl" else (3 if e["mouth"] == "down" else 4.5)
        cv.ellipse(hx - 9 + e["gaze"][0], hy - 4.5 + drop, er, er * 0.7,
                   C("#ffb84e") if e["mouth"] != "down" else C("#8a7a5a"))
        # lubang napas + lelehan air lumut
        for i in range(4):
            cv.rect(hx + 8, hy + 6 + drop + i * 6, 4, 3.4, steel[0])
            cv.rect(hx - 18, hy + 6 + drop + i * 6, 4, 3.4, steel[0])
        for dx, ln in ((-22, 30), (20, 22), (-6, 16)):
            cv.line((hx + dx, hy - 40 + drop), (hx + dx + 2, hy - 40 + drop + ln),
                    3, mat("#4a5e42")[1])
        # ember kecil di bahu
        cv.poly([(112, 150), (138, 150), (133, 176), (117, 176)],
                mat("#5c4630")[1])
        cv.ellipse(125, 150, 13, 4, mat("#3a5a6e")[1])
    elif name == "penakar":
        # kepala botak + janggut: waspada janggut terangkat, lelah menempel dada
        hair = mat(IDENT["penakar"]["hair"])
        beard_top = hy + 16
        beard_bot = e["sh_y"] + (26 if e["mouth"] == "down" else 12)
        cv.poly([(hx - 24, beard_top), (hx + 24, beard_top),
                 (hx + 16, beard_bot), (hx, beard_bot + 10),
                 (hx - 16, beard_bot)], hair[1])
        cv.poly([(hx - 24, beard_top), (hx, beard_top), (hx, beard_bot + 10),
                 (hx - 16, beard_bot)], hair[2])
        for i in range(5):
            cv.line((hx - 16 + i * 8, beard_top + 8),
                    (hx - 12 + i * 6, beard_bot - 4), 2, hair[0])
        cv.ellipse(hx - 10 + tilt, hy - 30, 12, 6, mat("#d8a878")[2])  # kilau botak
        # celemek kulit + saku alat ukur
        apron = mat("#5c4630")
        cv.poly([(hx - 30, e["sh_y"] + 6), (hx + 30, e["sh_y"] + 6),
                 (hx + 34, 180), (hx - 34, 180)], apron[1])
        cv.poly([(hx - 30, e["sh_y"] + 6), (hx - 6, e["sh_y"] + 6),
                 (hx - 6, 180), (hx - 34, 180)], apron[2])
        cv.rect(hx - 18, e["sh_y"] + 34, 36, 22, apron[0])
        # rahang ukur bercabang di saku + gulungan rantai bahu kiri
        cv.line((hx + 8, e["sh_y"] + 34), (hx + 16, e["sh_y"] + 16), 4, brass[1])
        cv.line((hx + 16, e["sh_y"] + 16), (hx + 24, e["sh_y"] + 22), 4, brass[1])
        for i in range(4):
            cv.ellipse(30 + i * 3, e["sh_y"] + 8 + i * 10, 11 - i, 8,
                       mat("#6e7683")[1])
    elif name == "guard_elite":
        # topi crest: waspada tegak, lelah miring
        lean = tilt * 1.6
        cv.poly([(hx - 28 + lean, hy - 30), (hx - 24 + lean, hy - 52),
                 (hx + 24 + lean, hy - 52), (hx + 28 + lean, hy - 30)],
                mat("#2e4460")[1])
        cv.poly([(hx - 28 + lean, hy - 30), (hx + lean, hy - 30),
                 (hx + lean, hy - 52), (hx - 24 + lean, hy - 52)],
                mat("#3d5a7c")[1])
        cv.rect(hx - 30 + lean, hy - 34, 60, 6, brass[1])
        cv.poly([(hx - 3 + lean, hy - 52), (hx + 3 + lean, hy - 66),
                 (hx + 9 + lean, hy - 52)], mat("#a8322e")[1])  # crest merah
        cv.ellipse(hx + lean, hy - 42, 4, 4, brass[2])
        # slempang merah diagonal + gelang kunci besar
        cv.line((hx - 46, e["sh_y"] + 8), (hx + 42, 176), 17, mat("#8f2f24")[1])
        cv.line((hx - 46, e["sh_y"] + 2), (hx + 42, 170), 5, mat("#c44a38")[1])
        kx, ky = 114, 146 + (5 if e["mouth"] == "down" else 0)
        cv.ellipse(kx, ky, 12, 12, brass[1])
        cv.ellipse(kx, ky, 7, 7, coat[0])
        cv.line((kx, ky + 10), (kx, ky + 30), 5.5, brass[2])
        cv.rect(kx, ky + 20, 10, 5, brass[1])
        # pauldron
        cv.ellipse(24, e["sh_y"] + 16, 18, 13, mat("#98a2b0")[1])
        cv.ellipse(120, e["sh_y"] + 16, 18, 13, mat("#6e7683")[1])
    elif name == "cultist_elite":
        hood = mat("#6e2430")
        # tudung runcing: puncak waspada lebih tinggi, lelah jatuh ke depan
        peak = hy - 62 if e["mouth"] == "snarl" else (hy - 44 if e["mouth"] == "down" else hy - 54)
        fwd = 8 if e["mouth"] == "down" else 0
        cv.poly([(hx - 38, e["sh_y"] + 30), (hx - 36 + tilt, hy - 18),
                 (hx - 14 + tilt, hy - 40), (hx + 6 + tilt + fwd, peak),
                 (hx + 26 + tilt, hy - 34), (hx + 37 + tilt, hy - 8),
                 (hx + 36, e["sh_y"] + 30), (hx + 24, e["sh_y"] + 16),
                 (hx + 27 + tilt, hy - 14), (hx + 16 + tilt, hy - 32),
                 (hx - 16 + tilt, hy - 32), (hx - 27 + tilt, hy - 12),
                 (hx - 24, e["sh_y"] + 18)], hood[1])
        cv.poly([(hx - 38, e["sh_y"] + 30), (hx - 36 + tilt, hy - 18),
                 (hx - 14 + tilt, hy - 40), (hx - 8 + tilt, hy - 40),
                 (hx - 20, e["sh_y"] + 24)], hood[2])
        # emblem matahari besar
        px, py = hx, e["sh_y"] + 34 + (5 if e["mouth"] == "down" else 0)
        for k in range(8):
            a = k * math.tau / 8
            cv.line((px + math.cos(a) * 13, py + math.sin(a) * 13),
                    (px + math.cos(a) * 21, py + math.sin(a) * 21), 4.4, brass[2])
        cv.ellipse(px, py, 13, 13, brass[1])
        cv.ellipse(px, py, 6, 6, mat("#631c28")[1])
        # lentera sangkar kecil bahu kanan
        lx, ly = 118, 140 + (5 if e["mouth"] == "down" else 0)
        cv.rect(lx - 9, ly - 12, 18, 26, mat("#3a3f47")[1])
        cv.ellipse(lx, ly + 1, 5, 8, C("#ffd38a"))
        for dx in (-6, 0, 6):
            cv.line((lx + dx, ly - 12), (lx + dx, ly + 14), 2, mat("#23232c")[1])
    elif name == "sipir_isolasi":
        patina = mat("#7d968a")
        salt = C("#eceade")
        # pelat dada + cap segel + kerak bahu
        cv.poly([(hx - 30, e["sh_y"] + 4), (hx + 30, e["sh_y"] + 8),
                 (hx + 26, 180), (hx - 26, 180)], patina[1])
        cv.poly([(hx - 30, e["sh_y"] + 4), (hx - 4, e["sh_y"] + 6),
                 (hx - 4, 180), (hx - 26, 180)], patina[2])
        cv.ellipse(hx - 14, e["sh_y"] + 32, 11, 11, mat("#7a2e26")[1])
        for a, b in [((hx - 14, e["sh_y"] + 25), (hx - 8, e["sh_y"] + 32)),
                     ((hx - 8, e["sh_y"] + 32), (hx - 14, e["sh_y"] + 39)),
                     ((hx - 14, e["sh_y"] + 39), (hx - 20, e["sh_y"] + 32)),
                     ((hx - 20, e["sh_y"] + 32), (hx - 14, e["sh_y"] + 25))]:
            cv.line(a, b, 2.4, C("#e8d7aa"))
        for dx, dy in ((-44, 10), (-30, 2), (38, 14), (50, 24)):
            cv.poly([(hx + dx, e["sh_y"] + dy), (hx + dx + 4, e["sh_y"] + dy - 7),
                     (hx + dx + 9, e["sh_y"] + dy)], salt)
        # helm tinggi miring mendengar: miring lebih jauh saat waspada
        lean = -7 if e["mouth"] == "snarl" else (2 if e["mouth"] == "down" else -4)
        drop = 6 if e["mouth"] == "down" else 0
        cv.poly([(hx - 26 + lean, hy - 46 + drop), (hx + 26 + lean, hy - 46 + drop),
                 (hx + 24, hy + 34 + drop), (hx - 24, hy + 34 + drop)], patina[1])
        cv.poly([(hx - 26 + lean, hy - 46 + drop), (hx - 2 + lean, hy - 46 + drop),
                 (hx - 2, hy + 34 + drop), (hx - 24, hy + 34 + drop)], patina[2])
        cv.poly([(hx + 14 + lean, hy - 46 + drop), (hx + 26 + lean, hy - 46 + drop),
                 (hx + 24, hy + 34 + drop), (hx + 14, hy + 34 + drop)],
                mat("#54655c")[0])
        for dx, dh in ((-22, 7), (-8, 11), (6, 8), (18, 6)):
            cv.poly([(hx + dx + lean, hy - 45 + drop),
                     (hx + dx + 4 + lean, hy - 45 - dh + drop),
                     (hx + dx + 9 + lean, hy - 45 + drop)], salt)
        # celah mata asimetris: satu mata pucat, satu gelap
        cv.rect(hx - 22, hy - 8 + drop, 22, 7, C("#0d0a10"))
        cv.rect(hx + 3, hy - 8 + drop, 19, 7, C("#0d0a10"))
        er = 6.5 if e["mouth"] == "snarl" else (3.2 if e["mouth"] == "down" else 5)
        cv.ellipse(hx - 11 + e["gaze"][0], hy - 4.5 + drop, er, er * 0.72,
                   C("#e8e4c4") if e["mouth"] != "down" else C("#9a9684"))
        cv.ellipse(hx - 11 + e["gaze"][0], hy - 4.5 + drop, 2, 2, C("#3a3428"))
        for i in range(4):
            cv.rect(hx + 9, hy + 6 + drop + i * 6, 3.4, 3.4, mat("#54655c")[0])
        # corong dengar kuningan besar sisi kiri
        ex, ey = hx - 36 + lean * 0.5, hy + 2 + drop
        cv.ellipse(ex, ey, 13, 15, brass[1])
        cv.ellipse(ex, ey, 9, 11, brass[2])
        cv.ellipse(ex, ey, 5, 7, C("#241a10"))
        # cincin kunci jeruji kanan bawah
        kx, ky = 112, 150 + (5 if e["mouth"] == "down" else 0)
        cv.ellipse(kx, ky, 13, 13, brass[1])
        cv.ellipse(kx, ky, 8, 8, coat[0])
        cv.line((kx + 8, ky + 10), (kx + 16, ky + 26), 5.5, brass[2])
        cv.line((kx + 13, ky + 20), (kx + 6, ky + 21), 4.6, brass[1])


def bust(name, expr):
    e = EXPR[expr]
    cv = Canvas(144, 180, 2)
    _bg(cv, e)
    coat = _shoulders(cv, name, e)
    if name not in ("boss", "sipir_sumur", "sipir_isolasi"):
        _face(cv, name, e)
    _identity(cv, name, e, coat)
    cv.line((e["hx"] - 30, e["hy"] - 16), (e["hx"] - 26, e["hy"] + 20), 3, RIM)
    return cv.finish(outline_w=0, rim=False)[0]


def bust_dog(expr):
    e = EXPR[expr]
    cv = Canvas(144, 180, 2)
    _bg(cv, e)
    fur = mat("#4a3a30")
    hx, hy = e["hx"], e["hy"] + 6
    # dada + kalung duri (merosot saat lelah)
    drop = 6 if e["mouth"] == "down" else 0
    cv.poly([(26, 180), (38, e["sh_y"] + 10), (106, e["sh_y"] + 10),
             (120, 180)], fur[0])
    cv.poly([(26, 180), (38, e["sh_y"] + 10), (72, e["sh_y"] + 10),
             (72, 180)], fur[1])
    # kepala: waspada maju+rahang membuka, lelah merosot+rahang menutup
    jaw = 12 if e["mouth"] == "snarl" else (2 if e["mouth"] == "down" else 6)
    cv.ellipse(hx, hy, 42, 40, fur[1])
    cv.poly([(hx - 42, hy), (hx - 34, hy - 34), (hx, hy - 40), (hx, hy + 40),
             (hx - 28, hy + 36)], fur[2])
    # telinga: tegak waspada, jatuh lelah
    if e["mouth"] == "down":
        cv.poly([(hx - 30, hy - 26), (hx - 44, hy + 6), (hx - 16, hy - 14)], fur[0])
        cv.poly([(hx + 26, hy - 28), (hx + 42, hy + 2), (hx + 14, hy - 16)], fur[0])
    else:
        cv.poly([(hx - 28, hy - 30), (hx - 20, hy - 68), (hx - 2, hy - 38)], fur[0])
        cv.poly([(hx - 20, hy - 36), (hx - 17, hy - 56), (hx - 8, hy - 38)],
                mat("#8a5a4a")[1])
        cv.poly([(hx + 24, hy - 32), (hx + 40, hy - 62), (hx + 44, hy - 26)], fur[0])
    # moncong + rahang bawah per ekspresi
    cv.poly([(hx - 34, hy + 10), (hx - 62, hy + 22), (hx - 60, hy + 34),
             (hx - 30, hy + 34)], fur[1])
    cv.ellipse(hx - 58, hy + 26, 8, 7, C("#14100e"))
    cv.poly([(hx - 56, hy + 34), (hx - 28, hy + 34), (hx - 34, hy + 34 + jaw),
             (hx - 52, hy + 34 + jaw)], fur[0])
    for t in range(4):
        x = hx - 54 + t * 8
        cv.poly([(x, hy + 34), (x + 6, hy + 34), (x + 3, hy + 34 + jaw + 2)],
                C("#e8ddc4"))
    cv.poly([(hx - 38, hy + 30), (hx - 28, hy + 32), (hx - 34, hy + 48)],
            C("#e8ddc4"))
    if e["mouth"] == "snarl":  # lidah + kerut moncong
        cv.ellipse(hx - 44, hy + 40 + jaw, 8, 5, mat("#a8504e")[1])
        for i in range(3):
            cv.line((hx - 40 + i * 7, hy + 8), (hx - 36 + i * 7, hy + 18), 2.4,
                    fur[0])
    # mata amber + alis
    for sgn, ex in ((-1, hx - 18), (1, hx + 20)):
        brow_y = hy - 16 + (5 if e["brow"] > 0 else 0)
        cv.line((ex - 10, brow_y - (4 if e["brow"] > 0 else 0)),
                (ex + 10, brow_y + (4 if e["brow"] > 0 else 0)), 5, fur[0])
        er = 6 * e["eye"]
        cv.ellipse(ex, hy - 4, er, er * 0.92, C("#e8a34e"))
        cv.ellipse(ex + e["gaze"][0], hy - 4 + e["gaze"][1], 3, 4, C("#14100e"))
        if e["mouth"] == "down":
            cv.poly([(ex - 8, hy - 12), (ex + 8, hy - 12), (ex + 7, hy - 6),
                     (ex - 7, hy - 6)], fur[1])
    cv.line((hx + 24, hy - 30), (hx + 14, hy + 2), 3.4, mat("#b98a7a")[1])
    for k in range(6):
        x = 44 + k * 11
        cv.poly([(x, e["sh_y"] + 16 + drop), (x + 10, e["sh_y"] + 22 + drop),
                 (x + 2, e["sh_y"] + 28 + drop)], mat("#b08d3e")[1])
    return cv.finish(outline_w=0, rim=False)[0]


NAMES = ["hero", "sela", "boss", "sipir_sumur", "penakar", "guard_elite",
         "dog_elite", "cultist_elite", "sipir_isolasi"]


def main():
    diffs = {}
    for name in NAMES:
        imgs = {}
        for expr, suf in (("netral", ""), ("waspada", "_waspada"),
                          ("lelah", "_lelah")):
            im = bust_dog(expr) if name == "dog_elite" else bust(name, expr)
            im.save(os.path.join(ART, f"{name}_portrait{suf}.png"))
            imgs[expr] = np.asarray(im).astype(int)
        for expr in ("waspada", "lelah"):
            d = np.abs(imgs[expr] - imgs["netral"]).max(axis=2) > 24
            diffs[f"{name}_{expr}"] = round(float(d.mean()) * 100, 1)
        print("bust39", name, diffs[f"{name}_waspada"], diffs[f"{name}_lelah"])
    # contact sheet 9 tokoh x 3 ekspresi
    out = Image.new("RGB", (900, 450), (26, 23, 33))
    d = ImageDraw.Draw(out)
    for idx, name in enumerate(NAMES):
        x, y = (idx % 3) * 300, (idx // 3) * 150
        for k, suf in enumerate(("", "_waspada", "_lelah")):
            e = Image.open(os.path.join(ART, f"{name}_portrait{suf}.png"))
            e.thumbnail((92, 115))
            out.paste(e, (x + 4 + k * 98, y + 26), e)
        d.text((x + 6, y + 6), name + " netral/waspada/lelah diff " +
               str(diffs[name + "_waspada"]) + "%/" +
               str(diffs[name + "_lelah"]) + "%", fill=(240, 220, 170))
    out.save(os.path.join(QC, "bust-v39.png"))
    print("v39 bust ok diffs%", diffs)


if __name__ == "__main__":
    main()
