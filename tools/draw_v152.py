#!/usr/bin/env python3
"""Penjara Tudor v152 siklus 9: GEOMETRI ALPHA samping/belakang khas
per kind + mask sinkron + wajah per FRAME animasi battle.

Audit v151 jujur: motif samping/belakang berubah tapi alpha siluet
samping/belakang masih geometri yang sama; wajah hanya per kelas pose
(depan/samping/belakang), bukan per frame.

v152:
1. Frame SAMPING (foe 1-8 + battle windup/contact 19-22; party
   samping) dan BELAKANG (foe 9-13; party belakang) mendapat
   protrusi alpha khas per kind digambar di belakang sprite +
   takik hem terukir: plume menyapu+tabard runcing guard, tudung
   runcing ke depan+ekor jubah cultist, sayap cakar+tanduk boss,
   shred kabut menjuntai wraith, air terjun rambut Sela wraith,
   lempeng perisai depan sipir, punuk bantalan isolasi, brim lebar
   +ember sumur, balok neraca penakar, punuk+bola borgol tahanan,
   tas arsip petugas, halo lilin pemuja, ekor perban tahanan2,
   corong telinga pendengar, sengat ekor terangkat anjing; party
   ekor duster Hero, massa rambut Sela, bahu lempeng Bram, tudung
   runcing Garam. Belakang: versi simetris khas (sayap dua sisi,
   brim, balok, corong dua sisi, dst).
2. Mask limb DIREGENERASI dari alpha baru (klasifikasi v146) untuk
   13 kind bermask — piksel alpha baru terbaca limb, highlight
   terang/redup persis bentuk tanpa bulat tetap sejajar gambar.
3. assets/art/face_v152_sheet.png 108x560: 3 emosi x 20 baris
   (frame battle 18-27 biped + 18-27 anjing). Tiap frame beda:
   stance netral-emosi, windup alis turun, windup2 alis+urat,
   contact gigi, contact2 gigi+streak, recover panting, hit
   squint, hit2 mata tutup+darah, death mata tutup+selubung,
   death3 mata X+selubung pekat. Semua 60 sel hash beda (assert).
Palet horror dark retro dithered hitam/hijau kekuningan busuk/
merah darah/krem tulang, orisinal.
IDEMPOTEN: bentuk deterministik dari kind+kelas frame; tool jalan
dua kali di memori, assert jalan kedua 0 piksel.
"""
import os, json, sys, hashlib
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
MASK = os.path.join(REPO, "assets/mask")
QC = os.path.join(REPO, "qc/v152-after")
os.makedirs(QC, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, "tools"))
from draw_v149 import COL, FOE, PARTY, C
import draw_v146 as v146
import draw_v151 as v151

INK = (8, 10, 6, 255); BONE = (190, 180, 148, 255)
BLOOD = (150, 28, 40, 255); BLOOD_D = (84, 12, 20, 255)


def cols(kind):
    dk, md, ac = [C(c) for c in COL[kind]]
    ac = tuple(min(v, 168) for v in ac[:3]) + (255,)
    return dk, md, ac


class Pen:
    """Koordinat unit foe (cx=0, y 0..128) -> frame nyata."""
    def __init__(self, d, cx, sx, sy):
        self.d, self.cx, self.sx, self.sy = d, cx, sx, sy

    def p(self, dx, y):
        return (self.cx + dx * self.sx, y * self.sy)

    def poly(self, pts, fill, outline=INK):
        self.d.polygon([self.p(x, y) for x, y in pts], fill=fill,
                       outline=outline)

    def line(self, pts, fill, w=3):
        self.d.line([self.p(x, y) for x, y in pts], fill=fill,
                    width=max(2, int(w * self.sx)))

    def rect(self, x0, y0, x1, y1, fill, outline=INK):
        self.d.rectangle([self.p(x0, y0), self.p(x1, y1)], fill=fill,
                         outline=outline)

    def ellipse(self, x0, y0, x1, y1, fill, outline=INK):
        self.d.ellipse([self.p(x0, y0), self.p(x1, y1)], fill=fill,
                       outline=outline)


