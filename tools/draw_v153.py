#!/usr/bin/env python3
"""Penjara Tudor v153 siklus 10: UJUNG PROTRUSI MELEWATI SILUET tidak
tertutup badan + wajah unik 12 POSE (recover2/death2 pisah).

Audit v152 jujur: protrusi digambar DI BELAKANG sprite lama, jadi
sebagian tertutup badan (tudung cultist, halo pemuja); wajah
recover2/death2 berbagi frame sheet 23/26 dengan recover/death.

v153:
1. Ujung protrusi khas per kind memanjang melewati siluet v152
   sampai tepi frame, diklip di luar alpha lama + pita tepi 3px
   (rim foreground terlihat, interior/detail lama utuh) + rim terang
   krem tulang di tepi luar + aksen ujung (cakar/bead/gesper/mata
   corong): plume+spike guard, tudung runcing panjang+ekor cultist,
   cakar sayap+tanduk boss, shred wraith, untaian rambut Sela wraith,
   tepi lempeng perisai sipir, punuk isolasi, brim+ember sumur,
   balok+panci penakar, bola borgol tahanan, tas arsip petugas,
   halo lilin tinggi pemuja, ekor perban tahanan2, corong pendengar,
   sengat anjing; party brim/duster Hero, rambut Sela, bahu Bram,
   tudung Garam. Belakang versi simetris. Terlihat walau tumpang
   badan karena melewati siluet + rim tepi kontras.
2. Mask limb sinkron inkremental dari alpha baru (klasifikasi v146,
   special non-prop kembali ke anggota dasar ala v147/v152).
3. assets/art/face_v153_sheet.png 108x672: 3 emosi x 12 pose
   (stance windup windup2 contact contact2 recover recover2 hit
   hit2 death death2 death3) x biped+anjing = 72 sel hash beda.
   recover2 = alis netral+mulut kecil+keringat; death2 = mata
   setengah+selubung sedang+mulut miring (beda dari death/death3).
Palet horror dark retro dithered hitam/hijau kekuningan busuk/
merah darah/krem tulang, orisinal. Api hanya Pyromaniac Seq.7
(halo pemuja = lilin padam krem, tanpa nyala).
IDEMPOTEN: bentuk deterministik; jalan kedua 0 piksel (assert).
"""
import os, json, sys, hashlib
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
MASK = os.path.join(REPO, "assets/mask")
QC = os.path.join(REPO, "qc/v153-after")
os.makedirs(QC, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, "tools"))
from draw_v149 import COL, FOE, PARTY, C
import draw_v146 as v146
import draw_v152 as v152
from draw_v152 import Pen, cols, foe_class, party_class

INK = (8, 10, 6, 255); BONE = (217, 207, 180, 255)
BLOOD = (150, 28, 40, 255); BLOOD_D = (84, 12, 20, 255)
RIM = (232, 222, 190, 255)


