#!/usr/bin/env python3
"""Penjara Tudor v149 siklus 6: siluet BARU per kind (bukan recolor).

Audit v148 jujur: identitas = ramp warna di atas geometri template
yang sama. v149 menambahkan ekstensi siluet khas per kind DIGAMBAR DI
BELAKANG sprite lama (pauldron+plume guard, jubah-A cultist, sayap
kelelawar boss, shred kabut wraith, air terjun rambut Sela, perisai
kotak sipir, tudung bungkuk isolasi, topi lebar basah sumur, balok
timbang penakar, punuk compang tahanan, tas arsip petugas, jubah
segitiga pemuja, ekor syal tahanan2, corong telinga pendengar,
duri punggung anjing; party: ekor duster hero, rambut Sela, bahu
raksasa Bram, tudung runcing Garam). Piksel lama tidak disentuh;
mask limb diperluas ke piksel baru via klasifikasi v146 (special
persis v147 tetap), highlight terang/redup tanpa bulat tetap sejajar.
Palet horror dark retro dithered: hitam/hijau busuk/darah/tulang.
Idempoten: bentuk yang sama di belakang sprite yang sama.
"""
import os, json, math, sys
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
MASK = os.path.join(REPO, "assets/mask")
QC = os.path.join(REPO, "qc/v149-after")
os.makedirs(QC, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, "tools"))
import draw_v146 as v146  # LIMBS, SHEET, classify_*

INK = (8, 10, 6, 255); BONE = (217, 207, 180, 255)
BLOOD = (150, 28, 40, 255); BLOOD_D = (66, 8, 16, 255)
GOLD = (201, 168, 58, 255)
# (gelap, tengah, aksen) per kind mengikuti ramp v148
COL = {
    "guard": ((24, 30, 18), (74, 84, 40), (168, 128, 42)),
    "cultist": ((30, 24, 16), (86, 68, 42), (196, 164, 104)),
    "boss": ((22, 16, 16), (74, 50, 48), (180, 35, 48)),
    "wraith": ((26, 30, 28), (82, 90, 80), (176, 182, 158)),
    "sela_wraith": ((28, 24, 30), (84, 74, 86), (178, 164, 180)),
    "sipir": ((22, 28, 26), (70, 82, 76), (156, 170, 158)),
    "sipir_isolasi": ((24, 28, 32), (76, 88, 94), (166, 180, 184)),
    "sipir_sumur": ((16, 30, 30), (54, 86, 78), (140, 176, 158)),
    "penakar": ((30, 28, 16), (88, 82, 48), (190, 150, 52)),
    "prisoner": ((28, 24, 20), (84, 72, 60), (176, 154, 128)),
    "petugas": ((20, 24, 32), (66, 78, 96), (152, 168, 190)),
    "pemuja": ((32, 26, 14), (94, 74, 40), (204, 154, 64)),
    "tahanan2": ((26, 26, 24), (82, 82, 74), (176, 176, 162)),
    "pendengar": ((16, 28, 28), (54, 84, 76), (142, 174, 154)),
    "dog": ((30, 24, 18), (92, 72, 54), (186, 154, 120)),
    "hero": ((24, 30, 18), (74, 84, 40), (180, 35, 48)),
    "sela": ((28, 20, 28), (84, 66, 78), (178, 150, 164)),
    "bram": ((30, 26, 16), (92, 78, 48), (186, 162, 108)),
    "garam": ((28, 30, 26), (90, 92, 80), (188, 190, 172)),
}
FOE = ["guard", "cultist", "boss", "wraith", "sela_wraith", "sipir",
       "sipir_isolasi", "sipir_sumur", "penakar", "prisoner", "petugas",
       "pemuja", "tahanan2", "pendengar", "dog"]
PARTY = ["hero", "sela", "bram", "garam"]
LEAN = v146.POSE_LEAN


def C(c):
    return c + (255,)