def side_shapes(pen, kind):
    dk, md, ac = cols(kind)
    if kind == "guard":  # plume menyapu belakang + spike bahu + tabard runcing
        pen.poly([(-2, 10), (-24, 2), (-16, 18), (-2, 20)], BLOOD)
        pen.poly([(-14, 36), (-36, 44), (-14, 56)], md)
        pen.poly([(-14, 80), (-30, 114), (-4, 114)], dk)
        pen.line([(-20, 6), (-12, 16)], BLOOD_D, 3)
    elif kind == "cultist":  # tudung runcing ke depan + ekor jubah + lengan runcing
        pen.poly([(-4, 18), (16, 0), (18, 28)], dk)
        pen.poly([(-12, 66), (-34, 116), (-4, 116)], dk)
        pen.poly([(12, 56), (32, 80), (10, 86)], md)
        pen.line([(8, 8), (14, 24)], ac, 2)
    elif kind == "boss":  # sayap cakar belakang + tanduk depan + ekor jubah
        pen.poly([(-10, 34), (-40, 14), (-30, 48), (-40, 66), (-12, 62)], dk)
        pen.poly([(4, 16), (26, 2), (16, 26)], BONE)
        pen.poly([(-10, 78), (-28, 118), (-2, 114)], BLOOD_D)
        pen.line([(-34, 22), (-22, 52)], BLOOD, 3)
    elif kind == "wraith":  # shred kabut menjuntai belakang + tudung runcing
        for i, (x0, ln) in enumerate(((-30, 96), (-22, 112), (-14, 88))):
            pen.poly([(x0, 40), (x0 + 8, 40), (x0 + 3, ln)], md if i % 2 else dk)
        pen.poly([(-6, 16), (-24, 4), (-14, 28)], dk)
    elif kind == "sela_wraith":  # air terjun rambut + ekor rantai
        pen.poly([(-8, 10), (-28, 28), (-24, 92), (-10, 74)], dk)
        for i in range(4):
            pen.line([(-24 + i * 4, 30), (-22 + i * 4, 86)], md, 2)
        pen.line([(-14, 84), (-30, 104), (-20, 116)], ac, 3)
    elif kind == "sipir":  # lempeng perisai depan + crest belakang
        pen.poly([(16, 42), (34, 50), (34, 98), (16, 106)], md)
        pen.poly([(-4, 12), (-24, 6), (-16, 24)], dk)
        pen.line([(24, 52), (24, 96)], ac, 3)
    elif kind == "sipir_isolasi":  # punuk bantalan belakang + kerah tebal
        pen.poly([(-10, 32), (-32, 46), (-28, 88), (-10, 96)], md)
        pen.rect(-20, 26, 14, 38, dk)
        pen.line([(-28, 52), (-14, 84)], dk, 3)
        pen.line([(-14, 52), (-28, 84)], dk, 3)
    elif kind == "sipir_sumur":  # brim lebar + ember samping
        pen.poly([(-28, 20), (28, 14), (30, 24), (-26, 28)], dk)
        pen.poly([(14, 76), (34, 82), (30, 110), (12, 106)], md)
        pen.line([(16, 76), (24, 62), (32, 82)], ac, 3)
    elif kind == "penakar":  # balok neraca di bahu + panci + ekor jas
        pen.line([(-32, 32), (30, 24)], ac, 4)
        for ex in (-32, 30):
            pen.poly([(ex - 8, 44), (ex + 8, 44), (ex, 36)], BONE)
            pen.line([(ex, 28), (ex - 7, 44)], ac, 2)
            pen.line([(ex, 28), (ex + 7, 44)], ac, 2)
        pen.poly([(-12, 76), (-28, 114), (-4, 112)], dk)
    elif kind == "prisoner":  # punuk + bola borgol di belakang kaki
        pen.poly([(-10, 34), (-30, 50), (-24, 82), (-10, 88)], md)
        pen.ellipse(-38, 96, -18, 116, dk)
        pen.line([(-18, 92), (-28, 98)], ac, 3)
    elif kind == "petugas":  # tas arsip kotak belakang + cap peak depan
        pen.rect(-34, 58, -14, 92, md)
        pen.rect(-34, 58, -14, 68, dk)
        pen.poly([(6, 16), (28, 20), (10, 26)], dk)
        pen.line([(-30, 76), (-18, 76)], BONE, 2)
    elif kind == "pemuja":  # halo lilin runcing + ekor jubah
        for i, dx in enumerate(range(-18, 20, 9)):
            pen.poly([(dx - 4, 18), (dx + 4, 18), (dx, 0 if i % 2 else 6)],
                     ac if i % 2 else BONE)
        pen.poly([(-12, 70), (-32, 116), (-4, 114)], dk)
    elif kind == "tahanan2":  # ekor perban menjuntai belakang
        pen.poly([(-12, 40), (-34, 66), (-26, 72), (-10, 54)], BONE)
        pen.poly([(-12, 62), (-32, 94), (-24, 98), (-10, 76)], BONE)
        pen.poly([(-4, 12), (-20, 4), (-14, 22)], BONE)
    elif kind == "pendengar":  # corong telinga besar belakang
        pen.poly([(-10, 22), (-38, 8), (-34, 40), (-10, 38)], md)
        pen.ellipse(-38, 12, -24, 38, dk)
        pen.poly([(-12, 78), (-30, 114), (-4, 114)], dk)
    elif kind == "dog":  # sengat ekor terangkat + telinga runcing + surai dada
        pen.poly([(-30, 66), (-46, 34), (-36, 30), (-24, 58)], md)
        pen.poly([(-46, 34), (-50, 20), (-38, 28)], BONE)
        pen.poly([(22, 52), (30, 36), (36, 54)], dk)
        pen.poly([(26, 70), (42, 84), (26, 96)], md)
    elif kind == "hero":  # brim topi + ekor duster
        pen.poly([(-22, 18), (24, 14), (26, 22), (-20, 26)], dk)
        pen.poly([(-10, 72), (-30, 116), (-2, 112)], dk)
        pen.line([(-24, 104), (-8, 108)], BLOOD, 3)
    elif kind == "sela":  # massa rambut belakang + ekor bintang
        pen.poly([(-8, 10), (-28, 30), (-24, 88), (-10, 70)], dk)
        pen.poly([(-24, 88), (-34, 106), (-16, 102)], md)
    elif kind == "bram":  # bahu lempeng raksasa + apron runcing
        pen.poly([(-14, 32), (-38, 40), (-34, 62), (-12, 60)], md)
        pen.poly([(10, 66), (28, 92), (8, 98)], dk)
    elif kind == "garam":  # tudung runcing ke depan + ekor hood
        pen.poly([(-4, 18), (18, 0), (16, 30)], dk)
        pen.poly([(-10, 60), (-28, 104), (-4, 108)], md)
        pen.poly([(0, 44), (8, 58), (0, 72), (-8, 58)], BONE)