def side_tips(pen, kind):
    dk, md, ac = cols(kind)
    if kind == "guard":
        pen.poly([(-6, 12), (-40, -4), (-30, 16), (-6, 22)], BLOOD)
        pen.line([(-38, -2), (-28, 14)], RIM, 3)
        pen.poly([(-16, 36), (-46, 42), (-16, 58)], md)
        pen.poly([(-46, 42), (-38, 36), (-36, 48)], BONE)
        pen.poly([(-14, 82), (-38, 120), (-2, 116)], dk)
        pen.line([(-36, 118), (-16, 92)], RIM, 2)
    elif kind == "cultist":
        pen.poly([(-6, 20), (36, -4), (20, 30)], dk)
        pen.line([(32, -2), (16, 24)], RIM, 3)
        pen.poly([(30, 0), (38, -4), (34, 8)], BONE)
        pen.poly([(-12, 68), (-42, 120), (-2, 118)], dk)
        pen.line([(-40, 118), (-18, 82)], ac, 2)
        pen.poly([(12, 58), (42, 84), (10, 90)], md)
        pen.poly([(42, 84), (34, 76), (32, 88)], BONE)
    elif kind == "boss":
        pen.poly([(-12, 36), (-46, 6), (-34, 46), (-46, 70), (-12, 64)], dk)
        pen.line([(-44, 10), (-32, 44)], BLOOD, 3)
        pen.poly([(-46, 6), (-38, 2), (-36, 16)], BONE)
        pen.poly([(4, 16), (38, -4), (18, 28)], BONE)
        pen.line([(34, -2), (18, 22)], INK, 2)
        pen.poly([(-10, 80), (-36, 122), (-2, 116)], BLOOD_D)
    elif kind == "wraith":
        for i, (x0, ln) in enumerate(((-38, 104), (-28, 122), (-16, 96))):
            pen.poly([(x0, 42), (x0 + 9, 42), (x0 + 3, ln)],
                     md if i % 2 else dk)
            pen.line([(x0 + 2, 50), (x0 + 3, ln - 8)], RIM, 2)
        pen.poly([(-6, 16), (-36, -2), (-16, 30)], dk)
        pen.poly([(14, 62), (40, 80), (14, 88)], md)
        pen.poly([(40, 80), (32, 72), (30, 86)], BONE)
    elif kind == "sela_wraith":
        pen.poly([(-8, 10), (-36, 30), (-32, 100), (-10, 76)], dk)
        for i in range(4):
            pen.line([(-30 + i * 5, 32), (-28 + i * 5, 94)], md, 2)
        pen.line([(-14, 86), (-42, 108), (-26, 122)], ac, 3)
        pen.ellipse(-46, 104, -36, 116, BONE)
    elif kind == "sipir":
        pen.poly([(16, 40), (44, 48), (44, 104), (16, 112)], md)
        pen.line([(42, 52), (42, 100)], RIM, 3)
        pen.poly([(44, 48), (38, 40), (34, 52)], BONE)
        pen.poly([(-4, 12), (-36, 2), (-20, 26)], dk)
        pen.line([(-32, 6), (-20, 20)], ac, 2)
    elif kind == "sipir_isolasi":
        pen.poly([(-10, 32), (-42, 48), (-36, 94), (-10, 100)], md)
        pen.line([(-38, 54), (-16, 90)], dk, 3)
        pen.line([(-16, 54), (-38, 90)], dk, 3)
        pen.rect(-24, 24, 16, 38, dk)
        pen.poly([(-24, 24), (-36, 14), (-14, 22)], BONE)
    elif kind == "sipir_sumur":
        pen.poly([(-42, 22), (42, 14), (44, 26), (-40, 32)], dk)
        pen.line([(-40, 24), (40, 18)], RIM, 2)
        pen.poly([(14, 78), (42, 84), (38, 116), (12, 110)], md)
        pen.line([(16, 78), (28, 60), (40, 84)], ac, 3)
        pen.ellipse(22, 92, 34, 104, dk)
    elif kind == "penakar":
        pen.line([(-44, 34), (42, 24)], ac, 4)
        for ex in (-44, 42):
            pen.poly([(ex - 9, 50), (ex + 9, 50), (ex, 40)], BONE)
            pen.line([(ex, 30), (ex - 8, 50)], ac, 2)
            pen.line([(ex, 30), (ex + 8, 50)], ac, 2)
            pen.ellipse(ex - 4, 44, ex + 4, 50, BLOOD)
        pen.poly([(-12, 78), (-36, 120), (-2, 116)], dk)
    elif kind == "prisoner":
        pen.poly([(-10, 34), (-40, 52), (-32, 88), (-10, 92)], md)
        pen.line([(-36, 58), (-20, 84)], RIM, 2)
        pen.ellipse(-46, 96, -22, 120, dk)
        pen.ellipse(-40, 102, -32, 110, ac)
        pen.line([(-18, 92), (-30, 100)], ac, 3)
    elif kind == "petugas":
        pen.rect(-44, 56, -14, 96, md)
        pen.rect(-44, 56, -14, 68, dk)
        pen.line([(-42, 78), (-16, 78)], RIM, 2)
        pen.rect(-34, 74, -24, 84, BONE)
        pen.poly([(6, 16), (38, 20), (10, 28)], dk)
        pen.line([(34, 21), (14, 25)], RIM, 2)
    elif kind == "pemuja":
        for i, dx in enumerate(range(-27, 30, 9)):
            pen.poly([(dx - 5, 20), (dx + 5, 20),
                      (dx, -6 if i % 2 else 2)],
                     ac if i % 2 else BONE)
            pen.ellipse(dx - 3, -8 if i % 2 else 0, dx + 3,
                        -2 if i % 2 else 6, BONE)
        pen.poly([(-12, 72), (-40, 120), (-2, 118)], dk)
        pen.line([(-38, 118), (-18, 84)], RIM, 2)
    elif kind == "tahanan2":
        pen.poly([(-12, 40), (-44, 68), (-34, 76), (-10, 56)], BONE)
        pen.poly([(-12, 64), (-42, 100), (-32, 106), (-10, 80)], BONE)
        pen.line([(-40, 70), (-18, 54)], BLOOD, 2)
        pen.line([(-38, 100), (-18, 80)], BLOOD, 2)
        pen.poly([(-4, 12), (-30, 0), (-18, 24)], BONE)
    elif kind == "pendengar":
        pen.poly([(-10, 22), (-46, 4), (-42, 44), (-10, 40)], md)
        pen.ellipse(-46, 8, -30, 42, dk)
        pen.ellipse(-42, 14, -34, 36, BONE)
        pen.line([(-38, 18), (-38, 32)], BLOOD, 3)
        pen.poly([(-12, 80), (-38, 120), (-2, 118)], dk)
    elif kind == "dog":
        pen.poly([(-30, 66), (-46, 30), (-34, 26), (-22, 58)], md)
        pen.poly([(-46, 30), (-48, 12), (-34, 22)], BONE)
        pen.line([(-44, 16), (-38, 26)], BLOOD, 2)
        pen.poly([(22, 52), (36, 30), (40, 56)], dk)
        pen.poly([(26, 70), (46, 88), (26, 100)], md)
        pen.line([(42, 88), (30, 96)], RIM, 2)
    elif kind == "hero":
        pen.poly([(-32, 20), (34, 14), (36, 24), (-30, 28)], dk)
        pen.line([(-30, 22), (32, 18)], RIM, 2)
        pen.poly([(-10, 74), (-40, 120), (-2, 116)], dk)
        pen.line([(-36, 112), (-12, 104)], BLOOD, 3)
    elif kind == "sela":
        pen.poly([(-8, 10), (-36, 32), (-32, 96), (-10, 74)], dk)
        for i in range(3):
            pen.line([(-28 + i * 6, 36), (-26 + i * 6, 90)], md, 2)
        pen.poly([(-28, 92), (-42, 112), (-18, 106)], md)
        pen.ellipse(-40, 104, -32, 112, BONE)
    elif kind == "bram":
        pen.poly([(-14, 32), (-46, 42), (-40, 66), (-12, 62)], md)
        pen.line([(-42, 46), (-18, 58)], RIM, 3)
        pen.poly([(-46, 42), (-38, 34), (-34, 48)], BONE)
        pen.poly([(10, 68), (36, 96), (8, 102)], dk)
    elif kind == "garam":
        pen.poly([(-6, 20), (36, -4), (18, 32)], dk)
        pen.line([(32, -2), (14, 26)], RIM, 3)
        pen.poly([(-10, 62), (-38, 112), (-2, 114)], md)
        pen.poly([(0, 42), (10, 58), (0, 76), (-10, 58)], BONE)
        pen.ellipse(-4, 54, 4, 62, BLOOD)