def silhouette(d, kind, cx, drop):
    """Ekstensi bentuk khas; cx pusat frame, drop geser pose mati."""
    dk, md, ac = [C(c) for c in COL[kind]]
    t = drop // 2  # badan atas turun separuh saat mati
    if kind == "guard":  # pauldron lebar + plume helm + tabard lurus
        for s in (-1, 1):
            d.polygon([(cx + s * 14, 34 + t), (cx + s * 34, 30 + t),
                       (cx + s * 36, 46 + t), (cx + s * 20, 52 + t)], fill=md, outline=INK)
            d.line([cx + s * 18, 36 + t, cx + s * 33, 33 + t], fill=ac, width=2)
        d.polygon([(cx - 3, 16 + t), (cx + 3, 16 + t), (cx + 2, 2 + t),
                   (cx, -2 + t), (cx - 2, 2 + t)], fill=BLOOD, outline=INK)
        d.rectangle([cx - 20, 78 + t, cx + 20, 112], fill=dk, outline=INK)
    elif kind == "cultist":  # tudung runcing tinggi + jubah A lebar
        d.polygon([(cx, -4 + t), (cx + 12, 22 + t), (cx - 12, 22 + t)], fill=dk, outline=INK)
        d.polygon([(cx - 12, 40 + t), (cx + 12, 40 + t), (cx + 34, 114),
                   (cx + 12, 108), (cx, 116), (cx - 12, 108), (cx - 34, 114)], fill=dk, outline=INK)
        d.line([cx - 26, 104, cx + 26, 104], fill=ac, width=2)
        # panji punggung tinggi kiri: beda dari pemuja segitiga
        d.line([cx - 30, 2 + t, cx - 30, 96], fill=INK, width=3)
        d.polygon([(cx - 30, 4 + t), (cx - 8, 10 + t), (cx - 30, 26 + t)], fill=BLOOD_D, outline=INK)
        d.polygon([(cx - 30, 30 + t), (cx - 14, 36 + t), (cx - 30, 48 + t)], fill=md, outline=INK)
    elif kind == "boss":  # sayap kelelawar + tanduk bahu + mahkota duri
        for s in (-1, 1):
            d.polygon([(cx + s * 16, 36 + t), (cx + s * 46, 14 + t),
                       (cx + s * 40, 44 + t), (cx + s * 46, 58 + t),
                       (cx + s * 34, 78 + t), (cx + s * 40, 104),
                       (cx + s * 20, 92)], fill=dk, outline=INK)
            d.line([cx + s * 18, 40 + t, cx + s * 42, 20 + t], fill=BLOOD_D, width=3)
            d.polygon([(cx + s * 20, 34 + t), (cx + s * 30, 18 + t),
                       (cx + s * 32, 36 + t)], fill=BONE, outline=INK)
        for dx in (-10, 0, 10):
            d.polygon([(cx + dx - 4, 14 + t), (cx + dx + 4, 14 + t),
                       (cx + dx, 0 + t)], fill=md, outline=INK)
    elif kind == "wraith":  # shred sayap kabut + ekor melayang compang
        for s in (-1, 1):
            for i in range(3):
                y0 = 38 + i * 16 + t
                d.polygon([(cx + s * 12, y0), (cx + s * (40 - i * 4), y0 + 8),
                           (cx + s * 14, y0 + 16)], fill=md if i % 2 else dk, outline=INK)
        for i in range(5):
            x = cx - 24 + i * 12
            d.polygon([(x - 5, 92), (x + 5, 92), (x, 118 + (i % 2) * 6)], fill=dk, outline=INK)
    elif kind == "sela_wraith":  # rambut air terjun + gaun lonceng
        for s in (-1, 1):
            d.polygon([(cx + s * 8, 10 + t), (cx + s * 22, 16 + t),
                       (cx + s * 26, 66 + t), (cx + s * 18, 78 + t),
                       (cx + s * 12, 40 + t)], fill=dk, outline=INK)
            d.line([cx + s * 18, 24 + t, cx + s * 22, 66 + t], fill=ac, width=2)
        d.polygon([(cx - 14, 70 + t), (cx + 14, 70 + t), (cx + 32, 114),
                   (cx, 106), (cx - 32, 114)], fill=md, outline=INK)
    elif kind == "sipir":  # perisai kotak besar kiri + papan bahu + rok lurus
        d.rectangle([cx - 42, 34 + t, cx - 18, 92 + t], fill=md, outline=INK)
        d.rectangle([cx - 38, 40 + t, cx - 22, 86 + t], outline=ac, width=2)
        d.line([cx - 30, 40 + t, cx - 30, 86 + t], fill=INK, width=2)
        for s in (-1, 1):
            d.rectangle([cx + min(s*14,s*30), 30 + t, cx + max(s*14,s*30), 38 + t], fill=dk, outline=INK)
        d.rectangle([cx - 18, 80 + t, cx + 22, 112], fill=dk, outline=INK)
    elif kind == "sipir_isolasi":  # tudung bungkuk panjang + lengan menjuntai
        d.polygon([(cx - 6, 4 + t), (cx + 14, 18 + t), (cx + 10, 40 + t),
                   (cx - 18, 34 + t), (cx - 20, 14 + t)], fill=dk, outline=INK)
        for s in (-1, 1):
            d.polygon([(cx + s * 16, 44 + t), (cx + s * 28, 48 + t),
                       (cx + s * 26, 104), (cx + s * 16, 96)], fill=md, outline=INK)
        d.polygon([(cx - 16, 76 + t), (cx + 16, 76 + t), (cx + 24, 114),
                   (cx - 24, 114)], fill=dk, outline=INK)
    elif kind == "sipir_sumur":  # topi lebar basah + badan tong + hem tetes
        d.ellipse([cx - 30, 12 + t, cx + 30, 26 + t], fill=dk, outline=INK)
        d.ellipse([cx - 30, 12 + t, cx + 30, 26 + t], outline=ac, width=2)
        for s in (-1, 1):
            d.polygon([(cx + s * 16, 42 + t), (cx + s * 32, 58 + t),
                       (cx + s * 30, 96), (cx + s * 16, 100)], fill=md, outline=INK)
        for i in range(6):
            x = cx - 25 + i * 10
            d.polygon([(x - 4, 98), (x + 4, 98), (x, 114)], fill=dk, outline=INK)
    elif kind == "penakar":  # topi tinggi + balok timbang lebar berpan
        d.rectangle([cx - 10, -2 + t, cx + 10, 18 + t], fill=dk, outline=INK)
        d.rectangle([cx - 16, 16 + t, cx + 16, 21 + t], fill=md, outline=INK)
        d.line([cx - 44, 52 + t, cx + 44, 46 + t], fill=GOLD, width=3)
        for s in (-1, 1):
            px_ = cx + s * 42
            py_ = 52 + t if s < 0 else 46 + t
            d.line([px_, py_, px_ - 8, py_ + 14], fill=ac, width=2)
            d.line([px_, py_, px_ + 8, py_ + 14], fill=ac, width=2)
            d.pieslice([px_ - 11, py_ + 8, px_ + 11, py_ + 24], 0, 180, fill=md, outline=INK)
        d.polygon([(cx - 12, 78 + t), (cx + 12, 78 + t), (cx + 16, 114),
                   (cx, 104), (cx - 16, 114)], fill=dk, outline=INK)
    elif kind == "prisoner":  # punuk + compang hem + bola borgol di kaki
        d.ellipse([cx - 30, 30 + t, cx - 4, 66 + t], fill=md, outline=INK)
        for i in range(6):
            x = cx - 26 + i * 10
            d.polygon([(x - 5, 92), (x + 5, 92), (x + (3 if i % 2 else -3), 112)], fill=dk, outline=INK)
        d.ellipse([cx + 24, 100, cx + 44, 118], fill=(52, 58, 44, 255), outline=INK)
        d.line([cx + 16, 96, cx + 30, 106], fill=ac, width=3)
    elif kind == "petugas":  # topi datar lebar + tas arsip kotak + mantel lurus
        d.rectangle([cx - 24, 14 + t, cx + 24, 22 + t], fill=dk, outline=INK)
        d.rectangle([cx + 18, 66 + t, cx + 42, 96 + t], fill=md, outline=INK)
        d.rectangle([cx + 22, 72 + t, cx + 38, 90 + t], outline=ac, width=2)
        d.rectangle([cx - 16, 76 + t, cx + 16, 114], fill=dk, outline=INK)
    elif kind == "pemuja":  # jubah segitiga kecil + tudung lilin runcing
        d.polygon([(cx, -2 + t), (cx + 10, 20 + t), (cx - 10, 20 + t)], fill=md, outline=INK)
        d.polygon([(cx - 10, 36 + t), (cx + 10, 36 + t), (cx + 30, 114),
                   (cx - 30, 114)], fill=dk, outline=INK)
        d.line([cx - 22, 100, cx + 22, 100], fill=ac, width=2)
        for i in range(7):  # halo duri lilin occult di belakang kepala
            a = math.radians(200 + i * 23)
            x0, y0 = cx + 16 * math.cos(a), 24 + t + 16 * math.sin(a)
            x1, y1 = cx + 27 * math.cos(a), 24 + t + 27 * math.sin(a)
            d.polygon([(x0 - 3, y0), (x0 + 3, y0), (x1, y1)], fill=ac, outline=INK)
        for s in (-1, 1):  # lengan lebar doa
            d.polygon([(cx + s * 12, 48 + t), (cx + s * 32, 62 + t),
                       (cx + s * 24, 78 + t), (cx + s * 12, 66 + t)], fill=md, outline=INK)
    elif kind == "tahanan2":  # ekor perban berkibar + bahu sobek miring
        for i in range(3):
            y0 = 16 + i * 7 + t
            d.polygon([(cx - 10, y0), (cx - 34 - i * 4, y0 + 6 + i * 4),
                       (cx - 12, y0 + 8)], fill=BONE if i % 2 else ac, outline=INK)
        d.polygon([(cx + 12, 34 + t), (cx + 34, 44 + t), (cx + 20, 58 + t),
                   (cx + 12, 48 + t)], fill=md, outline=INK)
        d.polygon([(cx - 14, 80 + t), (cx + 14, 80 + t), (cx + 20, 114),
                   (cx + 4, 104), (cx - 6, 114), (cx - 20, 106)], fill=dk, outline=INK)
    elif kind == "pendengar":  # corong telinga raksasa + penutup telinga
        d.polygon([(cx + 14, 58 + t), (cx + 44, 38 + t), (cx + 46, 78 + t),
                   (cx + 18, 74 + t)], fill=md, outline=INK)
        d.ellipse([cx + 38, 36 + t, cx + 50, 80 + t], fill=ac, outline=INK)
        for s in (-1, 1):
            d.ellipse([cx + s * 18 - 7, 18 + t, cx + s * 18 + 7, 44 + t], fill=dk, outline=INK)
        d.polygon([(cx - 14, 76 + t), (cx + 14, 76 + t), (cx + 24, 114),
                   (cx - 24, 114)], fill=dk, outline=INK)
    elif kind == "dog":  # duri hackles punggung + kalung duri + sengat besar
        for i in range(7):
            x = cx - 30 + i * 10
            y0 = 56 - (6 if 2 <= i <= 4 else 0) + t
            d.polygon([(x - 5, y0 + 8), (x + 5, y0 + 8), (x, y0 - 12)], fill=dk, outline=INK)
        for i in range(5):
            a = math.radians(200 + i * 35)
            x, y = cx + 24 + 12 * math.cos(a), 62 + t + 12 * math.sin(a)
            d.polygon([(x - 3, y), (x + 3, y), (x + 7 * math.cos(a), y + 7 * math.sin(a))],
                      fill=BONE, outline=INK)
        d.polygon([(cx - 40, 52 + t), (cx - 30, 44 + t), (cx - 28, 60 + t)], fill=BONE, outline=INK)