def back_shapes(pen, kind):
    dk, md, ac = cols(kind)
    if kind == "guard":
        pen.poly([(-3, 14), (0, -2), (3, 14)], BLOOD)
        for s in (-1, 1):
            pen.poly([(s * 14, 34), (s * 38, 42), (s * 14, 56)], md)
        pen.poly([(-16, 84), (0, 118), (16, 84)], dk)
    elif kind == "cultist":
        pen.poly([(-10, 20), (0, -4), (10, 20)], dk)
        pen.poly([(-16, 60), (-38, 116), (-12, 116)], dk)
        pen.poly([(16, 60), (38, 116), (12, 116)], dk)
    elif kind == "boss":
        for s in (-1, 1):
            pen.poly([(s * 10, 32), (s * 42, 10), (s * 32, 46),
                      (s * 42, 64), (s * 12, 60)], dk)
            pen.poly([(s * 6, 14), (s * 24, 0), (s * 16, 24)], BONE)
        pen.poly([(-14, 80), (0, 120), (14, 80)], BLOOD_D)
    elif kind == "wraith":
        for i, x0 in enumerate((-36, -24, -12, 4, 16, 28)):
            pen.poly([(x0, 44), (x0 + 9, 44), (x0 + 4, 104 + (i % 3) * 8)],
                     md if i % 2 else dk)
        pen.poly([(-8, 16), (0, 0), (8, 16)], dk)
    elif kind == "sela_wraith":
        pen.poly([(-12, 8), (-30, 34), (-26, 96), (0, 82), (26, 96),
                  (30, 34), (12, 8)], dk)
        for i in range(5):
            pen.line([(-20 + i * 10, 30), (-18 + i * 10, 88)], md, 2)
    elif kind == "sipir":
        for s in (-1, 1):
            pen.poly([(s * 16, 42), (s * 36, 50), (s * 36, 100),
                      (s * 16, 108)], md)
        pen.poly([(-4, 12), (0, -2), (4, 12)], dk)
    elif kind == "sipir_isolasi":
        pen.poly([(-18, 30), (-38, 50), (-34, 96), (34, 96), (38, 50),
                  (18, 30)], md)
        pen.line([(-32, 56), (32, 90)], dk, 3)
        pen.line([(32, 56), (-32, 90)], dk, 3)
    elif kind == "sipir_sumur":
        pen.poly([(-34, 20), (34, 20), (36, 30), (-36, 30)], dk)
        for s in (-1, 1):
            pen.poly([(s * 18, 78), (s * 38, 84), (s * 34, 112),
                      (s * 16, 108)], md)
    elif kind == "penakar":
        pen.line([(-40, 30), (40, 30)], ac, 4)
        for ex in (-40, 40):
            pen.poly([(ex - 8, 48), (ex + 8, 48), (ex, 40)], BONE)
            pen.line([(ex, 30), (ex - 7, 48)], ac, 2)
            pen.line([(ex, 30), (ex + 7, 48)], ac, 2)
        pen.poly([(-14, 78), (0, 116), (14, 78)], dk)
    elif kind == "prisoner":
        pen.poly([(-12, 32), (-32, 52), (-26, 86), (-12, 90)], md)
        pen.ellipse(16, 96, 38, 118, dk)
        pen.line([(14, 92), (26, 98)], ac, 3)
    elif kind == "petugas":
        pen.rect(-36, 56, 36, 96, md)
        pen.rect(-36, 56, 36, 68, dk)
        pen.poly([(-16, 16), (16, 16), (20, 24), (-20, 24)], dk)
    elif kind == "pemuja":
        for i, dx in enumerate(range(-22, 24, 9)):
            pen.poly([(dx - 4, 18), (dx + 4, 18), (dx, 0 if i % 2 else 6)],
                     ac if i % 2 else BONE)
        pen.poly([(-16, 66), (-36, 116), (-10, 116)], dk)
        pen.poly([(16, 66), (36, 116), (10, 116)], dk)
    elif kind == "tahanan2":
        for s in (-1, 1):
            pen.poly([(s * 12, 42), (s * 36, 70), (s * 28, 76),
                      (s * 10, 56)], BONE)
            pen.poly([(s * 12, 64), (s * 34, 98), (s * 26, 102),
                      (s * 10, 78)], BONE)
    elif kind == "pendengar":
        for s in (-1, 1):
            pen.poly([(s * 10, 22), (s * 40, 6), (s * 36, 42),
                      (s * 10, 38)], md)
            pen.ellipse(min(s * 40, s * 26), 10, max(s * 40, s * 26), 40, dk)
        pen.poly([(-14, 78), (-32, 116), (-6, 116)], dk)
        pen.poly([(14, 78), (32, 116), (6, 116)], dk)
    elif kind == "dog":  # ridge duri punggung + sengat terangkat
        for i in range(6):
            x0 = -30 + i * 11
            pen.poly([(x0, 60), (x0 + 8, 60), (x0 + 4, 42)], BONE)
        pen.poly([(-30, 66), (-46, 34), (-36, 30), (-24, 58)], md)
        pen.poly([(-46, 34), (-50, 20), (-38, 28)], BONE)
    elif kind == "hero":
        pen.poly([(-26, 18), (26, 18), (28, 26), (-28, 26)], dk)
        pen.poly([(-14, 72), (-30, 118), (0, 110), (30, 118), (14, 72)], dk)
    elif kind == "sela":
        pen.poly([(-12, 8), (-30, 34), (-26, 98), (0, 84), (26, 98),
                  (30, 34), (12, 8)], dk)
        pen.poly([(0, 52), (5, 64), (16, 66), (5, 70), (0, 82),
                  (-5, 70), (-16, 66), (-5, 64)], BONE)
    elif kind == "bram":
        for s in (-1, 1):
            pen.poly([(s * 12, 30), (s * 40, 38), (s * 36, 64),
                      (s * 12, 62)], md)
        pen.poly([(-14, 76), (0, 114), (14, 76)], dk)
    elif kind == "garam":
        pen.poly([(-10, 20), (0, -4), (10, 20)], dk)
        pen.poly([(-14, 58), (-32, 108), (-8, 110)], md)
        pen.poly([(14, 58), (32, 108), (8, 110)], md)
        pen.poly([(0, 42), (9, 58), (0, 74), (-9, 58)], BONE)