def back_tips(pen, kind):
    dk, md, ac = cols(kind)
    if kind == "guard":
        pen.poly([(-4, 14), (0, -6), (4, 14)], BLOOD)
        for s in (-1, 1):
            pen.poly([(s * 14, 34), (s * 46, 42), (s * 14, 58)], md)
            pen.poly([(s * 46, 42), (s * 38, 34), (s * 36, 50)], BONE)
        pen.poly([(-16, 86), (0, 122), (16, 86)], dk)
    elif kind == "cultist":
        pen.poly([(-10, 20), (0, -8), (10, 20)], dk)
        pen.line([(0, -6), (0, 16)], RIM, 2)
        for s in (-1, 1):
            pen.poly([(s * 16, 62), (s * 44, 120), (s * 10, 118)], dk)
    elif kind == "boss":
        for s in (-1, 1):
            pen.poly([(s * 10, 34), (s * 46, 6), (s * 34, 48),
                      (s * 46, 70), (s * 12, 62)], dk)
            pen.poly([(s * 46, 6), (s * 38, 2), (s * 36, 18)], BONE)
            pen.poly([(s * 6, 14), (s * 32, -4), (s * 18, 26)], BONE)
        pen.poly([(-14, 82), (0, 124), (14, 82)], BLOOD_D)
    elif kind == "wraith":
        for i, x0 in enumerate((-42, -30, -16, 6, 20, 34)):
            pen.poly([(x0, 46), (x0 + 9, 46), (x0 + 4, 110 + (i % 3) * 8)],
                     md if i % 2 else dk)
            pen.line([(x0 + 3, 54), (x0 + 4, 104 + (i % 3) * 8)], RIM, 2)
        pen.poly([(-8, 16), (0, -4), (8, 16)], dk)
    elif kind == "sela_wraith":
        pen.poly([(-12, 8), (-36, 36), (-32, 104), (0, 88), (32, 104),
                  (36, 36), (12, 8)], dk)
        for i in range(5):
            pen.line([(-24 + i * 12, 32), (-22 + i * 12, 94)], md, 2)
    elif kind == "sipir":
        for s in (-1, 1):
            pen.poly([(s * 16, 42), (s * 44, 50), (s * 44, 106),
                      (s * 16, 114)], md)
            pen.line([(s * 42, 56), (s * 42, 100)], RIM, 3)
        pen.poly([(-4, 12), (0, -6), (4, 12)], dk)
    elif kind == "sipir_isolasi":
        pen.poly([(-18, 30), (-44, 52), (-40, 102), (40, 102),
                  (44, 52), (18, 30)], md)
        pen.line([(-38, 58), (38, 96)], dk, 3)
        pen.line([(38, 58), (-38, 96)], dk, 3)
    elif kind == "sipir_sumur":
        pen.poly([(-42, 20), (42, 20), (44, 32), (-44, 32)], dk)
        pen.line([(-40, 26), (40, 26)], RIM, 2)
        for s in (-1, 1):
            pen.poly([(s * 18, 80), (s * 44, 86), (s * 40, 116),
                      (s * 16, 112)], md)
    elif kind == "penakar":
        pen.line([(-46, 30), (46, 30)], ac, 4)
        for ex in (-46, 46):
            pen.poly([(ex - 8, 52), (ex + 8, 52), (ex, 42)], BONE)
            pen.line([(ex, 30), (ex - 7, 52)], ac, 2)
            pen.line([(ex, 30), (ex + 7, 52)], ac, 2)
            pen.ellipse(ex - 4, 46, ex + 4, 52, BLOOD)
        pen.poly([(-14, 80), (0, 120), (14, 80)], dk)
    elif kind == "prisoner":
        pen.poly([(-12, 32), (-40, 54), (-32, 90), (-12, 94)], md)
        pen.ellipse(20, 98, 44, 122, dk)
        pen.ellipse(28, 104, 36, 112, ac)
        pen.line([(16, 94), (28, 102)], ac, 3)
    elif kind == "petugas":
        pen.rect(-44, 56, 44, 100, md)
        pen.rect(-44, 56, 44, 68, dk)
        pen.line([(-42, 82), (42, 82)], RIM, 2)
        pen.rect(-8, 76, 8, 90, BONE)
        pen.poly([(-20, 16), (20, 16), (26, 26), (-26, 26)], dk)
    elif kind == "pemuja":
        for i, dx in enumerate(range(-27, 30, 9)):
            pen.poly([(dx - 5, 20), (dx + 5, 20),
                      (dx, -6 if i % 2 else 2)],
                     ac if i % 2 else BONE)
            pen.ellipse(dx - 3, -8 if i % 2 else 0, dx + 3,
                        -2 if i % 2 else 6, BONE)
        for s in (-1, 1):
            pen.poly([(s * 16, 68), (s * 42, 120), (s * 10, 118)], dk)
    elif kind == "tahanan2":
        for s in (-1, 1):
            pen.poly([(s * 12, 42), (s * 44, 72), (s * 34, 80),
                      (s * 10, 58)], BONE)
            pen.poly([(s * 12, 66), (s * 42, 104), (s * 32, 108),
                      (s * 10, 82)], BONE)
            pen.line([(s * 40, 74), (s * 16, 58)], BLOOD, 2)
    elif kind == "pendengar":
        for s in (-1, 1):
            pen.poly([(s * 10, 22), (s * 46, 4), (s * 42, 46),
                      (s * 10, 40)], md)
            pen.ellipse(min(s * 46, s * 30), 8, max(s * 46, s * 30), 44, dk)
            pen.ellipse(min(s * 42, s * 34), 15, max(s * 42, s * 34), 37,
                        BONE)
        for s in (-1, 1):
            pen.poly([(s * 14, 80), (s * 38, 120), (s * 6, 118)], dk)
    elif kind == "dog":
        for i in range(6):
            x0 = -36 + i * 13
            pen.poly([(x0, 62), (x0 + 9, 62), (x0 + 4, 40)], BONE)
        pen.poly([(-30, 66), (-46, 30), (-34, 26), (-22, 58)], md)
        pen.poly([(-46, 30), (-48, 12), (-34, 22)], BONE)
    elif kind == "hero":
        pen.poly([(-34, 18), (34, 18), (36, 28), (-36, 28)], dk)
        pen.line([(-32, 24), (32, 24)], RIM, 2)
        pen.poly([(-14, 74), (-38, 122), (0, 114), (38, 122),
                  (14, 74)], dk)
    elif kind == "sela":
        pen.poly([(-12, 8), (-36, 36), (-32, 104), (0, 90), (32, 104),
                  (36, 36), (12, 8)], dk)
        for i in range(4):
            pen.line([(-24 + i * 16, 34), (-22 + i * 16, 92)], md, 2)
        pen.poly([(0, 52), (6, 66), (20, 68), (6, 72), (0, 86),
                  (-6, 72), (-20, 68), (-6, 66)], BONE)
    elif kind == "bram":
        for s in (-1, 1):
            pen.poly([(s * 12, 30), (s * 46, 40), (s * 42, 68),
                      (s * 12, 64)], md)
            pen.line([(s * 42, 46), (s * 18, 58)], RIM, 3)
        pen.poly([(-14, 78), (0, 118), (14, 78)], dk)
    elif kind == "garam":
        pen.poly([(-10, 20), (0, -8), (10, 20)], dk)
        pen.line([(0, -6), (0, 16)], RIM, 2)
        for s in (-1, 1):
            pen.poly([(s * 14, 60), (s * 40, 114), (s * 8, 116)], md)
        pen.poly([(0, 42), (11, 60), (0, 78), (-11, 60)], BONE)
        pen.ellipse(-4, 56, 4, 64, BLOOD)


