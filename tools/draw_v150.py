#!/usr/bin/env python3
"""Penjara Tudor v150 siklus 7: interior badan digambar ulang per kind
+ frame wajah emosi PIXEL di sheet.

Audit v149 jujur: siluet = ekstensi di belakang sprite template,
wajah emosi = glyph vektor runtime. v150:
1. Interior tiap kind digambar ulang motif khasnya (tabard salib guard,
   lipatan+ mata cultist, rusuk boss, compang wraith, kerudung Sela
   wraith, pelat sipir, quilting isolasi, streak basah sumur, koin
   penakar, tambalan tahanan, arsip petugas, lelehan lilin pemuja,
   perban tahanan2, gelombang pendengar, bulu/rusuk anjing; party
   kancing duster, bintang gaun, saku apron, kristal garam) DI DALAM
   alpha siluet v149 — geometri/mask limb tidak berubah, piksel
   terang prop/tulang/emas dilindungi, wajah tidak disentuh.
   Rim-light tepi kiri + gelap dither bawah = volume.
2. assets/art/face_v150_sheet.png: frame wajah pixel 3 emosi
   (MARAH/LUKA/TAKUT) x 2 baris (biped/anjing) 36x28, digambar
   runtime sebagai tekstur NEAREST menggantikan glyph vektor v149.
Palet horror dark retro dithered. Idempoten: warna pola maks <175
sehingga jalan kedua menggambar ulang hasil yang sama.
"""
import os, json, math, sys
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
QC = os.path.join(REPO, "qc/v150-after")
os.makedirs(QC, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, "tools"))
import draw_v146 as v146
from draw_v149 import COL, FOE, PARTY, C

INK = (8, 10, 6, 255); BONE = (168, 160, 134, 255)
BLOOD = (150, 28, 40, 255); BLOOD_D = (84, 12, 20, 255)
LEAN = v146.POSE_LEAN