def carve_hem(d, kind, cx, sx, sy):
    """Takik V hem terukir (alpha dihapus) untuk jubah compang."""
    if kind not in ("wraith", "sela_wraith", "cultist", "pemuja", "boss"):
        return
    for dx in (-18, -6, 6, 18):
        pts = [(cx + (dx - 5) * sx, 118 * sy), (cx + (dx + 5) * sx, 118 * sy),
               (cx + dx * sx, 102 * sy)]
        d.polygon(pts, fill=(0, 0, 0, 0))


DELTA = {}


def transform(fr, kind, cls, cx, sx, sy, idx=0):
    if cls is None:
        return 0
    before = fr.copy()
    layer = Image.new("RGBA", fr.size, (0, 0, 0, 0))
    pen = Pen(ImageDraw.Draw(layer), cx, sx, sy)
    if cls == "side":
        side_shapes(pen, kind)
    else:
        back_shapes(pen, kind)
    out = layer
    out.alpha_composite(fr)
    carve_hem(ImageDraw.Draw(out), kind, cx, sx, sy)
    fr.paste(out, (0, 0))
    bp, fp = before.load(), fr.load()
    changed = 0
    for y in range(fr.height):
        for x in range(fr.width):
            if bp[x, y] != fp[x, y]:
                changed += 1
            if idx >= 0 and bp[x, y][3] <= 128 < fp[x, y][3]:
                DELTA.setdefault(kind, []).append((idx, x, y, True))
            elif idx >= 0 and fp[x, y][3] <= 128 < bp[x, y][3]:
                DELTA.setdefault(kind, []).append((idx, x, y, False))
    return changed


