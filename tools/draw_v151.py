#!/usr/bin/env python3
"""Penjara Tudor v151 siklus 8: motif pose samping/belakang khas per
kind + wajah emosi menyatu kepala per pose.

Audit v150 jujur: interior motif sama di semua pose — salib tabard
guard dan wajah boss masih terbaca dari belakang/samping, wajah
emosi overlay satu frame depan untuk semua pose, tool v150 tidak
persis idempoten (rim-light jalan kedua mengubah piksel).

v151 (hanya recolor piksel opak; alpha/mask limb TIDAK berubah):
1. Frame SAMPING musuh (idle/walk samping + windup/contact battle):
   interior digambar ulang profil — sisi jauh gelap dither, sisi
   dekat terang, selempang diagonal khas, emblem bahu dekat, mata
   jauh ditutup massa rambut/helm (profil satu mata), telinga+rahang.
2. Frame BELAKANG musuh: motif depan dihapus, emblem punggung besar
   per kind (salib/ mata/ rusuk/ compang-V/ berlian/ kunci/ quilt-X/
   tetes/ neraca/ tambalan-X/ arsip/ lilin/ perban-X/ gelombang/
   ridge anjing), jahitan tulang belakang, kepala belakang massa
   rambut/helm beruntai tanpa wajah.
3. Frame DEPAN/battle: bayangan poni + pipi dither dibakar ke kepala
   agar wajah emosi menyatu, bukan tempelan.
4. Party: selempang samping + emblem punggung per kind (rambut Sela
   bintang punggung, tali apron Bram X, kristal hood Garam, ekor
   duster Hero), poni depan.
5. assets/art/face_v151_sheet.png 108x112: 3 emosi x 4 baris
   (depan / samping profil satu mata / belakang tanpa wajah dengan
   isyarat emosi tetes keringat-darah-urat / anjing).
Palet horror dark retro dithered: hitam/hijau kekuningan busuk/
merah darah/krem tulang, orisinal.

IDEMPOTEN TERBUKTI: semua keputusan hanya dari alpha + koordinat +
kind + kelas frame, tidak pernah membaca RGB lama. Tool menjalankan
transform dua kali di memori dan assert jalan kedua mengubah 0
piksel; qa-v151.json mencatat changed_first/changed_second per kind.
"""
import os, json, sys, hashlib
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
QC = os.path.join(REPO, "qc/v151-after")
os.makedirs(QC, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, "tools"))
from draw_v149 import COL, FOE, PARTY, C
import draw_v150 as v150

INK = (8, 10, 6, 255); BONE = (168, 160, 134, 255)
BLOOD = (150, 28, 40, 255); BLOOD_D = (84, 12, 20, 255)


def cols(kind):
    dk, md, ac = [C(c) for c in COL[kind]]
    ac = tuple(min(v, 168) for v in ac[:3]) + (255,)
    return dk, md, ac