def party_silhouette(d, kind, cx):
    dk, md, ac = [C(c) for c in COL[kind]]
    if kind == "hero":  # ekor duster asimetris + brim lebar
        d.rectangle([cx - 22, 8, cx + 22, 14], fill=dk, outline=INK)
        d.polygon([(cx - 14, 62), (cx + 14, 62), (cx + 22, 104),
                   (cx + 6, 92), (cx - 4, 106), (cx - 20, 96)], fill=dk, outline=INK)
    elif kind == "sela":  # rambut air terjun lebar + gaun lonceng
        for s in (-1, 1):
            d.polygon([(cx + s * 7, 6), (cx + s * 20, 12), (cx + s * 23, 58),
                       (cx + s * 14, 66), (cx + s * 10, 30)], fill=dk, outline=INK)
        d.polygon([(cx - 12, 60), (cx + 12, 60), (cx + 26, 100),
                   (cx, 92), (cx - 26, 100)], fill=md, outline=INK)
    elif kind == "bram":  # bahu raksasa + janggut baji ke dada
        for s in (-1, 1):
            d.polygon([(cx + s * 12, 28), (cx + s * 34, 24), (cx + s * 36, 44),
                       (cx + s * 18, 50)], fill=md, outline=INK)
        d.polygon([(cx - 12, 24), (cx + 12, 24), (cx + 6, 52), (cx, 62),
                   (cx - 6, 52)], fill=dk, outline=INK)
    elif kind == "garam":  # tudung runcing tinggi + ekor compang
        d.polygon([(cx + 2, -4), (cx + 14, 20), (cx - 12, 20)], fill=dk, outline=INK)
        for i in range(5):
            x = cx - 20 + i * 10
            d.polygon([(x - 5, 78), (x + 5, 78), (x + (3 if i % 2 else -3), 102)],
                      fill=dk, outline=INK)