def foe_class(idx):
    if idx in (1, 2, 3, 4, 5, 6, 7, 8, 19, 20, 21, 22):
        return "side"
    if idx in (9, 10, 11, 12, 13):
        return "back"
    return None


def party_class(idx):
    if idx in list(range(1, 13)) + [36, 37, 38, 39, 47]:
        return "side"
    if idx in range(23, 32):
        return "back"
    return None


def process(path, kind, fw, fh, cls_fn, cx, sx, sy):
    im = Image.open(path).convert("RGBA")
    n = im.width // fw
    alpha_before = {}
    for idx in range(n):
        fr = im.crop((idx * fw, 0, idx * fw + fw, fh))
        alpha_before[idx] = sum(1 for p in fr.getdata() if p[3] > 128)
    totals = []
    for run in range(2):
        total = 0
        for idx in range(n):
            fr = im.crop((idx * fw, 0, idx * fw + fw, fh))
            total += transform(fr, kind, cls_fn(idx), cx, sx, sy, idx) if run == 0 else transform(fr, kind, cls_fn(idx), cx, sx, sy, -1)
            im.paste(fr, (idx * fw, 0))
        totals.append(total)
    assert totals[1] == 0, (kind, totals)
    im.save(path)
    alpha_after = {}
    for idx in (1, 9, 18) if fw == 96 else (36, 23, 48):
        fr = im.crop((idx * fw, 0, idx * fw + fw, fh))
        alpha_after[idx] = sum(1 for p in fr.getdata() if p[3] > 128)
    return {"first": totals[0], "second": totals[1],
            "alpha_before": {str(k): alpha_before[k] for k in alpha_after},
            "alpha_after": {str(k): alpha_after[k] for k in alpha_after},
            "sha": hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]}