DELTA = {}


def transform(fr, kind, cls, cx, sx, sy, idx=0):
    if cls is None:
        return 0
    before = fr.copy()
    layer = Image.new("RGBA", fr.size, (0, 0, 0, 0))
    pen = Pen(ImageDraw.Draw(layer), cx, sx, sy)
    if cls == "side":
        side_tips(pen, kind)
    else:
        back_tips(pen, kind)
    # Klip: tips hanya di LUAR alpha lama + pita tepi 3px (rim
    # foreground terlihat), interior badan/detail lama utuh.
    from PIL import ImageFilter
    alpha = before.split()[3].point(lambda a: 255 if a > 128 else 0)
    interior = alpha.filter(ImageFilter.MinFilter(7))
    lp, ip, fp = layer.load(), interior.load(), fr.load()
    for y in range(fr.height):
        for x in range(fr.width):
            if lp[x, y][3] > 128 and ip[x, y] == 0:
                fp[x, y] = lp[x, y]
    bp, fp = before.load(), fr.load()
    changed = 0
    for y in range(fr.height):
        for x in range(fr.width):
            if bp[x, y] != fp[x, y]:
                changed += 1
            if idx >= 0 and bp[x, y][3] <= 128 < fp[x, y][3]:
                DELTA.setdefault(kind, []).append((idx, x, y))
    return changed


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
            total += transform(fr, kind, cls_fn(idx), cx, sx, sy,
                               idx if run == 0 else -1)
            im.paste(fr, (idx * fw, 0))
        totals.append(total)
    assert totals[1] == 0, (kind, totals)
    im.save(path)
    probe = (1, 9, 18) if fw == 96 else (36, 23, 48)
    alpha_after = {}
    for idx in probe:
        fr = im.crop((idx * fw, 0, idx * fw + fw, fh))
        alpha_after[idx] = sum(1 for p in fr.getdata() if p[3] > 128)
    return {"first": totals[0], "second": totals[1],
            "alpha_before": {str(k): alpha_before[k] for k in probe},
            "alpha_after": {str(k): alpha_after[k] for k in probe},
            "new_alpha_side": alpha_after[probe[0]] - alpha_before[probe[0]],
            "new_alpha_back": alpha_after[probe[1]] - alpha_before[probe[1]],
            "sha": hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]}