def pattern(d, kind, cx, top, bot):
    """Motif interior khas per kind, cx pusat badan frame."""
    dk, md, ac = [C(c) for c in COL[kind]]
    ac = tuple(min(v, 168) for v in ac[:3]) + (255,)
    if kind == "guard":  # tabard: salib darah + rivet pelat
        d.rectangle([cx - 3, top, cx + 3, bot - 14], fill=BLOOD_D)
        d.rectangle([cx - 13, top + 12, cx + 13, top + 18], fill=BLOOD_D)
        for yy in range(top + 4, bot - 8, 12):
            for xx in (cx - 18, cx + 18):
                d.ellipse([xx - 2, yy - 2, xx + 2, yy + 2], fill=ac, outline=INK)
    elif kind == "cultist":  # lipatan jubah + mata occult dada
        for dx in (-16, -8, 8, 16):
            d.line([cx + dx, top, cx + dx * 2, bot], fill=dk, width=3)
        d.polygon([(cx - 11, top + 16), (cx, top + 8), (cx + 11, top + 16),
                   (cx, top + 24)], fill=BONE, outline=INK)
        d.ellipse([cx - 3, top + 13, cx + 3, top + 19], fill=BLOOD)
    elif kind == "boss":  # rusuk tulang melengkung + selempang darah
        for i in range(4):
            yy = top + 6 + i * 11
            d.arc([cx - 19, yy - 8, cx + 19, yy + 10], 15, 165, fill=BONE, width=3)
        d.line([cx - 20, bot - 6, cx + 20, top + 4], fill=BLOOD, width=5)
    elif kind == "wraith":  # streak compang kabut vertikal
        for i, dx in enumerate(range(-20, 21, 6)):
            d.line([cx + dx, top, cx + dx + (4 if i % 2 else -4), bot],
                   fill=BONE if i % 3 == 0 else dk, width=2)
    elif kind == "sela_wraith":  # untaian kerudung + berlian tarot
        for dx in range(-18, 19, 6):
            d.line([cx + dx, top - 6, cx + dx * 2, bot], fill=dk, width=2)
        d.polygon([(cx, top + 10), (cx + 7, top + 20), (cx, top + 30),
                   (cx - 7, top + 20)], fill=ac, outline=INK)
    elif kind == "sipir":  # jahitan pelat + emblem kunci
        for yy in range(top + 10, bot, 14):
            d.line([cx - 22, yy, cx + 22, yy], fill=dk, width=2)
        d.ellipse([cx - 5, top + 12, cx + 5, top + 22], outline=ac, width=3)
        d.line([cx, top + 22, cx, top + 36], fill=ac, width=3)
        d.line([cx, top + 32, cx + 6, top + 32], fill=ac, width=3)
    elif kind == "sipir_isolasi":  # quilting belah ketupat bantalan
        for yy in range(top, bot, 12):
            for xx in range(cx - 24, cx + 25, 12):
                d.polygon([(xx, yy + 6), (xx + 6, yy), (xx + 12, yy + 6),
                           (xx + 6, yy + 12)], outline=dk)
    elif kind == "sipir_sumur":  # streak basah + tetes lumut
        for i, dx in enumerate(range(-20, 21, 5)):
            d.line([cx + dx, top, cx + dx, bot - (i % 3) * 8], fill=dk, width=3)
            d.ellipse([cx + dx - 2, bot - 6 - (i % 3) * 8,
                       cx + dx + 2, bot - 1 - (i % 3) * 8], fill=ac)
    elif kind == "penakar":  # koin timbang + garis neraca
        d.line([cx - 20, top + 14, cx + 20, top + 10], fill=ac, width=3)
        for i, dx in enumerate((-14, 0, 14)):
            yy = top + 26 + (i % 2) * 12
            d.ellipse([cx + dx - 6, yy - 6, cx + dx + 6, yy + 6],
                      fill=ac, outline=INK)
            d.ellipse([cx + dx - 2, yy - 2, cx + dx + 2, yy + 2], fill=dk)
    elif kind == "prisoner":  # tambalan compang + jahitan silang
        for (x0, y0, x1, y1) in [(cx - 20, top + 4, cx - 4, top + 22),
                                 (cx + 4, top + 26, cx + 20, top + 44),
                                 (cx - 14, bot - 22, cx + 2, bot - 6)]:
            d.rectangle([x0, y0, x1, y1], fill=md, outline=INK)
            for xx in range(x0 + 3, x1 - 2, 6):
                d.line([xx, y0 + 2, xx + 3, y0 + 5], fill=BONE, width=1)
    elif kind == "petugas":  # garis arsip + cap darah
        for yy in range(top + 6, bot - 4, 7):
            d.line([cx - 16, yy, cx + 16, yy], fill=dk, width=2)
        d.ellipse([cx + 4, top + 16, cx + 20, top + 32], outline=BLOOD, width=3)
    elif kind == "pemuja":  # lelehan lilin kolom + nyala kecil
        for i, dx in enumerate((-16, -6, 6, 16)):
            ln = 22 + (i % 3) * 12
            d.rectangle([cx + dx - 3, top + 8, cx + dx + 3, top + 8 + ln], fill=BONE)
            d.polygon([(cx + dx - 3, top + 8), (cx + dx + 3, top + 8),
                       (cx + dx, top - 2)], fill=ac)
    elif kind == "tahanan2":  # lilitan perban diagonal
        for i in range(5):
            yy = top + i * 12
            d.line([cx - 22, yy + 10, cx + 22, yy - 4], fill=BONE, width=5)
            d.line([cx - 22, yy + 13, cx + 22, yy - 1], fill=dk, width=1)
    elif kind == "pendengar":  # gelombang suara busur konsentris
        for r in (8, 15, 22):
            d.arc([cx - r, top + 18 - r, cx + r, top + 18 + r], -60, 60,
                  fill=ac, width=3)
            d.arc([cx - r, top + 18 - r, cx + r, top + 18 + r], 120, 240,
                  fill=ac, width=3)
        d.ellipse([cx - 3, top + 15, cx + 3, top + 21], fill=BLOOD)
    elif kind == "dog":  # guratan bulu + tanda rusuk luka
        for i in range(8):
            xx = cx - 30 + i * 8
            d.line([xx, top + 4, xx - 5, bot - 6], fill=dk, width=3)
        for i in range(3):
            xx = cx - 8 + i * 9
            d.arc([xx - 7, top + 8, xx + 7, bot - 4], 40, 140, fill=BLOOD_D, width=3)
    elif kind == "hero":  # kancing duster dua kolom + sabuk
        for yy in range(top + 4, bot - 10, 11):
            for xx in (cx - 9, cx + 9):
                d.ellipse([xx - 2, yy - 2, xx + 2, yy + 2], fill=ac, outline=INK)
        d.line([cx, top, cx, bot], fill=dk, width=2)
    elif kind == "sela":  # bintang kecil gaun + bulan sabit
        for (dx, dy) in [(-14, 10), (12, 18), (-8, 32), (15, 40), (0, 50)]:
            x, y = cx + dx, top + dy
            d.polygon([(x, y - 5), (x + 2, y - 1), (x + 5, y), (x + 2, y + 1),
                       (x, y + 5), (x - 2, y + 1), (x - 5, y), (x - 2, y - 1)],
                      fill=BONE)
    elif kind == "bram":  # saku apron + jahitan
        for dx in (-16, 4):
            d.rectangle([cx + dx, top + 22, cx + dx + 14, top + 42],
                        outline=ac, width=2)
        d.line([cx - 20, top + 14, cx + 20, top + 14], fill=dk, width=3)
    elif kind == "garam":  # kristal garam berlian tersebar
        for (dx, dy) in [(-15, 8), (10, 14), (-6, 28), (16, 36), (-16, 44), (4, 52)]:
            x, y = cx + dx, top + dy
            d.polygon([(x, y - 6), (x + 4, y), (x, y + 6), (x - 4, y)],
                      fill=BONE, outline=INK)