# ------------------------------------------------------------- wajah/frame
def face_cell152(d, ox, oy, expr, frame, dog):
    """frame battle 18..27; tiap frame modifier khas di atas v151."""
    ink = (8, 10, 6, 255); bone = (217, 207, 180, 255)
    blood = (180, 35, 48, 255); dark = (42, 20, 14, 255)
    side = frame in (19, 20, 21, 22)
    if dog:
        v151.face_cell151(d, ox, oy, expr, 3)
    else:
        v151.face_cell151(d, ox, oy, expr, 1 if side else 0)
    ex = ox + (24 if side else 18)  # pusat mata dominan
    if frame == 19:  # windup: alis turun miring
        d.line([ex - 9, oy + 7, ex + 8, oy + 11], fill=ink, width=4)
    elif frame == 20:  # windup2: alis lebih turun + urat dahi
        d.line([ex - 9, oy + 9, ex + 8, oy + 13], fill=ink, width=5)
        d.line([ex - 6, oy + 2, ex - 3, oy + 8], fill=blood, width=2)
        d.line([ex + 5, oy + 2, ex + 3, oy + 8], fill=blood, width=2)
    elif frame in (21, 22):  # contact: gigi rapat (+streak di 22)
        mx = ox + (26 if side else 18)
        d.rectangle([mx - 8, oy + 20, mx + 8, oy + 26], fill=dark)
        for dx in range(-7, 8, 4):
            d.polygon([(mx + dx, oy + 20), (mx + dx + 3, oy + 20),
                       (mx + dx + 1, oy + 24)], fill=bone)
        d.line([ex - 8, oy + 12, ex + 8, oy + 13], fill=blood, width=3)
        if frame == 22:
            d.line([ex + 6, oy + 13, ex + 8, oy + 22], fill=blood, width=3)
    elif frame == 23:  # recover: alis naik + mulut panting
        d.line([ex - 9, oy + 6, ex + 8, oy + 4], fill=ink, width=3)
        d.ellipse([ox + 14, oy + 20, ox + 24, oy + 27], fill=dark)
    elif frame == 24:  # hit: squint keras + bintang impact
        d.line([ex - 9, oy + 13, ex + 8, oy + 11], fill=ink, width=4)
        for dx, dy in ((-12, 4), (12, 4), (0, -2)):
            d.line([ex + dx, oy + 8 + dy, ex + dx + (4 if dx >= 0 else -4),
                    oy + 4 + dy], fill=bone, width=2)
    elif frame == 25:  # hit2: mata tutup + darah menetes
        d.arc([ex - 9, oy + 9, ex + 8, oy + 17], 10, 170, fill=ink, width=4)
        d.line([ex + 4, oy + 14, ex + 4, oy + 25], fill=blood, width=3)
        d.ellipse([ex + 1, oy + 24, ex + 8, oy + 28], fill=blood)
    elif frame in (26, 27):  # death: selubung dither + mata tutup/X
        step = 3 if frame == 26 else 2
        for yy in range(oy, oy + 28):
            for xx in range(ox, ox + 36):
                if (xx + yy) % step == 0:
                    d.point((xx, yy), fill=(6, 8, 5, 200))
        if frame == 26:
            d.arc([ex - 9, oy + 9, ex + 8, oy + 17], 10, 170, fill=ink, width=4)
            d.line([ox + 12, oy + 24, ox + 26, oy + 23], fill=ink, width=3)
        else:
            for s in (-1, 1):
                d.line([ex + s * 7 - 4, oy + 9, ex + s * 7 + 4, oy + 16],
                       fill=ink, width=3)
                d.line([ex + s * 7 + 4, oy + 9, ex + s * 7 - 4, oy + 16],
                       fill=ink, width=3)
            d.ellipse([ox + 14, oy + 20, ox + 24, oy + 27], fill=dark)