POSES = ["stance", "windup", "windup2", "contact", "contact2",
         "recover", "recover2", "hit", "hit2", "death", "death2",
         "death3"]
POSE_FRAME = {"stance": 18, "windup": 19, "windup2": 20, "contact": 21,
              "contact2": 22, "recover": 23, "recover2": 23, "hit": 24,
              "hit2": 25, "death": 26, "death2": 26, "death3": 27}


def face_cell153(d, ox, oy, expr, pose, dog):
    """Basis v152 per frame + modifier khas pose; recover2/death2
    kini unik, bukan berbagi recover/death."""
    ink = (8, 10, 6, 255); bone = (217, 207, 180, 255)
    blood = (180, 35, 48, 255); dark = (42, 20, 14, 255)
    sweat = (150, 190, 170, 255)
    v152.face_cell152(d, ox, oy, expr, POSE_FRAME[pose], dog)
    side = pose in ("windup", "windup2", "contact", "contact2",
                    "recover", "recover2")
    ex = ox + (24 if side else 18)
    if pose == "recover2":  # napas reda: alis netral, mulut kecil, keringat
        d.line([ex - 9, oy + 8, ex + 8, oy + 8], fill=ink, width=3)
        d.ellipse([ox + 15, oy + 21, ox + 22, oy + 26], fill=dark)
        d.line([ex - 12, oy + 6, ex - 12, oy + 13], fill=sweat, width=2)
        d.ellipse([ex - 14, oy + 13, ex - 10, oy + 17], fill=sweat)
        d.line([ex + 11, oy + 4, ex + 11, oy + 10], fill=sweat, width=2)
    elif pose == "death2":  # antara death/death3: mata setengah, mulut miring
        for s in (-1, 1):
            d.line([ex + s * 7 - 4, oy + 12, ex + s * 7 + 4, oy + 13],
                   fill=ink, width=3)
            d.point((ex + s * 7, oy + 14), fill=blood)
        d.line([ox + 12, oy + 25, ox + 26, oy + 21], fill=ink, width=3)
        d.line([ox + 24, oy + 21, ox + 25, oy + 26], fill=blood, width=2)
    elif pose == "stance":  # kedip napas: garis kelopak tipis khas stance
        d.line([ex - 9, oy + 10, ex + 8, oy + 10], fill=ink, width=2)


