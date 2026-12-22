#!/usr/bin/env python3
"""Penjara Tudor v156 siklus 13: GEOMETRI LENGAN KHAS PER KIND +
BADAN POSE UNIK PER KIND.

Audit v155 jujur: pose lengan frame28/29 sudah digambar (bukan warp)
tetapi geometrinya SAMA untuk semua biped (hanya warna/manset beda),
dan badan frame28/29 masih turunan warp v154. v156 menutup dua sisa:

1. Lengan frame28 (jaga dada) + frame29 (terkapar) digambar dengan
   geometri KHAS per kind: posisi bahu/siku/kepalan, tebal lengan,
   ukuran kepalan, panjang jari, dan ornamen lengan sendiri —
   guard pauldron tebal pendek, cultist lengan jubah panjang kurus
   cakar, boss kepalan raksasa bercakar+membran, wraith lengan
   compang-camping panjang, sela_wraith lilitan rantai, sipir tali
   perisai, sipir_isolasi bantalan+gesper, sipir_sumur lilitan tali
   basah+kait ember, penakar jari timbangan panjang+koin, prisoner
   borgol kurus, petugas manset rapi+tali buku, pemuja lengan lonceng
   lebar+leleh lilin padam (tanpa nyala), tahanan2 lilitan perban,
   pendengar kabel telinga melingkar, anjing kaki depan bercakar
   terangkat / terkapar melengkung.
2. Badan pose unik per kind: mantel bahu + baji torso + motif dada
   digambar ulang per kind (salib guard, mata cultist, iga boss,
   panji wraith, rantai sela, lempeng sipir, bantalan isolasi, tali
   sumur, timbangan penakar, borgol prisoner, buku petugas, lilin
   padam pemuja, perban tahanan2, kumparan pendengar, iga anjing) —
   frame28 dada tegak menjaga, frame29 bahu amblas asimetris +
   torso terpilin. Mask: badan gambar = torso persis, lengan gambar
   = tangan persis, prop jatuh special tetap menang di frame29,
   kolam darah lantai bukan anggota. Highlight terang/redup persis
   bentuk tanpa bulat.
Palet horror dark retro dithered hitam/hijau kekuningan busuk/merah
darah/krem tulang, orisinal. Api hanya Pyromaniac Seq.7.
IDEMPOTEN: frame28/29 digenerasi deterministik dari frame23/26
(compose v154) + layer badan/lengan v156; jalan kedua 0 piksel.
"""
import os, json, sys, hashlib, math
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
MASK = os.path.join(REPO, "assets/mask")
QC = os.path.join(REPO, "qc/v156-after")
os.makedirs(QC, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, "tools"))
from draw_v149 import FOE
import draw_v146 as v146
import draw_v154 as v154
import draw_v155 as v155
from draw_v152 import cols

INK = (8, 10, 6, 255); BONE = (217, 207, 180, 255)
BLOOD = (150, 28, 40, 255); RIM = (232, 222, 190, 255)
FW, FH = 96, 128