def make_face_sheet():
    im = Image.new("RGBA", (108, 560), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    hashes = {}
    for dog_i, dog in enumerate((False, True)):
        for fi, frame in enumerate(range(18, 28)):
            row = dog_i * 10 + fi
            for col, expr in enumerate(("MARAH", "LUKA", "TAKUT")):
                face_cell152(d, col * 36, row * 28, expr, frame, dog)
                cell = im.crop((col * 36, row * 28, col * 36 + 36,
                                row * 28 + 28))
                hashes[("anjing" if dog else "biped") + str(frame) + expr] = \
                    hashlib.sha256(cell.tobytes()).hexdigest()[:12]
    assert len(set(hashes.values())) == 60, "sel wajah harus 60 beda"
    im.save(os.path.join(ART, "face_v152_sheet.png"))
    return hashes


def regen_masks():
    """Mask sinkron alpha baru secara INKREMENTAL: piksel alpha baru
    diklasifikasi v146 (special non-prop kembali ke anggota dasar
    ala v147), piksel terukir dihapus dari mask. Mask special-persis
    v147 + anchor frame18 tidak disentuh."""
    qa = {}
    for kind in v146.LIMBS:
        base = v146.SHEET[kind]
        mask_path = os.path.join(MASK, kind + "_battle_mask.png")
        mask = Image.open(mask_path).convert("RGBA")
        mp = mask.load()
        limbs = v146.LIMBS[kind]
        added = carved = 0
        for idx, x, y, is_add in DELTA.get(base, []):
            if not is_add:
                if mp[idx * 96 + x, y][3] > 128:
                    carved += 1
                mp[idx * 96 + x, y] = (0, 0, 0, 0)
                continue
            lid = (v146.classify_dog(idx, x, y) if base == "dog"
                   else v146.classify_biped(kind, idx, x, y))
            if lid in v146.SPECIAL.get(kind, v146.SPECIAL.get(base, {})):
                if y >= 100:
                    lid = "kaki_kanan" if x < 48 else "kaki_kiri"
                elif x < 30:
                    lid = "tangan_kanan"
                elif x > 66:
                    lid = "tangan_kiri"
                elif y < 40:
                    lid = "kepala"
                else:
                    lid = "torso"
            if lid is None or lid not in limbs:
                continue
            if mp[idx * 96 + x, y][3] <= 128:
                added += 1
            mp[idx * 96 + x, y] = ((limbs.index(lid) + 1) * 24, 0, 0, 255)
        mask.save(mask_path)
        sheet = Image.open(os.path.join(
            ART, base + "_v145_sheet.png")).convert("RGBA")
        sp = sheet.load()
        uncovered = covered = 0
        for idx in range(18, 28):
            for y in range(128):
                for x in range(96):
                    if sp[idx * 96 + x, y][3] > 128:
                        if mp[idx * 96 + x, y][3] > 128:
                            covered += 1
                        else:
                            uncovered += 1
        qa[kind] = {"mask_added": added, "mask_carved": carved,
                    "battle_covered": covered,
                    "battle_uncovered_shadow": uncovered,
                    "cover_pct": round(100.0 * covered /
                                       max(1, covered + uncovered), 2)}
        print(kind, "mask sinkron +", added, "-", carved,
              qa[kind]["cover_pct"], "%")
    return qa


def font(sz):
    try:
        return ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)
    except Exception:
        return ImageFont.load_default()