def make_face_sheet():
    im = Image.new("RGBA", (108, 672), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    hashes = {}
    for dog_i, dog in enumerate((False, True)):
        for pi, pose in enumerate(POSES):
            row = dog_i * 12 + pi
            for col, expr in enumerate(("MARAH", "LUKA", "TAKUT")):
                face_cell153(d, col * 36, row * 28, expr, pose, dog)
                cell = im.crop((col * 36, row * 28, col * 36 + 36,
                                row * 28 + 28))
                hashes[("anjing" if dog else "biped") + pose + expr] = \
                    hashlib.sha256(cell.tobytes()).hexdigest()[:12]
    assert len(set(hashes.values())) == 72, "sel wajah harus 72 beda"
    im.save(os.path.join(ART, "face_v153_sheet.png"))
    return hashes


def regen_masks():
    qa = {}
    for kind in v146.LIMBS:
        base = v146.SHEET[kind]
        mask_path = os.path.join(MASK, kind + "_battle_mask.png")
        mask = Image.open(mask_path).convert("RGBA")
        mp = mask.load()
        limbs = v146.LIMBS[kind]
        added = 0
        for idx, x, y in DELTA.get(base, []):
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
        qa[kind] = {"mask_added": added, "battle_covered": covered,
                    "battle_uncovered_shadow": uncovered,
                    "cover_pct": round(100.0 * covered /
                                       max(1, covered + uncovered), 2)}
        print(kind, "mask sinkron +", added, qa[kind]["cover_pct"], "%")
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
        assert qa["changed"][kind]["new_alpha_side"] > 60, kind
        assert qa["changed"][kind]["new_alpha_back"] > 40, kind
    for kind in PARTY:
        qa["changed"][kind] = process(
            os.path.join(ART, kind + "_kombo_sheet.png"), kind, 80, 112,
            party_class, 40, 0.83, 0.875)
        print(kind, qa["changed"][kind])
        assert qa["changed"][kind]["new_alpha_side"] > 30, kind
    qa["mask"] = regen_masks()
    qa["face_hashes"] = make_face_sheet()
    print("face sheet 108x672, 72 sel beda")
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
    sheet.save(os.path.join(QC, "karakter-v153.png"))
    face = Image.open(os.path.join(ART, "face_v153_sheet.png")).convert("RGBA")
    gif = []
    for pi, pose in enumerate(POSES):
        canvas = Image.new("RGB", (760, 330), (10, 13, 8))
        gd = ImageDraw.Draw(canvas)
        gd.text((18, 10), "WAJAH 12 POSE v153 - " + pose.upper() + " MARAH",
                fill=(236, 226, 196), font=font(20))
        cell = face.crop((0, pi * 28, 36, pi * 28 + 28)).resize(
            (72, 56), Image.NEAREST)
        frame = POSE_FRAME[pose]
        for ci, kind in enumerate(("guard", "boss", "cultist", "pemuja")):
            im = Image.open(os.path.join(
                ART, kind + "_v145_sheet.png")).convert("RGBA")
            fr = im.crop((frame * 96, 0, frame * 96 + 96, 128)).resize(
                (144, 192), Image.NEAREST)
            x = 30 + ci * 180
            canvas.paste(fr, (x, 70), fr)
            canvas.paste(cell, (x + 36, 70 + 28), cell)
        gif.append(canvas)
    gif[0].save(os.path.join(QC, "wajah-pose-v153.gif"), save_all=True,
                append_images=gif[1:], duration=550, loop=0)
    json.dump(qa, open(os.path.join(QC, "qa-v153.json"), "w"), indent=1)
    print("QC v153 ok; idempoten jalan kedua 0 semua kind")


if __name__ == "__main__":
    main()