def dither_layer(im, kind):
    """Speckle Bayer gelap pada ekstensi saja (retro dithered)."""
    px = im.load()
    dk = C(COL[kind][0])
    for y in range(im.height):
        for x in range(im.width):
            if px[x, y][3] > 128 and (x + y) % 4 == 0 and px[x, y] not in (BONE, GOLD, BLOOD):
                px[x, y] = dk
    return im


def alpha_count(fr):
    return sum(1 for p in fr.getdata() if p[3] > 128)


def process_foe(kind):
    path = os.path.join(ART, kind + "_v145_sheet.png")
    im = Image.open(path).convert("RGBA")
    before = alpha_count(im.crop((18 * 96, 0, 19 * 96, 128)))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    for idx in range(28):
        fr = im.crop((idx * 96, 0, idx * 96 + 96, 128))
        layer = Image.new("RGBA", (96, 128), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        silhouette(d, kind, 48 + LEAN.get(idx, 0), {26: 16, 27: 34}.get(idx, 0))
        dither_layer(layer, kind)
        layer.alpha_composite(fr)  # sprite lama di atas: piksel lama utuh
        out.paste(layer, (idx * 96, 0))
    out.save(path)
    after = alpha_count(out.crop((18 * 96, 0, 19 * 96, 128)))
    return before, after


def process_party(kind):
    path = os.path.join(ART, kind + "_kombo_sheet.png")
    im = Image.open(path).convert("RGBA")
    front = {0, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 32, 33, 34, 35,
             40, 41, 42, 43, 44, 45, 46, 48, 49, 50, 51}
    before = alpha_count(im.crop((48 * 80, 0, 49 * 80, 112)))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    for idx in range(im.width // 80):
        fr = im.crop((idx * 80, 0, idx * 80 + 80, 112))
        if idx in front:
            layer = Image.new("RGBA", (80, 112), (0, 0, 0, 0))
            party_silhouette(ImageDraw.Draw(layer), kind, 40)
            dither_layer(layer, kind)
            layer.alpha_composite(fr)
            fr = layer
        out.paste(fr, (idx * 80, 0))
    out.save(path)
    return before, alpha_count(out.crop((48 * 80, 0, 49 * 80, 112)))


def extend_mask(kind):
    """Piksel siluet baru masuk mask via klasifikasi v146; special
    persis v147 tidak berubah (piksel lama mask tidak disentuh)."""
    sheet_name = v146.SHEET[kind]
    sheet = Image.open(os.path.join(ART, sheet_name + "_v145_sheet.png")).convert("RGBA")
    mpath = os.path.join(MASK, kind + "_battle_mask.png")
    mask = Image.open(mpath).convert("RGBA")
    sp, mp = sheet.load(), mask.load()
    limbs = v146.LIMBS[kind]
    added = 0
    for idx in range(28):
        for y in range(128):
            for x in range(96):
                if sp[idx * 96 + x, y][3] < 128 or mp[idx * 96 + x, y][3] > 128:
                    continue
                lid = (v146.classify_dog(idx, x, y) if sheet_name == "dog"
                       else v146.classify_biped(kind, idx, x, y))
                if lid is not None and lid not in limbs[:6] and sheet_name != "dog":
                    # zona special lama: piksel siluet baru bukan prop
                    lid = ("kaki_kanan" if x < 48 else "kaki_kiri") if y >= 100 else \
                          ("tangan_kanan" if x < 30 else "tangan_kiri" if x > 66 else
                           "kepala" if y < 40 else "torso")
                if lid is None or lid not in limbs:
                    continue
                mp[idx * 96 + x, y] = ((limbs.index(lid) + 1) * 24, 0, 0, 255)
                added += 1
    mask.save(mpath)
    return added


def font(sz):
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)
    except Exception:
        return ImageFont.load_default()


def main():
    qa = {"stance_alpha": {}, "mask_added": {}, "iou_stance": {}}
    for kind in FOE:
        b, a = process_foe(kind)
        qa["stance_alpha"][kind] = [b, a]
        print(kind, "siluet stance alpha", b, "->", a)
    for kind in PARTY:
        b, a = process_party(kind)
        qa["stance_alpha"][kind + "_kombo"] = [b, a]
        print(kind, "kombo stance alpha", b, "->", a)
    for kind in v146.LIMBS:
        qa["mask_added"][kind] = extend_mask(kind)
        print(kind, "mask piksel siluet baru", qa["mask_added"][kind])
    # IoU siluet stance antar kind: bukti bentuk beda, bukan recolor
    masks = {}
    for kind in FOE:
        im = Image.open(os.path.join(ART, kind + "_v145_sheet.png")).convert("RGBA")
        fr = im.crop((18 * 96, 0, 19 * 96, 128))
        masks[kind] = {i for i, p in enumerate(fr.getdata()) if p[3] > 128}
    worst = []
    for i, a in enumerate(FOE):
        for b in FOE[i + 1:]:
            inter = len(masks[a] & masks[b]); union = len(masks[a] | masks[b])
            worst.append((round(inter / union, 3), a, b))
    worst.sort(reverse=True)
    qa["iou_stance"] = {"max_pair": worst[0], "top5": worst[:5]}
    print("IoU siluet stance tertinggi:", worst[:5])
    # contact sheet stance semua kind + party stance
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
    sheet.save(os.path.join(QC, "karakter-v149.png"))
    # GIF ekspresi wajah sprite: glyph sama dengan runtime _face149
    gif = []
    for expr in ("MARAH", "LUKA", "TAKUT", ""):
        canvas = Image.new("RGB", (760, 300), (10, 13, 8))
        gd = ImageDraw.Draw(canvas)
        gd.text((18, 10), "EKSPRESI WAJAH SPRITE v149 - " + (expr or "NETRAL"),
                fill=(236, 226, 196), font=font(20))
        for ci, kind in enumerate(("guard", "boss", "wraith", "sipir_sumur")):
            im = Image.open(os.path.join(ART, kind + "_v145_sheet.png")).convert("RGBA")
            fr = im.crop((18 * 96, 0, 19 * 96, 128)).resize((144, 192), Image.NEAREST)
            x = 30 + ci * 180
            canvas.paste(fr, (x, 60), fr)
            # wajah: pusat kepala frame (48,29) skala 1.5
            hx, hy, s = x + 72, 60 + 44, 1.5
            ink = (8, 10, 6); bone = (217, 207, 180); blood = (180, 35, 48)
            if expr == "MARAH":
                gd.line([hx - 14 * s, hy - 8 * s, hx - 3 * s, hy - 2 * s], fill=ink, width=4)
                gd.line([hx + 14 * s, hy - 8 * s, hx + 3 * s, hy - 2 * s], fill=ink, width=4)
                gd.rectangle([hx - 6 * s, hy + 8 * s, hx + 6 * s, hy + 13 * s], fill=(42, 20, 14))
                for dx in (-4, 0, 4):
                    gd.polygon([(hx + dx * s - 2, hy + 8 * s), (hx + dx * s + 2, hy + 8 * s),
                                (hx + dx * s, hy + 12 * s)], fill=bone)
            elif expr == "TAKUT":
                gd.line([hx - 13 * s, hy - 10 * s, hx - 3 * s, hy - 12 * s], fill=ink, width=4)
                gd.line([hx + 13 * s, hy - 10 * s, hx + 3 * s, hy - 12 * s], fill=ink, width=4)
                for sgn in (-1, 1):
                    gd.ellipse([hx + sgn * 7 * s - 4, hy - 3 * s, hx + sgn * 7 * s + 4, hy + 3 * s], fill=bone)
                    gd.ellipse([hx + sgn * 7 * s - 1, hy - s, hx + sgn * 7 * s + 1, hy + s], fill=ink)
                gd.ellipse([hx - 3 * s, hy + 8 * s, hx + 3 * s, hy + 14 * s], fill=(42, 20, 14))
            elif expr == "LUKA":
                gd.line([hx - 12 * s, hy - 6 * s, hx - 3 * s, hy - 3 * s], fill=ink, width=4)
                gd.line([hx + 3 * s, hy - 8 * s, hx + 12 * s, hy - 10 * s], fill=ink, width=4)
                gd.line([hx - 10 * s, hy, hx - 4 * s, hy + 2 * s], fill=ink, width=4)
                gd.line([hx + 4 * s, hy - s, hx + 10 * s, hy + s], fill=blood, width=4)
                gd.line([hx - 6 * s, hy + 11 * s, hx + 6 * s, hy + 8 * s], fill=ink, width=4)
                gd.line([hx + 9 * s, hy + 2 * s, hx + 10 * s, hy + 12 * s], fill=blood, width=3)
        gif.append(canvas)
    gif[0].save(os.path.join(QC, "siluet-ekspresi-v149.gif"), save_all=True,
                append_images=gif[1:], duration=650, loop=0)
    json.dump(qa, open(os.path.join(QC, "qa-v149.json"), "w"), indent=1)
    print("QC v149 ok")


if __name__ == "__main__":
    main()