# geometri lengan jaga frame28 per kind:
# (bahu_x,bahu_y, siku_x,siku_y, kepalan_x,kepalan_y, r_kepalan, tebal, gaya)
ARM28 = {
 "guard":        (20, 50, 16, 72, 38, 54, 7, 11, "pauldron"),
 "cultist":      (24, 48, 14, 78, 40, 50, 5, 7,  "cakar"),
 "boss":         (18, 46, 12, 70, 42, 50, 9, 13, "membran"),
 "wraith":       (22, 48, 10, 80, 36, 56, 5, 8,  "compang"),
 "sela_wraith":  (24, 50, 18, 74, 42, 56, 5, 8,  "rantai"),
 "sipir":        (19, 50, 15, 70, 36, 52, 6, 11, "tali_perisai"),
 "sipir_isolasi":(20, 52, 17, 73, 39, 57, 6, 12, "bantalan"),
 "sipir_sumur":  (21, 50, 14, 75, 37, 53, 6, 9,  "tali_basah"),
 "penakar":      (25, 47, 20, 68, 44, 48, 5, 6,  "timbangan"),
 "prisoner":     (23, 52, 19, 76, 38, 58, 5, 7,  "borgol"),
 "petugas":      (22, 50, 18, 71, 40, 54, 5, 8,  "buku"),
 "pemuja":       (23, 49, 15, 77, 39, 51, 5, 12, "lonceng"),
 "tahanan2":     (22, 51, 16, 74, 41, 55, 5, 8,  "perban"),
 "pendengar":    (24, 49, 17, 72, 43, 52, 5, 7,  "kabel"),
}
# geometri lengan terkapar frame29 per kind:
# (bahu_x,bahu_y, siku_x,siku_y, tangan_x,tangan_y, panjang_jari, tebal, gaya)
ARM29 = {
 "guard":        (58, 72, 66, 90, 60, 106, 6, 11, "pauldron"),
 "cultist":      (56, 70, 68, 92, 62, 108, 9, 7,  "cakar"),
 "boss":         (60, 70, 70, 88, 62, 104, 8, 13, "membran"),
 "wraith":       (54, 72, 66, 94, 58, 110, 9, 8,  "compang"),
 "sela_wraith":  (57, 74, 65, 92, 60, 107, 7, 8,  "rantai"),
 "sipir":        (59, 72, 67, 89, 61, 105, 6, 11, "tali_perisai"),
 "sipir_isolasi":(58, 74, 66, 91, 60, 106, 6, 12, "bantalan"),
 "sipir_sumur":  (57, 72, 68, 90, 62, 107, 7, 9,  "tali_basah"),
 "penakar":      (55, 70, 64, 90, 60, 106, 10, 6, "timbangan"),
 "prisoner":     (57, 74, 65, 93, 59, 108, 7, 7,  "borgol"),
 "petugas":      (58, 72, 66, 90, 61, 106, 6, 8,  "buku"),
 "pemuja":       (56, 71, 67, 92, 60, 108, 7, 12, "lonceng"),
 "tahanan2":     (57, 73, 65, 91, 60, 107, 7, 8,  "perban"),
 "pendengar":    (56, 71, 65, 90, 61, 106, 8, 7,  "kabel"),
}
# badan pose unik per kind: (lebar_bahu, y_bahu, lebar_pinggang, motif)
BODY = {
 "guard": (30, 46, 20, "salib"), "cultist": (24, 44, 15, "mata"),
 "boss": (34, 43, 24, "iga"), "wraith": (27, 45, 16, "panji"),
 "sela_wraith": (23, 46, 14, "rantai"), "sipir": (29, 46, 20, "lempeng"),
 "sipir_isolasi": (28, 47, 21, "bantalan"), "sipir_sumur": (28, 45, 19, "tali"),
 "penakar": (25, 44, 15, "timbangan"), "prisoner": (24, 48, 16, "borgol"),
 "petugas": (25, 46, 16, "buku"), "pemuja": (26, 45, 16, "lilin"),
 "tahanan2": (24, 47, 15, "perban"), "pendengar": (26, 45, 17, "kumparan"),
}