def main():
    qa = {"changed": {}, "mask": {}, "face_hashes": {}}
    for kind in FOE:
        qa["changed"][kind] = process(
            os.path.join(ART, kind + "_v145_sheet.png"), kind, 96, 128,
            foe_class, 48, 1.0, 1.0)
        print(kind, qa["changed"][kind])
    for kind in PARTY:
        qa["changed"][kind] = process(
            os.path.join(ART, kind + "_kombo_sheet.png"), kind, 80, 112,
            party_class, 40, 0.83, 0.875)
        print(kind, qa["changed"][kind])
    qa["mask"] = regen_masks()
    qa["face_hashes"] = make_face_sheet()
    print("face sheet 108x560, 60 sel beda")
    # contact sheet depan/samping/belakang per kind
    kinds = FOE + PARTY
    cw, ch = 330, 196
    cols_n = 4
    rows = (len(kinds) + cols_n - 1) // cols_n
    sheet = Image.new("RGBA", (cols_n * cw, rows * ch), (8, 10, 6, 255))
    d = ImageDraw.Draw(sheet)
    for i, kind in enumerate(kinds):
        x0, y0 = (i % cols_n) * cw, (i // cols_n) * ch
        if kind in PARTY:
            im = Image.open(os.path.join(
                ART, kind + "_kombo_sheet.png")).convert("RGBA")
            frames = [48, 36, 23]
            fw, fh, sc = 80, 112, (76, 106)
        else:
            im = Image.open(os.path.join(
                ART, kind + "_v145_sheet.png")).convert("RGBA")
            frames = [18, 1, 9]
            fw, fh, sc = 96, 128, (82, 109)
        for j, f in enumerate(frames):
            fr = im.crop((f * fw, 0, f * fw + fw, fh)).resize(sc, Image.NEAREST)
            sheet.alpha_composite(fr, (x0 + 12 + j * 104, y0 + 26))
        d.text((x0 + 12, y0 + 6), kind.upper() + " D/S/B",
               fill=(217, 207, 180, 255), font=font(15))
    sheet.save(os.path.join(QC, "karakter-v152.png"))
    # GIF wajah per FRAME battle di atas sprite frame terkait
    face = Image.open(os.path.join(ART, "face_v152_sheet.png")).convert("RGBA")
    labels = {18: "STANCE", 19: "WINDUP", 20: "WINDUP2", 21: "CONTACT",
              22: "CONTACT2", 23: "RECOVER", 24: "HIT", 25: "HIT2",
              26: "DEATH", 27: "DEATH3"}
    gif = []
    for frame in range(18, 28):
        canvas = Image.new("RGB", (760, 330), (10, 13, 8))
        gd = ImageDraw.Draw(canvas)
        gd.text((18, 10), "WAJAH PER FRAME v152 - F" + str(frame) + " " +
                labels[frame] + " MARAH", fill=(236, 226, 196), font=font(20))
        cell = face.crop((0, (frame - 18) * 28, 36,
                          (frame - 18) * 28 + 28)).resize((72, 56), Image.NEAREST)
        for ci, kind in enumerate(("guard", "boss", "sipir", "cultist")):
            im = Image.open(os.path.join(
                ART, kind + "_v145_sheet.png")).convert("RGBA")
            fr = im.crop((frame * 96, 0, frame * 96 + 96, 128)).resize(
                (144, 192), Image.NEAREST)
            x = 30 + ci * 180
            canvas.paste(fr, (x, 70), fr)
            canvas.paste(cell, (x + 36, 70 + 28), cell)
        gif.append(canvas)
    gif[0].save(os.path.join(QC, "wajah-frame-v152.gif"), save_all=True,
                append_images=gif[1:], duration=550, loop=0)
    json.dump(qa, open(os.path.join(QC, "qa-v152.json"), "w"), indent=1)
    print("QC v152 ok; idempoten jalan kedua 0 semua kind")


if __name__ == "__main__":
    main()