def emblem(d, kind, x, y, s):
    """Emblem khas per kind di (x,y), skala s (~1 = 28px)."""
    dk, md, ac = cols(kind)
    u = s
    if kind == "guard":  # salib tabard punggung
        d.rectangle([x - 3*u, y - 14*u, x + 3*u, y + 14*u], fill=BLOOD_D)
        d.rectangle([x - 11*u, y - 8*u, x + 11*u, y - 2*u], fill=BLOOD_D)
    elif kind == "cultist":  # mata occult punggung
        d.polygon([(x - 13*u, y), (x, y - 9*u), (x + 13*u, y), (x, y + 9*u)],
                  fill=BONE, outline=INK)
        d.ellipse([x - 4*u, y - 4*u, x + 4*u, y + 4*u], fill=BLOOD)
    elif kind == "boss":  # rusuk punggung + tulang belakang
        d.line([x, y - 15*u, x, y + 15*u], fill=BONE, width=max(2, int(3*u)))
        for i in range(4):
            yy = y - 10*u + i * 7*u
            d.arc([x - 15*u, yy - 6*u, x + 15*u, yy + 8*u], 15, 165,
                  fill=BONE, width=max(2, int(3*u)))
    elif kind == "wraith":  # compang V kabut
        for i, dx in enumerate(range(-14, 15, 7)):
            d.line([x + dx*u, y - 13*u, x + dx*u*0.4, y + (13 - abs(dx)//2)*u],
                   fill=BONE if i % 2 else dk, width=max(2, int(3*u)))
    elif kind == "sela_wraith":  # berlian tarot punggung
        d.polygon([(x, y - 14*u), (x + 9*u, y), (x, y + 14*u), (x - 9*u, y)],
                  fill=ac, outline=INK)
        d.ellipse([x - 3*u, y - 3*u, x + 3*u, y + 3*u], fill=BLOOD)
    elif kind == "sipir":  # kunci punggung
        d.ellipse([x - 6*u, y - 14*u, x + 6*u, y - 2*u], outline=ac,
                  width=max(2, int(3*u)))
        d.line([x, y - 2*u, x, y + 14*u], fill=ac, width=max(2, int(3*u)))
        d.line([x, y + 8*u, x + 7*u, y + 8*u], fill=ac, width=max(2, int(3*u)))
    elif kind == "sipir_isolasi":  # quilt X bantalan
        d.line([x - 12*u, y - 13*u, x + 12*u, y + 13*u], fill=dk, width=max(2, int(3*u)))
        d.line([x + 12*u, y - 13*u, x - 12*u, y + 13*u], fill=dk, width=max(2, int(3*u)))
        d.ellipse([x - 3*u, y - 3*u, x + 3*u, y + 3*u], fill=ac)
    elif kind == "sipir_sumur":  # tetes basah lumut
        for dx, ln in ((-10, 16), (0, 22), (10, 13)):
            d.line([x + dx*u, y - 13*u, x + dx*u, y - 13*u + ln*u], fill=dk,
                   width=max(2, int(3*u)))
            d.ellipse([x + dx*u - 3*u, y - 13*u + ln*u, x + dx*u + 3*u,
                       y - 7*u + ln*u], fill=ac)
    elif kind == "penakar":  # neraca punggung
        d.line([x - 14*u, y - 10*u, x + 14*u, y - 10*u], fill=ac, width=max(2, int(3*u)))
        d.line([x, y - 13*u, x, y + 12*u], fill=ac, width=max(2, int(3*u)))
        for dx in (-14, 14):
            d.line([x + dx*u, y - 10*u, x + (dx-5)*u, y + 2*u], fill=ac, width=2)
            d.line([x + dx*u, y - 10*u, x + (dx+5)*u, y + 2*u], fill=ac, width=2)
            d.arc([x + (dx-6)*u, y - 2*u, x + (dx+6)*u, y + 8*u], 0, 180,
                  fill=BONE, width=max(2, int(3*u)))
    elif kind == "prisoner":  # tambalan X jahitan
        d.rectangle([x - 12*u, y - 12*u, x + 12*u, y + 12*u], fill=md, outline=INK)
        d.line([x - 12*u, y - 12*u, x + 12*u, y + 12*u], fill=BONE, width=2)
        d.line([x + 12*u, y - 12*u, x - 12*u, y + 12*u], fill=BONE, width=2)
    elif kind == "petugas":  # arsip punggung + cap
        for i in range(5):
            yy = y - 12*u + i * 6*u
            d.line([x - 13*u, yy, x + 13*u, yy], fill=dk, width=max(2, int(2*u)))
        d.ellipse([x + 2*u, y - 4*u, x + 14*u, y + 8*u], outline=BLOOD,
                  width=max(2, int(3*u)))
    elif kind == "pemuja":  # lilin punggung
        for dx, ln in ((-9, 18), (0, 24), (9, 15)):
            d.rectangle([x + dx*u - 3*u, y + 12*u - ln*u, x + dx*u + 3*u, y + 12*u],
                        fill=BONE)
            d.polygon([(x + dx*u - 3*u, y + 12*u - ln*u),
                       (x + dx*u + 3*u, y + 12*u - ln*u),
                       (x + dx*u, y + 4*u - ln*u)], fill=ac)
    elif kind == "tahanan2":  # perban X punggung
        d.line([x - 13*u, y - 12*u, x + 13*u, y + 12*u], fill=BONE, width=max(3, int(6*u)))
        d.line([x + 13*u, y - 12*u, x - 13*u, y + 12*u], fill=BONE, width=max(3, int(6*u)))
        d.line([x - 13*u, y - 9*u, x + 13*u, y + 15*u], fill=dk, width=2)
    elif kind == "pendengar":  # gelombang suara punggung
        for r in (6, 11, 16):
            d.arc([x - r*u, y - r*u, x + r*u, y + r*u], -60, 60, fill=ac,
                  width=max(2, int(3*u)))
            d.arc([x - r*u, y - r*u, x + r*u, y + r*u], 120, 240, fill=ac,
                  width=max(2, int(3*u)))
        d.ellipse([x - 3*u, y - 3*u, x + 3*u, y + 3*u], fill=BLOOD)
    elif kind == "dog":  # ridge duri punggung
        for i in range(5):
            xx = x - 16*u + i * 8*u
            d.polygon([(xx - 3*u, y + 6*u), (xx + 3*u, y + 6*u), (xx, y - 9*u)],
                      fill=BONE, outline=INK)
    elif kind == "hero":  # bros lentera punggung
        d.rectangle([x - 6*u, y - 9*u, x + 6*u, y + 9*u], outline=ac,
                    width=max(2, int(3*u)))
        d.ellipse([x - 3*u, y - 4*u, x + 3*u, y + 4*u], fill=ac)
    elif kind == "sela":  # bintang + sabit punggung
        d.polygon([(x, y - 12*u), (x + 3*u, y - 3*u), (x + 12*u, y), (x + 3*u, y + 3*u),
                   (x, y + 12*u), (x - 3*u, y + 3*u), (x - 12*u, y), (x - 3*u, y - 3*u)],
                  fill=BONE)
    elif kind == "bram":  # tali apron X
        d.line([x - 12*u, y - 13*u, x + 12*u, y + 13*u], fill=ac, width=max(2, int(4*u)))
        d.line([x + 12*u, y - 13*u, x - 12*u, y + 13*u], fill=ac, width=max(2, int(4*u)))
    elif kind == "garam":  # kristal hood punggung
        d.polygon([(x, y - 14*u), (x + 8*u, y), (x, y + 14*u), (x - 8*u, y)],
                  fill=BONE, outline=INK)
        d.line([x, y - 14*u, x, y + 14*u], fill=dk, width=2)


def apply_layer(fr, layer):
    """Tulis layer ke piksel opak saja; alpha tidak berubah."""
    fp, lp = fr.load(), layer.load()
    changed = 0
    for y in range(fr.height):
        for x in range(fr.width):
            if lp[x, y][3] < 128 or fp[x, y][3] < 128:
                continue
            if fp[x, y] != lp[x, y]:
                changed += 1
            fp[x, y] = lp[x, y]
    return changed


def dither_fill(d, kind, box, dark_side=None):
    """Isi deterministik dither dk/md; dark_side 'left' sisi jauh gelap."""
    dk, md, ac = cols(kind)
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    for y in range(y0, y1):
        for x in range(x0, x1):
            far = dark_side == "left" and x < cx - 4
            base = dk if far else md
            if (x // 2 + y // 2) % 2 == 0:
                base = dk if not far else INK
            d.point((x, y), fill=base)


def foe_class(idx):
    if idx in (1, 2, 3, 4, 5, 6, 7, 8):
        return "side"
    if idx in (9, 10, 11, 12, 13):
        return "back"
    if idx in (19, 20, 21, 22):  # windup/contact battle = profil serang
        return "battle_side"
    return "front"


def transform_foe(fr, kind, idx):
    cls = foe_class(idx)
    cx = 48
    top = 56 if kind == "dog" else 44
    bot = 112
    layer = Image.new("RGBA", fr.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    dk, md, ac = cols(kind)
    if kind == "dog":
        # anjing profil asli semua frame: ridge fase jalan + rusuk luka
        off = (idx % 4) * 3
        for i in range(6):
            xx = 18 + i * 11 + off
            d.polygon([(xx - 3, 58), (xx + 3, 58), (xx, 44)], fill=BONE, outline=INK)
        for i in range(3):
            xx = 42 + i * 10
            d.arc([xx - 8, 62, xx + 8, 96], 40, 140, fill=BLOOD_D, width=3)
        d.line([14, 96, 84, 96], fill=dk, width=3)  # garis perut bayangan
        return apply_layer(fr, layer)
    if cls in ("side", "battle_side"):
        # interior profil: hapus motif depan, sisi jauh gelap
        dither_fill(d, kind, (cx - 25, top, cx + 25, bot), dark_side="left")
        # selempang diagonal bahu dekat -> pinggul jauh
        d.line([cx + 20, top + 4, cx - 16, bot - 18], fill=BLOOD_D, width=7)
        d.line([cx + 20, top + 9, cx - 16, bot - 13], fill=ac, width=2)
        # jahitan sisi + sabuk + hem
        d.line([cx + 6, top, cx + 2, bot], fill=dk, width=3)
        d.line([cx - 24, bot - 16, cx + 24, bot - 16], fill=INK, width=4)
        d.line([cx - 24, bot - 4, cx + 24, bot - 4], fill=ac, width=2)
        emblem(d, kind, cx + 15, top + 20, 0.62)  # emblem bahu dekat
        # kepala profil: mata jauh ditutup massa rambut/helm, telinga, rahang
        dither_fill(d, kind, (cx - 16, 10, cx - 1, 34))
        for i in range(4):
            d.line([cx - 14 + i * 4, 10, cx - 16 + i * 4, 34], fill=dk, width=2)
        d.ellipse([cx - 5, 20, cx + 1, 27], fill=md, outline=INK)  # telinga
        d.line([cx + 4, 33, cx + 14, 30], fill=dk, width=3)  # rahang bayangan
        d.line([cx + 2, 15, cx + 14, 13], fill=INK, width=3)  # alis profil
    elif cls == "back":
        dither_fill(d, kind, (cx - 25, top, cx + 25, bot))
        # tulang belakang jahitan + belikat
        d.line([cx, top, cx, bot], fill=dk, width=3)
        for yy in range(top + 6, bot - 6, 9):
            d.line([cx - 4, yy, cx + 4, yy], fill=BONE, width=2)
        d.arc([cx - 24, top + 2, cx - 2, top + 30], 200, 340, fill=dk, width=3)
        d.arc([cx + 2, top + 2, cx + 24, top + 30], 200, 340, fill=dk, width=3)
        emblem(d, kind, cx, top + 34, 1.05)  # emblem punggung besar
        d.line([cx - 24, bot - 4, cx + 24, bot - 4], fill=ac, width=2)
        # kepala belakang: massa rambut/helm beruntai, tanpa wajah
        dither_fill(d, kind, (cx - 16, 6, cx + 16, 38))
        for i in range(7):
            xx = cx - 14 + i * 5
            d.line([xx, 7, xx + (2 if i % 2 else -2), 37], fill=dk, width=2)
        d.line([cx - 16, 14, cx + 16, 14], fill=ac, width=2)  # band helm/kerudung
        d.line([cx, 38, cx, top + 2], fill=dk, width=5)  # leher bayangan
    else:  # front/battle: poni + pipi menyatu kepala
        dither_fill(d, kind, (cx - 15, 7, cx + 15, 14))
        for i in range(6):
            xx = cx - 13 + i * 5
            d.line([xx, 7, xx, 15 + (i % 2) * 3], fill=dk, width=2)
        dither_fill(d, kind, (cx - 16, 18, cx - 12, 34))
        dither_fill(d, kind, (cx + 12, 18, cx + 16, 34))
    return apply_layer(fr, layer)


def party_class(idx):
    if idx in list(range(1, 13)) + [36, 37, 38, 39, 47]:
        return "side"
    if idx in range(23, 32):
        return "back"
    return "front"


def transform_party(fr, kind, idx):
    cls = party_class(idx)
    cx, top, bot = 40, 38, 98
    layer = Image.new("RGBA", fr.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    dk, md, ac = cols(kind)
    if cls == "side":
        d.line([cx + 14, top + 4, cx - 12, bot - 16], fill=BLOOD_D, width=5)
        d.line([cx + 14, top + 8, cx - 12, bot - 12], fill=ac, width=2)
        emblem(d, kind, cx + 10, top + 18, 0.5)
        d.line([cx - 14, bot - 4, cx + 16, bot - 4], fill=ac, width=2)
        # profil kepala: massa belakang + telinga
        dither_fill(d, kind, (cx - 13, 8, cx - 2, 30))
        d.ellipse([cx - 4, 17, cx + 1, 23], fill=md, outline=INK)
    elif cls == "back":
        d.line([cx, top, cx, bot], fill=dk, width=3)
        emblem(d, kind, cx, top + 28, 0.9)
        d.line([cx - 16, bot - 4, cx + 16, bot - 4], fill=ac, width=2)
        # rambut/hood belakang beruntai
        for i in range(6):
            xx = cx - 12 + i * 5
            d.line([xx, 8, xx + (2 if i % 2 else -2), 34], fill=dk, width=2)
    else:
        dither_fill(d, kind, (cx - 12, 6, cx + 12, 12))
    return apply_layer(fr, layer)


def process(path, kind, fw, fh, transform):
    im = Image.open(path).convert("RGBA")
    n = im.width // fw
    total_first = 0
    for idx in range(n):
        fr = im.crop((idx * fw, 0, idx * fw + fw, fh))
        total_first += transform(fr, kind, idx)
        im.paste(fr, (idx * fw, 0))
    # jalan kedua di memori: harus 0 (idempoten terbukti)
    total_second = 0
    for idx in range(n):
        fr = im.crop((idx * fw, 0, idx * fw + fw, fh))
        total_second += transform(fr, kind, idx)
        im.paste(fr, (idx * fw, 0))
    assert total_second == 0, (kind, total_second)
    im.save(path)
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]
    return {"first": total_first, "second": total_second, "sha": h}


def face_cell151(d, ox, oy, expr, row):
    """row 0 depan, 1 samping profil, 2 belakang, 3 anjing."""
    ink = (8, 10, 6, 255); bone = (217, 207, 180, 255)
    blood = (180, 35, 48, 255); dark = (42, 20, 14, 255)
    sweat = (120, 150, 110, 255)
    if row == 0:  # depan: frame v150 + poni menyatu + dagu bayangan
        v150.face_cell(d, ox, oy, expr, False)
        for i in range(7):
            xx = ox + 4 + i * 5
            d.line([xx, oy + 1, xx, oy + 6 + (i % 2) * 2], fill=ink, width=3)
        d.line([ox + 10, oy + 27, ox + 26, oy + 27], fill=(6, 8, 5, 140), width=2)
        return
    if row == 3:
        v150.face_cell(d, ox, oy, expr, True)
        return
    d.ellipse([ox + 3, oy + 2, ox + 33, oy + 26], fill=(6, 8, 5, 110))
    if row == 1:  # samping: satu mata, hidung, mulut profil, telinga
        d.ellipse([ox + 6, oy + 11, ox + 12, oy + 18], fill=(70, 60, 44, 255),
                  outline=ink)  # telinga
        for i in range(4):  # massa rambut belakang
            d.line([ox + 3 + i * 3, oy + 2, ox + 2 + i * 3, oy + 22], fill=ink, width=3)
        d.polygon([(ox + 30, oy + 12), (ox + 35, oy + 17), (ox + 29, oy + 18)],
                  fill=(150, 128, 96, 255))  # hidung profil
        if expr == "MARAH":
            d.line([ox + 17, oy + 6, ox + 28, oy + 11], fill=ink, width=4)
            d.line([ox + 20, oy + 13, ox + 28, oy + 14], fill=blood, width=3)
            d.rectangle([ox + 22, oy + 20, ox + 34, oy + 25], fill=dark)
            for dx in (24, 28, 32):
                d.polygon([(ox + dx, oy + 20), (ox + dx + 3, oy + 20),
                           (ox + dx + 1, oy + 24)], fill=bone)
        elif expr == "TAKUT":
            d.line([ox + 18, oy + 8, ox + 28, oy + 5], fill=ink, width=3)
            d.ellipse([ox + 20, oy + 9, ox + 28, oy + 17], fill=bone)
            d.ellipse([ox + 24, oy + 11, ox + 27, oy + 14], fill=ink)
            d.ellipse([ox + 27, oy + 20, ox + 33, oy + 26], fill=dark)
            d.polygon([(ox + 13, oy + 8), (ox + 16, oy + 14), (ox + 11, oy + 14)],
                      fill=sweat)
        else:  # LUKA
            d.line([ox + 18, oy + 7, ox + 28, oy + 10], fill=ink, width=4)
            d.line([ox + 20, oy + 13, ox + 28, oy + 14], fill=blood, width=3)
            d.line([ox + 25, oy + 14, ox + 26, oy + 23], fill=blood, width=3)
            d.line([ox + 22, oy + 23, ox + 33, oy + 21], fill=ink, width=3)
        return
    # row 2 belakang: massa rambut/helm, TANPA wajah; emosi dari isyarat
    d.ellipse([ox + 5, oy + 1, ox + 31, oy + 27], fill=(24, 30, 18, 255))
    for i in range(6):
        xx = ox + 8 + i * 4
        d.line([xx, oy + 2, xx + (2 if i % 2 else -2), oy + 26], fill=ink, width=2)
    d.line([ox + 5, oy + 8, ox + 31, oy + 8], fill=(120, 128, 72, 255), width=2)
    if expr == "MARAH":  # urat leher + tetes darah sisi
        d.line([ox + 6, oy + 16, ox + 3, oy + 24], fill=blood, width=3)
        d.line([ox + 30, oy + 16, ox + 33, oy + 24], fill=blood, width=3)
    elif expr == "TAKUT":  # keringat dua sisi
        for xx in (4, 30):
            d.polygon([(ox + xx, oy + 12), (ox + xx + 4, oy + 19),
                       (ox + xx - 1, oy + 19)], fill=sweat)
    else:  # LUKA: darah merembes tengah punggung kepala
        d.line([ox + 18, oy + 6, ox + 17, oy + 24], fill=blood, width=4)
        d.ellipse([ox + 14, oy + 22, ox + 21, oy + 27], fill=blood)


def make_face_sheet():
    im = Image.new("RGBA", (108, 112), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cells = {}
    names = ["depan", "samping", "belakang", "anjing"]
    for row in range(4):
        for col, expr in enumerate(("MARAH", "LUKA", "TAKUT")):
            face_cell151(d, col * 36, row * 28, expr, row)
            cell = im.crop((col * 36, row * 28, col * 36 + 36, row * 28 + 28))
            cells[names[row] + "_" + expr] = \
                sum(1 for p in cell.getdata() if p[3] > 128)
    im.save(os.path.join(ART, "face_v151_sheet.png"))
    return cells


def font(sz):
    try:
        return ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)
    except Exception:
        return ImageFont.load_default()


def main():
    qa = {"changed": {}, "face_cells_alpha": {}}
    for kind in FOE:
        qa["changed"][kind] = process(
            os.path.join(ART, kind + "_v145_sheet.png"), kind, 96, 128,
            transform_foe)
        print(kind, qa["changed"][kind])
    for kind in PARTY:
        qa["changed"][kind] = process(
            os.path.join(ART, kind + "_kombo_sheet.png"), kind, 80, 112,
            transform_party)
        print(kind, qa["changed"][kind])
    qa["face_cells_alpha"] = make_face_sheet()
    print("face sheet", qa["face_cells_alpha"])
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
            im = Image.open(os.path.join(ART, kind + "_kombo_sheet.png")).convert("RGBA")
            frames = [48, 36, 23]  # stance depan, idle samping, idle belakang
            fw, fh, sc = 80, 112, (76, 106)
        else:
            im = Image.open(os.path.join(ART, kind + "_v145_sheet.png")).convert("RGBA")
            frames = [18, 1, 9]  # stance, idle samping, idle belakang
            fw, fh, sc = 96, 128, (82, 109)
        for j, f in enumerate(frames):
            fr = im.crop((f * fw, 0, f * fw + fw, fh)).resize(sc, Image.NEAREST)
            sheet.alpha_composite(fr, (x0 + 12 + j * 104, y0 + 26))
        d.text((x0 + 12, y0 + 6), kind.upper() + " D/S/B",
               fill=(217, 207, 180, 255), font=font(15))
    sheet.save(os.path.join(QC, "karakter-v151.png"))
    # GIF wajah per pose ASLI dari sheet di atas sprite pose terkait
    face = Image.open(os.path.join(ART, "face_v151_sheet.png")).convert("RGBA")
    poses = [("DEPAN", 0, 18), ("SAMPING", 1, 1), ("BELAKANG", 2, 9)]
    gif = []
    for label, row, frame in poses:
        for col, expr in enumerate(("MARAH", "TAKUT")):
            canvas = Image.new("RGB", (760, 330), (10, 13, 8))
            gd = ImageDraw.Draw(canvas)
            gd.text((18, 10), "WAJAH PER POSE v151 - " + label + " " + expr,
                    fill=(236, 226, 196), font=font(20))
            cell = face.crop((col * 36 if expr == "MARAH" else 72, row * 28,
                              (col * 36 if expr == "MARAH" else 72) + 36,
                              row * 28 + 28)).resize((72, 56), Image.NEAREST)
            for ci, kind in enumerate(("guard", "boss", "sipir", "cultist")):
                im = Image.open(os.path.join(ART, kind + "_v145_sheet.png")).convert("RGBA")
                fr = im.crop((frame * 96, 0, frame * 96 + 96, 128)).resize(
                    (144, 192), Image.NEAREST)
                x = 30 + ci * 180
                canvas.paste(fr, (x, 70), fr)
                canvas.paste(cell, (x + 36, 70 + 28), cell)
            gif.append(canvas)
    gif[0].save(os.path.join(QC, "wajah-pose-v151.gif"), save_all=True,
                append_images=gif[1:], duration=650, loop=0)
    json.dump(qa, open(os.path.join(QC, "qa-v151.json"), "w"), indent=1)
    print("QC v151 ok; idempoten jalan kedua 0 semua kind")


if __name__ == "__main__":
    main()