def seg(d, p, q, w, fill):
    d.line([p, q], fill=fill, width=w)
    d.ellipse([p[0] - w // 2, p[1] - w // 2, p[0] + w // 2, p[1] + w // 2],
              fill=fill)
    d.ellipse([q[0] - w // 2, q[1] - w // 2, q[0] + w // 2, q[1] + w // 2],
              fill=fill)


def arm_ornament(d, gaya, siku, ujung, ac, dk, md):
    """Ornamen lengan khas kind di sepanjang forearm siku->ujung."""
    ex, ey = siku; ux, uy = ujung
    if gaya == "pauldron":
        d.ellipse([ex - 9, ey - 16, ex + 9, ey + 2], fill=md, outline=INK)
        d.line([ex - 7, ey - 8, ex + 7, ey - 8], fill=ac, width=2)
    elif gaya == "cakar":
        for i in range(3):
            fx = ux - 4 + i * 4
            d.line([fx, uy + 3, fx + (i - 1) * 3, uy + 11], fill=BONE, width=2)
    elif gaya == "membran":
        d.polygon([(ex, ey), (ux, uy), (ex - 8, ey + 18)], fill=dk)
        for i in range(3):
            d.line([ux - 5 + i * 5, uy + 4, ux - 7 + i * 6, uy + 13],
                   fill=BONE, width=2)
    elif gaya == "compang":
        for i in range(4):
            t = i / 3.0
            px, py = ex + (ux - ex) * t, ey + (uy - ey) * t
            d.polygon([(px - 3, py), (px + 3, py), (px, py + 10 + i * 2)],
                      fill=dk)
    elif gaya == "rantai":
        for i in range(4):
            t = i / 3.0
            px, py = ex + (ux - ex) * t, ey + (uy - ey) * t
            d.ellipse([px - 4, py - 4, px + 4, py + 4], outline=ac, width=2)
    elif gaya == "tali_perisai":
        d.line([ex - 5, ey - 4, ux + 4, uy + 5], fill=ac, width=3)
        d.rectangle([ex - 3, ey - 3, ex + 3, ey + 3], fill=BONE)
    elif gaya == "bantalan":
        for i in range(3):
            t = 0.2 + i * 0.3
            px, py = ex + (ux - ex) * t, ey + (uy - ey) * t
            d.line([px - 6, py, px + 6, py], fill=INK, width=2)
            d.rectangle([px - 2, py - 2, px + 2, py + 2], fill=ac)
    elif gaya == "tali_basah":
        for i in range(4):
            t = i / 3.0
            px, py = ex + (ux - ex) * t, ey + (uy - ey) * t
            d.line([px - 5, py - 3, px + 5, py + 3], fill=ac, width=2)
        d.arc([ux - 6, uy + 2, ux + 6, uy + 14], 0, 180, fill=BONE, width=2)
    elif gaya == "timbangan":
        d.line([ux - 10, uy - 8, ux + 10, uy - 8], fill=ac, width=2)
        d.line([ux - 10, uy - 8, ux - 10, uy - 2], fill=ac, width=1)
        d.line([ux + 10, uy - 8, ux + 10, uy - 2], fill=ac, width=1)
        d.ellipse([ux - 3, uy + 4, ux + 3, uy + 10], fill=ac, outline=INK)
    elif gaya == "borgol":
        d.ellipse([ux - 7, uy - 7, ux + 7, uy + 7], outline=ac, width=3)
        d.line([ux, uy + 7, ux - 3, uy + 14], fill=ac, width=2)
    elif gaya == "buku":
        d.rectangle([ex - 8, ey - 2, ex + 2, ey + 12], fill=md, outline=INK)
        d.line([ex - 6, ey + 3, ex, ey + 3], fill=BONE, width=2)
        d.line([ex - 6, ey + 7, ex, ey + 7], fill=BONE, width=2)
    elif gaya == "lonceng":
        d.polygon([(ex - 4, ey - 6), (ux - 9, uy + 8), (ux + 9, uy + 8),
                   (ex + 6, ey - 4)], fill=md)
        d.line([ux - 4, uy + 8, ux - 4, uy + 14], fill=BONE, width=3)
        d.line([ux + 3, uy + 8, ux + 3, uy + 12], fill=BONE, width=2)
    elif gaya == "perban":
        for i in range(4):
            t = i / 3.0
            px, py = ex + (ux - ex) * t, ey + (uy - ey) * t
            d.line([px - 6, py + 4, px + 6, py - 4], fill=BONE, width=3)
    elif gaya == "kabel":
        for i in range(3):
            t = 0.25 + i * 0.25
            px, py = ex + (ux - ex) * t, ey + (uy - ey) * t
            d.ellipse([px - 6, py - 5, px + 6, py + 5], outline=ac, width=2)


def arm_layer(kind, mode):
    layer = Image.new("RGBA", (FW, FH), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    dk, md, ac = cols(kind)
    if kind == "dog":
        if mode == "recover2":  # kaki depan terangkat tinggi bercakar
            seg(d, (64, 80), (78, 74), 10, md)
            seg(d, (78, 74), (86, 88), 8, dk)
            for i in range(3):
                d.line([84 + i * 3, 90, 88 + i * 3, 97], fill=BONE, width=2)
            d.line([70, 72, 80, 66], fill=BLOOD, width=2)
        else:  # kaki depan terkapar melengkung, cakar menghadap lantai
            seg(d, (56, 102), (74, 108), 10, md)
            seg(d, (74, 108), (88, 104), 8, dk)
            for i in range(3):
                d.line([86 + i * 3, 102, 90 + i * 3, 108], fill=BONE, width=2)
        return layer
    if mode == "recover2":
        bx, by, ex, ey, fx, fy, r, w, gaya = ARM28[kind]
        seg(d, (bx, by), (ex, ey), w, dk)            # upper arm khas
        seg(d, (ex, ey), (fx, fy), max(5, w - 2), md)  # forearm diagonal
        d.line([ex + 2, ey - 2, fx - 2, fy + 2], fill=RIM, width=2)
        arm_ornament(d, gaya, (ex, ey), (fx, fy), ac, dk, md)
        d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=BONE, outline=INK)
        d.line([fx - r + 2, fy - 1, fx + r - 2, fy - 1], fill=INK, width=2)
        d.rectangle([fx - r - 3, fy + r - 2, fx - r + 4, fy + r + 5], fill=ac)
    else:
        bx, by, ex, ey, hx, hy, fl, w, gaya = ARM29[kind]
        seg(d, (bx, by), (ex, ey), w, dk)
        seg(d, (ex, ey), (hx, hy), max(5, w - 2), md)
        d.line([bx + 2, by + 4, ex - 2, ey - 2], fill=BLOOD, width=2)
        arm_ornament(d, gaya, (ex, ey), (hx, hy), ac, dk, md)
        # tangan terbuka; jari berhenti sebelum zona prop (x>=68)
        d.ellipse([hx - 7, hy - 5, hx + 7, hy + 6], fill=BONE, outline=INK)
        for i, dx in enumerate((-5, -2, 1, 4)):
            d.line([hx + dx, hy + 4, min(67, hx + dx + (i - 1)),
                    hy + 4 + fl], fill=BONE, width=2)
        for hx2 in (30, 44, 58):  # takik hem robek
            d.polygon([(hx2, 112), (hx2 + 6, 112), (hx2 + 3, 104)], fill=INK)
    return layer


def body_layer(kind, mode):
    """Mantel bahu + baji torso + motif dada khas kind (pose unik)."""
    layer = Image.new("RGBA", (FW, FH), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    dk, md, ac = cols(kind)
    if kind == "dog":
        if mode == "recover2":  # dada tegak, iga + duri punggung naik
            d.polygon([(56, 64), (84, 62), (88, 80), (60, 86)], fill=md)
            for i in range(4):
                d.arc([58 + i * 7, 66, 70 + i * 7, 88], 300, 80,
                      fill=BONE, width=2)
            for i in range(4):
                d.polygon([(56 + i * 8, 64), (60 + i * 8, 52),
                           (64 + i * 8, 64)], fill=dk)
        else:  # badan amblas, iga menyebar, duri rebah
            d.polygon([(54, 78), (86, 76), (90, 94), (58, 100)], fill=dk)
            for i in range(4):
                d.arc([56 + i * 8, 78, 70 + i * 8, 100], 300, 80,
                      fill=BONE, width=2)
            for i in range(4):
                d.polygon([(54 + i * 9, 78), (66 + i * 9, 70),
                           (62 + i * 9, 80)], fill=md)
        return layer
    sw, sy, ww, motif = BODY[kind]
    cx = 48
    if mode == "recover2":
        # mantel bahu tegak ramping + baji sisi torso (interior utuh)
        d.polygon([(cx - sw, sy + 12), (cx - sw + 7, sy - 2),
                   (cx + sw - 7, sy - 2), (cx + sw, sy + 12),
                   (cx + ww, sy + 20), (cx - ww, sy + 20)], fill=md,
                  outline=INK)
        d.polygon([(cx - sw, sy + 12), (cx - ww, sy + 20),
                   (cx - ww + 3, sy + 46), (cx - sw + 5, sy + 40)], fill=dk)
        d.polygon([(cx + sw, sy + 12), (cx + ww, sy + 20),
                   (cx + ww - 3, sy + 46), (cx + sw - 5, sy + 40)], fill=dk)
        d.line([cx - sw + 4, sy + 6, cx + sw - 4, sy + 6], fill=RIM, width=2)
        my = sy + 26
    else:
        # bahu amblas asimetris (kanan layar lebih turun) + baji terpilin
        d.polygon([(cx - sw, sy + 18), (cx - sw + 7, sy + 4),
                   (cx + sw - 5, sy + 10), (cx + sw, sy + 26),
                   (cx + ww, sy + 30), (cx - ww, sy + 24)],
                  fill=dk, outline=INK)
        d.polygon([(cx - sw, sy + 18), (cx - ww, sy + 24),
                   (cx - ww + 4, sy + 48), (cx - sw + 6, sy + 42)], fill=md)
        d.polygon([(cx + sw, sy + 26), (cx + ww, sy + 30),
                   (cx + ww - 2, sy + 50), (cx + sw - 4, sy + 46)], fill=md)
        d.line([cx - ww, sy + 34, cx + ww, sy + 22], fill=BLOOD, width=2)
        my = sy + 34
    # dither retro di mantel (pola papan catur renggang, deterministik)
    for yy in range(sy, sy + 20, 4):
        for xx in range(cx - sw + 4, cx + sw - 3, 8):
            if ((xx + yy) // 4) % 2 == 0:
                d.point((xx, yy), fill=INK)
    # motif dada khas kind
    if motif == "salib":
        d.rectangle([cx - 3, my - 8, cx + 3, my + 14], fill=BLOOD)
        d.rectangle([cx - 10, my - 2, cx + 10, my + 4], fill=BLOOD)
    elif motif == "mata":
        d.ellipse([cx - 11, my - 6, cx + 11, my + 8], fill=BONE, outline=INK)
        d.ellipse([cx - 4, my - 3, cx + 4, my + 5], fill=BLOOD)
    elif motif == "iga":
        for i in range(4):
            d.arc([cx - 16, my - 8 + i * 6, cx + 16, my + 8 + i * 6],
                  20, 160, fill=BONE, width=2)
    elif motif == "panji":
        d.polygon([(cx - 8, my - 9), (cx + 10, my - 4), (cx + 4, my + 12),
                   (cx - 8, my + 8)], fill=ac)
        d.line([cx - 8, my - 9, cx - 8, my + 14], fill=BONE, width=2)
    elif motif == "rantai":
        for i in range(4):
            d.ellipse([cx - 14 + i * 8, my - 4, cx - 6 + i * 8, my + 6],
                      outline=ac, width=2)
    elif motif == "lempeng":
        d.rectangle([cx - 13, my - 9, cx + 13, my + 13], fill=md, outline=ac)
        d.line([cx - 13, my + 2, cx + 13, my + 2], fill=INK, width=2)
    elif motif == "bantalan":
        for i in range(3):
            d.rectangle([cx - 14, my - 8 + i * 8, cx + 14, my - 2 + i * 8],
                        fill=md, outline=INK)
    elif motif == "tali":
        for i in range(3):
            d.line([cx - 14, my - 6 + i * 8, cx + 14, my + 2 + i * 8],
                   fill=ac, width=3)
    elif motif == "timbangan":
        d.line([cx, my - 10, cx, my + 12], fill=ac, width=2)
        d.line([cx - 14, my - 6, cx + 14, my - 6], fill=ac, width=2)
        d.arc([cx - 18, my - 6, cx - 10, my + 4], 0, 180, fill=BONE, width=2)
        d.arc([cx + 10, my - 6, cx + 18, my + 4], 0, 180, fill=BONE, width=2)
    elif motif == "borgol":
        d.ellipse([cx - 12, my - 6, cx - 2, my + 6], outline=ac, width=3)
        d.ellipse([cx + 2, my - 6, cx + 12, my + 6], outline=ac, width=3)
    elif motif == "buku":
        d.rectangle([cx - 11, my - 9, cx + 11, my + 13], fill=BONE,
                    outline=INK)
        for i in range(3):
            d.line([cx - 8, my - 4 + i * 6, cx + 8, my - 4 + i * 6],
                   fill=INK, width=2)
    elif motif == "lilin":  # lilin padam, leleh krem, TANPA nyala
        d.rectangle([cx - 4, my - 8, cx + 4, my + 12], fill=BONE, outline=INK)
        d.line([cx, my - 12, cx, my - 8], fill=INK, width=2)
        d.line([cx - 4, my - 2, cx - 7, my + 8], fill=BONE, width=3)
    elif motif == "perban":
        for i in range(3):
            d.line([cx - 14, my + 8 - i * 7, cx + 14, my - 6 - i * 2],
                   fill=BONE, width=4)
    elif motif == "kumparan":
        for i in range(3):
            d.ellipse([cx - 12 + i * 3, my - 8 + i * 3, cx + 12 - i * 3,
                       my + 10 - i * 3], outline=ac, width=2)
    return layer


def compose156(src, kind, mode):
    out = v154.compose(src, kind, mode)
    out.alpha_composite(body_layer(kind, mode))
    out.alpha_composite(arm_layer(kind, mode))
    return out


def frame_of(im, idx):
    return im.crop((idx * FW, 0, idx * FW + FW, FH))


def process_sheet(kind):
    path = os.path.join(ART, kind + "_v145_sheet.png")
    im = Image.open(path).convert("RGBA")
    assert im.width == 30 * FW, (kind, im.size)
    rec, death = frame_of(im, 23), frame_of(im, 26)
    old28 = v155.compose155(rec, kind, "recover2")
    old29 = v155.compose155(death, kind, "death2")
    new28 = compose156(rec, kind, "recover2")
    new29 = compose156(death, kind, "death2")
    assert compose156(rec, kind, "recover2").tobytes() == new28.tobytes()
    assert compose156(death, kind, "death2").tobytes() == new29.tobytes()
    im.paste(new28, (28 * FW, 0)); im.paste(new29, (29 * FW, 0))
    im.save(path)

    def diff(a, b):
        return sum(1 for p, q in zip(a.getdata(), b.getdata()) if p != q)
    battle = [18, 19, 20, 21, 22, 23, 28, 24, 25, 26, 29, 27]
    hashes = [hashlib.sha256(frame_of(im, i).tobytes()).hexdigest()[:12]
              for i in battle]
    assert len(set(hashes)) == 12, (kind, hashes)
    return {"diff28_vs_v155": diff(new28, old28),
            "diff29_vs_v155": diff(new29, old29),
            "arm28_hash": hashlib.sha256(
                arm_layer(kind, "recover2").tobytes()).hexdigest()[:12],
            "arm29_hash": hashlib.sha256(
                arm_layer(kind, "death2").tobytes()).hexdigest()[:12],
            "body28_hash": hashlib.sha256(
                body_layer(kind, "recover2").tobytes()).hexdigest()[:12],
            "body29_hash": hashlib.sha256(
                body_layer(kind, "death2").tobytes()).hexdigest()[:12],
            "battle_hashes12": hashes}


def process_mask(kind):
    base = v146.SHEET[kind]
    path = os.path.join(MASK, kind + "_battle_mask.png")
    mask = Image.open(path).convert("RGBA")
    assert mask.width == 30 * FW, (kind, mask.size)
    sheet = Image.open(os.path.join(
        ART, base + "_v145_sheet.png")).convert("RGBA")
    limbs = v146.LIMBS[kind]
    qa = {}
    for idx, src_idx, mode in ((28, 23, "recover2"), (29, 26, "death2")):
        warped = v154.warp(frame_of(mask, src_idx), base, mode)
        spr = frame_of(sheet, idx)
        wp, sp = warped.load(), spr.load()

        def paint(layer, lid):
            if lid not in limbs:
                return 0
            code = ((limbs.index(lid) + 1) * 24, 0, 0, 255)
            lp = layer.load(); n = 0
            for y in range(FH):
                for x in range(FW):
                    if lp[x, y][3] > 128 and sp[x, y][3] > 128 and y < 118:
                        wp[x, y] = code; n += 1
            return n
        body_px = paint(body_layer(base, mode), "torso")
        arm = ("kaki_depan_kanan" if base == "dog" else "tangan_kanan") \
            if mode == "recover2" else \
            ("kaki_depan_kiri" if base == "dog" else "tangan_kiri")
        arm_px = paint(arm_layer(base, mode), arm)
        special_px = 0
        if mode == "death2" and base in v155.FALLEN_SPECIAL:
            lid = v155.FALLEN_SPECIAL[base]
            assert lid in limbs, (kind, lid)
            code = ((limbs.index(lid) + 1) * 24, 0, 0, 255)
            acc = v154.accents(base, "death2").load()
            for y in range(116):  # kolam darah y>=116 bukan anggota
                for x in range(FW):
                    if acc[x, y][3] > 128:
                        wp[x, y] = code; special_px += 1
        covered = total = 0
        for y in range(FH):
            for x in range(FW):
                if sp[x, y][3] <= 128 or y >= 118:
                    continue
                total += 1
                if wp[x, y][3] <= 128:
                    lid = (v146.classify_dog(src_idx, x, y) if base == "dog"
                           else v146.classify_biped(kind, src_idx, x, y))
                    if lid is None or lid not in limbs:
                        lid = "torso" if "torso" in limbs else limbs[0]
                    wp[x, y] = ((limbs.index(lid) + 1) * 24, 0, 0, 255)
                covered += 1
        if mode == "death2" and base in v155.FALLEN_SPECIAL:
            code_r = (limbs.index(v155.FALLEN_SPECIAL[base]) + 1) * 24
            special_px = sum(1 for y in range(116) for x in range(FW)
                             if wp[x, y][3] > 128 and wp[x, y][0] == code_r)
        mask.paste(warped, (idx * FW, 0))
        qa["frame" + str(idx)] = {
            "covered": covered, "total": total,
            "cover_pct": round(100.0 * covered / max(1, total), 2),
            "special_px": special_px, "arm_px": arm_px, "body_px": body_px,
            "special_id": v155.FALLEN_SPECIAL.get(base, "") if idx == 29 else ""}
        assert arm_px > 60 and body_px > 200, (kind, idx, arm_px, body_px)
        if idx == 29 and base in v155.FALLEN_SPECIAL:
            assert special_px > 40, (kind, special_px)
    mask.save(path)
    qa["size"] = list(mask.size)
    return qa


def font(sz):
    try:
        return ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)
    except Exception:
        return ImageFont.load_default()


def main():
    qa = {"sheets": {}, "mask": {}}
    for kind in FOE:
        qa["sheets"][kind] = process_sheet(kind)
        s = qa["sheets"][kind]
        print(kind, s["diff28_vs_v155"], s["diff29_vs_v155"],
              s["arm28_hash"], s["body28_hash"])
        assert s["diff28_vs_v155"] > 200 and s["diff29_vs_v155"] > 200, kind
    for key in ("arm28_hash", "arm29_hash", "body28_hash", "body29_hash"):
        vals = [qa["sheets"][k][key] for k in FOE]
        assert len(set(vals)) == len(FOE), (key, vals)  # khas per kind
    qa["unik_per_kind"] = {k: len({qa["sheets"][x][k] for x in FOE})
                           for k in ("arm28_hash", "arm29_hash",
                                     "body28_hash", "body29_hash")}
    for kind in v146.LIMBS:
        qa["mask"][kind] = process_mask(kind)
        m = qa["mask"][kind]
        print(kind, "mask29 special", m["frame29"]["special_id"],
              m["frame29"]["special_px"], "arm28/29",
              m["frame28"]["arm_px"], m["frame29"]["arm_px"], "body28/29",
              m["frame28"]["body_px"], m["frame29"]["body_px"], "cover",
              m["frame28"]["cover_pct"], m["frame29"]["cover_pct"])
    cols_f = [(23, "RECOVER"), (28, "RECOVER2 KHAS"),
              (26, "DEATH"), (29, "DEATH2 KHAS"), (27, "DEATH3")]
    cw, ch = 170, 168
    sheet = Image.new("RGB", (len(cols_f) * cw + 110, len(FOE) * ch),
                      (8, 10, 6))
    d = ImageDraw.Draw(sheet)
    for r, kind in enumerate(FOE):
        im = Image.open(os.path.join(
            ART, kind + "_v145_sheet.png")).convert("RGBA")
        d.text((8, r * ch + 70), kind.upper(), fill=(217, 207, 180),
               font=font(15))
        for c, (f, label) in enumerate(cols_f):
            fr = frame_of(im, f).resize((120, 160), Image.NEAREST)
            x = 110 + c * cw
            sheet.paste(fr, (x + 12, r * ch + 4), fr)
            if r == 0:
                d.text((x + 12, 4), label, fill=(255, 200, 120),
                       font=font(12))
    sheet.save(os.path.join(QC, "karakter-v156.png"))
    seq = [(21, "CONTACT"), (23, "RECOVER"),
           (28, "RECOVER2 LENGAN+BADAN KHAS KIND"), (18, "STANCE"),
           (24, "HIT"), (26, "DEATH"), (29, "DEATH2 AMBLAS KHAS KIND"),
           (27, "DEATH3")]
    gif = []
    for f, label in seq:
        canvas = Image.new("RGB", (760, 330), (10, 13, 8))
        gd = ImageDraw.Draw(canvas)
        gd.text((18, 10), "POSE KHAS v156 - " + label,
                fill=(236, 226, 196), font=font(19))
        for ci, kind in enumerate(("guard", "boss", "cultist", "dog")):
            im = Image.open(os.path.join(
                ART, kind + "_v145_sheet.png")).convert("RGBA")
            fr = frame_of(im, f).resize((144, 192), Image.NEAREST)
            x = 30 + ci * 180
            canvas.paste(fr, (x, 70), fr)
            gd.text((x + 30, 272), kind.upper(), fill=(217, 207, 180),
                    font=font(15))
        gif.append(canvas)
    gif[0].save(os.path.join(QC, "animasi-pose-v156.gif"),
                save_all=True, append_images=gif[1:], duration=600, loop=0)
    json.dump(qa, open(os.path.join(QC, "qa-v156.json"), "w"), indent=1)
    print("QC v156 ok; lengan+badan khas per kind, idempoten")


if __name__ == "__main__":
    main()