def apply_interior(fr, kind, cx, top, bot):
    """Gambar pola di dalam alpha; lindungi piksel terang prop/wajah."""
    layer = Image.new("RGBA", fr.size, (0, 0, 0, 0))
    pattern(ImageDraw.Draw(layer), kind, cx, top, bot)
    fp, lp = fr.load(), layer.load()
    changed = 0
    for y in range(fr.height):
        for x in range(fr.width):
            if lp[x, y][3] < 128 or y < top - 8:
                continue
            o = fp[x, y]
            if o[3] < 128 or max(o[:3]) >= 175:
                continue
            if o != lp[x, y]:
                changed += 1
            fp[x, y] = lp[x, y]
    # rim-light tepi kiri + gelap dither bawah (volume, semua kind)
    for y in range(top - 8, fr.height):
        for x in range(fr.width):
            o = fp[x, y]
            if o[3] < 128 or max(o[:3]) >= 175:
                continue
            if x == 0 or fp[x - 1, y][3] < 128:
                fp[x, y] = (min(o[0] + 34, 168), min(o[1] + 38, 168),
                            min(o[2] + 22, 168), 255)
            elif y > bot - 6 and (x + y) % 2 == 0:
                fp[x, y] = (o[0] // 2, o[1] // 2, o[2] // 2, 255)
    return changed


def process_foe(kind):
    path = os.path.join(ART, kind + "_v145_sheet.png")
    im = Image.open(path).convert("RGBA")
    total = 0
    for idx in range(28):
        fr = im.crop((idx * 96, 0, idx * 96 + 96, 128))
        drop = {26: 16, 27: 34}.get(idx, 0)
        top = (56 if kind == "dog" else 44) + drop // 2
        total += apply_interior(fr, kind, 48 + LEAN.get(idx, 0), top, 112)
        im.paste(fr, (idx * 96, 0))
    im.save(path)
    return total


def process_party(kind):
    path = os.path.join(ART, kind + "_kombo_sheet.png")
    im = Image.open(path).convert("RGBA")
    total = 0
    for idx in range(im.width // 80):
        fr = im.crop((idx * 80, 0, idx * 80 + 80, 112))
        total += apply_interior(fr, kind, 40, 38, 98)
        im.paste(fr, (idx * 80, 0))
    im.save(path)
    return total


def face_cell(d, ox, oy, expr, dog):
    """Satu frame wajah pixel 36x28 di (ox,oy)."""
    ink = (8, 10, 6, 255); bone = (217, 207, 180, 255)
    blood = (180, 35, 48, 255); dark = (42, 20, 14, 255)
    # bayangan dudukan wajah (menyatu ke kepala, bukan kotak)
    d.ellipse([ox + 3, oy + 2, ox + 33, oy + 26], fill=(6, 8, 5, 110))
    if dog:
        if expr == "MARAH":  # telinga rebah, mata merah, taring
            d.polygon([(ox + 4, oy + 8), (ox + 12, oy + 3), (ox + 10, oy + 11)], fill=ink)
            d.line([ox + 12, oy + 10, ox + 20, oy + 12], fill=blood, width=3)
            d.rectangle([ox + 18, oy + 18, ox + 34, oy + 24], fill=dark)
            for dx in (20, 26, 32):
                d.polygon([(ox + dx, oy + 18), (ox + dx + 3, oy + 18),
                           (ox + dx + 1, oy + 23)], fill=bone)
        elif expr == "TAKUT":  # telinga rata, mata bulat, mulut kecil
            d.line([ox + 4, oy + 6, ox + 14, oy + 9], fill=ink, width=4)
            d.ellipse([ox + 13, oy + 9, ox + 21, oy + 17], fill=bone)
            d.ellipse([ox + 16, oy + 11, ox + 19, oy + 14], fill=ink)
            d.ellipse([ox + 27, oy + 19, ox + 33, oy + 24], fill=dark)
        else:  # LUKA: mata tertutup luka, darah, taring patah
            d.line([ox + 12, oy + 9, ox + 20, oy + 13], fill=ink, width=3)
            d.line([ox + 12, oy + 13, ox + 20, oy + 9], fill=blood, width=2)
            d.line([ox + 17, oy + 13, ox + 18, oy + 22], fill=blood, width=3)
            d.rectangle([ox + 20, oy + 19, ox + 34, oy + 24], fill=dark)
            d.polygon([(ox + 23, oy + 19), (ox + 26, oy + 19), (ox + 24, oy + 22)], fill=bone)
        return
    if expr == "MARAH":
        d.line([ox + 4, oy + 5, ox + 15, oy + 11], fill=ink, width=4)
        d.line([ox + 32, oy + 5, ox + 21, oy + 11], fill=ink, width=4)
        d.line([ox + 6, oy + 13, ox + 14, oy + 14], fill=blood, width=3)
        d.line([ox + 30, oy + 13, ox + 22, oy + 14], fill=blood, width=3)
        d.rectangle([ox + 11, oy + 20, ox + 25, oy + 26], fill=dark)
        for dx in (13, 17, 21):
            d.polygon([(ox + dx, oy + 20), (ox + dx + 3, oy + 20),
                       (ox + dx + 1, oy + 25)], fill=bone)
    elif expr == "TAKUT":
        d.line([ox + 5, oy + 7, ox + 14, oy + 4], fill=ink, width=3)
        d.line([ox + 31, oy + 7, ox + 22, oy + 4], fill=ink, width=3)
        for cx in (10, 26):
            d.ellipse([ox + cx - 4, oy + 9, ox + cx + 4, oy + 17], fill=bone)
            d.ellipse([ox + cx - 1, oy + 10, ox + cx + 2, oy + 13], fill=ink)
        d.ellipse([ox + 15, oy + 20, ox + 21, oy + 27], fill=dark)
        d.polygon([(ox + 30, oy + 12), (ox + 33, oy + 18), (ox + 28, oy + 18)],
                  fill=(120, 150, 110, 255))  # keringat hijau busuk
    else:  # LUKA
        d.line([ox + 5, oy + 8, ox + 14, oy + 11], fill=ink, width=4)
        d.line([ox + 22, oy + 6, ox + 31, oy + 4], fill=ink, width=3)
        d.line([ox + 6, oy + 14, ox + 14, oy + 15], fill=ink, width=3)
        d.line([ox + 22, oy + 13, ox + 30, oy + 14], fill=blood, width=3)
        d.line([ox + 28, oy + 14, ox + 29, oy + 24], fill=blood, width=3)
        d.line([ox + 11, oy + 23, ox + 25, oy + 20], fill=ink, width=3)
        for dx in (14, 18, 22):
            d.line([ox + dx, oy + 20, ox + dx, oy + 24], fill=bone, width=2)


def make_face_sheet():
    im = Image.new("RGBA", (108, 56), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cells = {}
    for row, dog in enumerate((False, True)):
        for col, expr in enumerate(("MARAH", "LUKA", "TAKUT")):
            face_cell(d, col * 36, row * 28, expr, dog)
            cell = im.crop((col * 36, row * 28, col * 36 + 36, row * 28 + 28))
            cells[("dog_" if dog else "") + expr] = \
                sum(1 for p in cell.getdata() if p[3] > 128)
    im.save(os.path.join(ART, "face_v150_sheet.png"))
    return cells


def font(sz):
    try:
        return ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)
    except Exception:
        return ImageFont.load_default()


def main():
    qa = {"interior_changed": {}, "face_cells_alpha": {}}
    for kind in FOE:
        qa["interior_changed"][kind] = process_foe(kind)
        print(kind, "interior piksel digambar ulang", qa["interior_changed"][kind])
    for kind in PARTY:
        qa["interior_changed"][kind] = process_party(kind)
        print(kind, "interior piksel digambar ulang", qa["interior_changed"][kind])
    qa["face_cells_alpha"] = make_face_sheet()
    print("face sheet", qa["face_cells_alpha"])
    # contact sheet stance
    cols, cw, ch = 5, 150, 216
    kinds = FOE + PARTY
    rows = (len(kinds) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * cw, rows * ch), (8, 10, 6, 255))
    d = ImageDraw.Draw(sheet)
    for i, kind in enumerate(kinds):
        if kind in PARTY:
            im = Image.open(os.path.join(ART, kind + "_kombo_sheet.png")).convert("RGBA")
            fr = im.crop((48 * 80, 0, 49 * 80, 112)).resize((112, 157), Image.NEAREST)
        else:
            im = Image.open(os.path.join(ART, kind + "_v145_sheet.png")).convert("RGBA")
            fr = im.crop((18 * 96, 0, 19 * 96, 128)).resize((120, 160), Image.NEAREST)
        x, y = (i % cols) * cw + 15, (i // cols) * ch + 6
        sheet.alpha_composite(fr, (x, y))
        d.text((x + 2, y + 166), kind.upper(), fill=(217, 207, 180, 255), font=font(14))
    sheet.save(os.path.join(QC, "karakter-v150.png"))
    # GIF wajah pixel ASLI dari sheet di atas sprite stance
    face = Image.open(os.path.join(ART, "face_v150_sheet.png")).convert("RGBA")
    gif = []
    for col, expr in enumerate(("MARAH", "LUKA", "TAKUT")):
        canvas = Image.new("RGB", (760, 320), (10, 13, 8))
        gd = ImageDraw.Draw(canvas)
        gd.text((18, 10), "FRAME WAJAH PIXEL v150 - " + expr,
                fill=(236, 226, 196), font=font(20))
        cell = face.crop((col * 36, 0, col * 36 + 36, 28)).resize((72, 56), Image.NEAREST)
        for ci, kind in enumerate(("guard", "boss", "wraith", "sipir_sumur")):
            im = Image.open(os.path.join(ART, kind + "_v145_sheet.png")).convert("RGBA")
            fr = im.crop((18 * 96, 0, 19 * 96, 128)).resize((144, 192), Image.NEAREST)
            x = 30 + ci * 180
            canvas.paste(fr, (x, 70), fr)
            canvas.paste(cell, (x + 36, 70 + 30), cell)
        gif.append(canvas)
    gif[0].save(os.path.join(QC, "wajah-pixel-v150.gif"), save_all=True,
                append_images=gif[1:], duration=700, loop=0)
    json.dump(qa, open(os.path.join(QC, "qa-v150.json"), "w"), indent=1)
    print("QC v150 ok")


if __name__ == "__main__":
    main()
