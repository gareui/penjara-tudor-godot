#!/usr/bin/env python3
"""Penjara Tudor v147 siklus 4: poles batas v146.

- Sheet musuh/boss/NPC (15 x 28 frame 96x128) + party kombo (4 x 52
  frame 80x112) dipoles volume/ekspresi: rim light sisi lentera,
  bayangan sisi jauh, dither gelap badan bawah, alis/mata/gigi,
  gore streak. Idempoten (gambar ulang piksel yang sama).
- Segmentasi special lebih tepat: prop special (gelang kunci,
  lentera lilin, topeng, perisai, rantai borgol, sayap kabut, panji,
  rantai Sela, kerudung, ember, rantai basah, rahang ukur, gulungan
  rantai, rahang+ekor anjing) digambar ulang sebagai bentuk khas di
  sheet, dan mask special = piksel bentuk itu persis (bukan lagi
  zona elips geometri v146 yang ikut menelan lengan/torso).
- Mask limb lain tetap klasifikasi geometri v146 di atas alpha.
- Anchor centroid frame stance 18 dihitung ulang -> qa-v147.json.
Artstyle Klein: horror dark retro dithered, hitam / hijau kekuningan
busuk / merah darah / krem tulang, tarot occult orisinal.
"""
import os, json, math, sys
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
MASK = os.path.join(REPO, "assets/mask")
QC = os.path.join(REPO, "qc/v147-after")
os.makedirs(QC, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, "tools"))
import draw_v146 as v146  # LIMBS, SHEET, SH, POSE_LEAN, classify_*

INK = (11, 13, 8, 255); MOSS_L = (168, 170, 96, 255); MOSS = (122, 132, 62, 255)
BONE = (217, 207, 180, 255); BONE_L = (236, 226, 196, 255)
BLOOD = (150, 28, 40, 255); BLOOD_D = (66, 8, 16, 255); GOLD = (201, 168, 58, 255)
DARK = (24, 30, 18, 255); MID = (52, 58, 44, 255); SKIN = (176, 138, 94, 255)

FOE_SHEETS = ["guard", "cultist", "boss", "wraith", "sela_wraith", "sipir",
              "sipir_isolasi", "sipir_sumur", "penakar", "prisoner", "petugas",
              "pemuja", "tahanan2", "pendengar", "dog"]
PARTY = ["hero", "sela", "bram", "garam"]

# pusat prop special frame stance (dari SPECIAL v146, digeser lean pose)
SPECIAL_C = {
    "guard": {"gelang_kunci": (24, 90)},
    "cultist": {"lentera_lilin": (76, 88)},
    "boss": {"topeng": (52, 22)},
    "sipir": {"perisai": (18, 62), "rantai_borgol": (76, 90)},
    "sipir_isolasi": {"perisai": (18, 62), "rantai_borgol": (76, 90)},
    "wraith": {"sayap_kabut": (20, 62), "panji": (78, 62)},
    "sela_wraith": {"rantai": (24, 92), "kerudung": (54, 20)},
    "sipir_sumur": {"ember_sumur": (78, 92), "rantai_basah": (25, 50)},
    "penakar": {"rahang_ukur": (72, 84), "gulungan_rantai": (25, 50)},
    "dog": {"rahang": (84, 72), "ekor_sengat": (12, 58)},
}
SPECIAL_C["guard_elite"] = SPECIAL_C["guard"]
SPECIAL_C["cultist_elite"] = SPECIAL_C["cultist"]
SPECIAL_C["dog_elite"] = SPECIAL_C["dog"]


def font(sz):
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)
    except Exception:
        return ImageFont.load_default()


def lean_drop(idx):
    return v146.POSE_LEAN.get(idx, 0), {26: 16, 27: 34}.get(idx, 0)


def draw_special(d, lid, cx, cy):
    """Gambar bentuk prop khas; kembalikan daftar piksel (x,y) bentuknya
    lewat mask sementara yang digambar bersamaan oleh pemanggil."""
    if lid == "gelang_kunci":  # gelang + 3 kunci emas menjuntai
        d.ellipse([cx - 6, cy - 9, cx + 6, cy + 3], outline=GOLD, width=2)
        for i, dx in enumerate((-5, 0, 5)):
            d.line([cx + dx, cy + 2, cx + dx, cy + 11], fill=GOLD, width=2)
            d.rectangle([cx + dx, cy + 8, cx + dx + 3, cy + 10], fill=GOLD)
    elif lid == "lentera_lilin":  # sangkar lentera + nyala lilin
        d.rectangle([cx - 7, cy - 12, cx + 7, cy + 12], outline=INK, width=2)
        d.rectangle([cx - 5, cy - 9, cx + 5, cy + 9], fill=(52, 44, 22, 255))
        d.polygon([(cx, cy - 7), (cx - 3, cy + 2), (cx + 3, cy + 2)], fill=GOLD)
        d.rectangle([cx - 2, cy + 2, cx + 2, cy + 9], fill=BONE)
        d.line([cx, cy - 12, cx, cy - 17], fill=INK, width=2)
    elif lid == "topeng":  # topeng tulang separuh wajah + mata darah
        d.polygon([(cx - 8, cy - 11), (cx + 8, cy - 9), (cx + 7, cy + 8),
                   (cx, cy + 13), (cx - 7, cy + 7)], fill=BONE)
        d.ellipse([cx - 5, cy - 4, cx - 1, cy + 1], fill=INK)
        d.ellipse([cx + 2, cy - 4, cx + 6, cy + 1], fill=BLOOD)
        d.line([cx - 4, cy + 7, cx + 4, cy + 7], fill=BLOOD_D, width=2)
        d.line([cx - 8, cy - 11, cx + 8, cy - 9], fill=GOLD, width=2)
    elif lid == "perisai":  # pelat perisai besi + bos tengah + paku
        d.polygon([(cx - 8, cy - 22), (cx + 8, cy - 22), (cx + 8, cy + 10),
                   (cx, cy + 23), (cx - 8, cy + 10)], fill=MID)
        d.polygon([(cx - 8, cy - 22), (cx, cy - 22), (cx, cy + 23),
                   (cx - 8, cy + 10)], fill=(74, 84, 40, 255))
        d.ellipse([cx - 3, cy - 4, cx + 3, cy + 3], fill=GOLD)
        for dy in (-18, 14):
            d.ellipse([cx - 6, cy + dy, cx - 3, cy + dy + 3], fill=BONE)
            d.ellipse([cx + 3, cy + dy, cx + 6, cy + dy + 3], fill=BONE)
        d.line([cx, cy - 22, cx, cy + 23], fill=INK, width=1)
    elif lid in ("rantai_borgol", "rantai", "rantai_basah", "gulungan_rantai"):
        # mata rantai berselang-seling (bentuk, bukan gumpalan)
        n = 5 if lid in ("rantai_basah", "gulungan_rantai") else 4
        for i in range(n):
            x = cx - 6 + (i % 2) * 7
            y = cy - 14 + i * 7
            d.ellipse([x, y, x + 9, y + 7], outline=BONE if i % 2 else MOSS_L, width=2)
        if lid == "rantai_basah":  # tetes air kanal
            for dx, dy in ((-7, 16), (4, 19)):
                d.polygon([(cx + dx, cy + dy), (cx + dx - 2, cy + dy + 5),
                           (cx + dx + 2, cy + dy + 5)], fill=(122, 160, 140, 255))
    elif lid == "sayap_kabut":  # bulu sayap kabut berlapis
        for i in range(5):
            y = cy - 24 + i * 11
            d.polygon([(cx + 7, y), (cx - 8, y + 7), (cx + 5, y + 11)],
                      fill=MOSS if i % 2 else MID)
        d.line([cx + 7, cy - 26, cx + 5, cy + 26], fill=BONE, width=2)
    elif lid == "panji":  # kain panji darah + berlian tulang
        d.line([cx - 6, cy - 28, cx - 6, cy + 28], fill=INK, width=3)
        d.polygon([(cx - 5, cy - 26), (cx + 9, cy - 20), (cx + 6, cy + 6),
                   (cx - 5, cy + 14)], fill=BLOOD_D)
        d.polygon([(cx + 1, cy - 14), (cx + 5, cy - 8), (cx + 1, cy - 2),
                   (cx - 3, cy - 8)], fill=BONE)
    elif lid == "kerudung":  # kerudung wajah pucat + mata hampa
        d.polygon([(cx - 8, cy - 12), (cx + 8, cy - 12), (cx + 6, cy + 12),
                   (cx, cy + 16), (cx - 6, cy + 12)], fill=(201, 190, 160, 255))
        d.ellipse([cx - 5, cy - 3, cx - 1, cy + 2], fill=INK)
        d.ellipse([cx + 2, cy - 3, cx + 6, cy + 2], fill=INK)
        d.line([cx - 3, cy + 9, cx + 3, cy + 9], fill=BLOOD_D, width=2)
    elif lid == "ember_sumur":  # ember besi + air + pegangan
        d.arc([cx - 8, cy - 18, cx + 8, cy - 2], 180, 360, fill=BONE, width=2)
        d.polygon([(cx - 9, cy - 8), (cx + 9, cy - 8), (cx + 6, cy + 13),
                   (cx - 6, cy + 13)], fill=MID)
        d.ellipse([cx - 9, cy - 11, cx + 9, cy - 5], fill=(70, 110, 96, 255))
        d.line([cx - 8, cy + 2, cx + 8, cy + 2], fill=GOLD, width=2)
    elif lid == "rahang_ukur":  # rahang kaliper alat ukur
        d.line([cx - 8, cy - 14, cx + 2, cy + 12], fill=BONE, width=3)
        d.line([cx + 9, cy - 14, cx + 2, cy + 12], fill=MOSS_L, width=3)
        d.ellipse([cx - 2, cy - 6, cx + 5, cy + 1], fill=GOLD)
        for i in range(4):
            d.line([cx - 7 + i * 2, cy - 10 + i * 5, cx - 3 + i * 2, cy - 10 + i * 5],
                   fill=INK, width=1)
    elif lid == "rahang":  # rahang anjing: moncong + taring + lidah
        d.polygon([(cx - 12, cy - 8), (cx + 10, cy - 4), (cx + 11, cy + 2),
                   (cx - 10, cy + 4)], fill=(92, 74, 52, 255))
        d.polygon([(cx - 10, cy + 5), (cx + 9, cy + 4), (cx + 6, cy + 11),
                   (cx - 8, cy + 11)], fill=(74, 58, 40, 255))
        for dx in (-4, 2, 8):
            d.polygon([(cx + dx, cy + 3), (cx + dx + 3, cy + 3), (cx + dx + 1, cy + 9)],
                      fill=BONE_L)
        d.polygon([(cx + 1, cy + 8), (cx + 7, cy + 8), (cx + 5, cy + 14)],
                  fill=BLOOD)
        d.ellipse([cx + 7, cy - 7, cx + 12, cy - 2], fill=INK)
    elif lid == "ekor_sengat":  # ekor melengkung + sengat tulang
        pts = [(cx + 8, cy + 14), (cx + 2, cy + 2), (cx - 2, cy - 8), (cx - 1, cy - 16)]
        d.line(pts, fill=(74, 58, 40, 255), width=5)
        d.polygon([(cx - 5, cy - 15), (cx + 3, cy - 15), (cx - 1, cy - 26)],
                  fill=BONE)
        d.ellipse([cx - 4, cy - 17, cx + 2, cy - 12], fill=BLOOD)


def polish_frame(im, idx, kind):
    """Volume + ekspresi satu frame 96x128 (di tempat)."""
    px = im.load()
    alpha = [[px[x, y][3] > 128 for x in range(96)] for y in range(128)]
    for y in range(128):
        for x in range(96):
            if not alpha[y][x]:
                continue
            left = x == 0 or not alpha[y][x - 1]
            right = x == 95 or not alpha[y][x + 1]
            top = y == 0 or not alpha[y - 1][x]
            if (left or top) and y < 112:  # rim cahaya lentera kiri-atas
                px[x, y] = MOSS_L if kind not in ("boss", "wraith", "sela_wraith") else BONE
            elif right and y < 112:  # sisi jauh gelap = volume
                px[x, y] = INK
            elif y > 92 and (x + y) % 4 == 0 and px[x, y] not in (GOLD, BONE, BONE_L):
                px[x, y] = DARK  # dither badan bawah
    d = ImageDraw.Draw(im)
    lean, drop = lean_drop(idx)
    if kind == "dog":
        # mata waspada + telinga + rusuk + cakar (ekspresi/volume)
        cx, cy = 70 + lean, 52 + drop // 2
        d.ellipse([cx, cy, cx + 4, cy + 4], fill=BLOOD)
        d.line([cx - 2, cy - 3, cx + 6, cy - 1], fill=INK, width=2)
        d.polygon([(58 + lean, 44 + drop // 2), (64 + lean, 34 + drop // 2),
                   (67 + lean, 46 + drop // 2)], fill=DARK)
        for i in range(3):  # rusuk kurus
            x = 38 + i * 8 + lean
            d.arc([x, 62, x + 10, 88], 300, 80, fill=MOSS, width=2)
        return
    if 9 <= idx <= 17:
        return  # tampak belakang: tanpa wajah
    cx = 48 + lean
    top = 14 + drop + (3 if idx in (20, 25) else 0)
    ey = top + 15
    if 1 <= idx <= 8:  # samping: satu mata + alis miring
        d.line([cx + 2, ey - 4, cx + 9, ey - 2], fill=INK, width=2)
        d.ellipse([cx + 5, ey, cx + 8, ey + 3], fill=BLOOD if kind in ("boss", "wraith") else INK)
    else:  # depan/stance: dua mata, alis waspada, mulut gigi tipis
        d.line([cx - 9, ey - 4, cx - 2, ey - 2], fill=INK, width=2)
        d.line([cx + 9, ey - 4, cx + 2, ey - 2], fill=INK, width=2)
        d.ellipse([cx - 7, ey, cx - 4, ey + 3], fill=BLOOD if kind in ("boss", "wraith", "sela_wraith") else INK)
        d.ellipse([cx + 4, ey, cx + 7, ey + 3], fill=BLOOD if kind in ("boss", "wraith", "sela_wraith") else INK)
        if idx >= 18:  # battle: gigi menggeram
            d.line([cx - 4, ey + 9, cx + 4, ey + 9], fill=BONE, width=2)
    # gore streak torso (deterministik per kind)
    seed = sum(ord(c) for c in kind)
    for i in range(2):
        x = cx - 8 + ((seed + i * 7) % 15)
        d.line([x, 62 + drop, x + 2, 76 + drop], fill=BLOOD_D, width=2)


def polish_party(name):
    path = os.path.join(ART, name + "_kombo_sheet.png")
    im = Image.open(path).convert("RGBA")
    fw, fh = 80, 112
    for idx in range(im.width // fw):
        fr = im.crop((idx * fw, 0, idx * fw + fw, fh))
        px = fr.load()
        alpha = [[px[x, y][3] > 128 for x in range(fw)] for y in range(fh)]
        for y in range(fh):
            for x in range(fw):
                if not alpha[y][x]:
                    continue
                if (x == 0 or not alpha[y][x - 1] or y == 0 or not alpha[y - 1][x]) and y < 100:
                    px[x, y] = MOSS_L
                elif (x == fw - 1 or not alpha[y][x + 1]) and y < 100:
                    px[x, y] = INK
                elif y > 82 and (x + y) % 4 == 0 and px[x, y] not in (GOLD, BONE, BONE_L):
                    px[x, y] = DARK
        d = ImageDraw.Draw(fr)
        if idx not in range(23, 32):  # bukan tampak belakang
            # mata/alis kecil di zona kepala tengah-atas
            d.line([33, 26, 38, 28], fill=INK, width=2)
            d.line([47, 26, 42, 28], fill=INK, width=2)
            d.ellipse([35, 30, 38, 33], fill=INK)
            d.ellipse([43, 30, 46, 33], fill=INK)
        im.paste(fr, (idx * fw, 0))
    im.save(path)
    return im.size


def make_sheet_and_mask(kind):
    sheet_name = v146.SHEET[kind]
    im = Image.open(os.path.join(ART, sheet_name + "_v145_sheet.png")).convert("RGBA")
    # piksel special persis per frame: {idx: {lid: set((x,y))}}
    special_px = {}
    for idx in range(28):
        fr = im.crop((idx * 96, 0, idx * 96 + 96, 128))
        polish_frame(fr, idx, sheet_name)
        d = ImageDraw.Draw(fr)
        lean, drop = lean_drop(idx)
        special_px[idx] = {}
        for lid, (cx, cy) in SPECIAL_C.get(kind, {}).items():
            # gambar di mask sementara dulu untuk tahu piksel persisnya
            tmp = Image.new("RGBA", (96, 128), (0, 0, 0, 0))
            td = ImageDraw.Draw(tmp)
            draw_special(td, lid, cx + lean, cy + drop // 2)
            draw_special(d, lid, cx + lean, cy + drop // 2)
            tp = tmp.load()
            special_px[idx][lid] = {(x, y) for y in range(128) for x in range(96)
                                    if tp[x, y][3] > 128}
        im.paste(fr, (idx * 96, 0))
    if kind == sheet_name:  # elite memakai sheet dasar yang sama
        im.save(os.path.join(ART, sheet_name + "_v145_sheet.png"))
    # mask: special = piksel prop persis; sisanya klasifikasi v146
    out = Image.new("RGBA", (2688, 128), (0, 0, 0, 0))
    px = out.load(); sp = im.load()
    limbs = v146.LIMBS[kind]
    cover18 = {}; special18 = {}
    for idx in range(28):
        # peta piksel -> special (prioritas bentuk prop)
        smap = {}
        for lid, pts in special_px[idx].items():
            for p in pts:
                smap[p] = lid
        for y in range(128):
            for x in range(96):
                if sp[idx * 96 + x, y][3] < 128:
                    continue
                lid = smap.get((x, y))
                if lid is None:
                    lid = (v146.classify_dog(idx, x, y) if sheet_name == "dog"
                           else v146.classify_biped(kind, idx, x, y))
                    # zona elips lama tidak lagi melahirkan special:
                    # piksel non-prop di zona itu kembali ke anggota dasar
                    if lid in SPECIAL_C.get(kind, {}):
                        # kembali ke anggota dasar menurut posisi badan
                        if sheet_name == "dog":
                            lid = "kepala" if x >= 62 else "torso"
                        elif y >= 100:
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
                i = limbs.index(lid)
                px[idx * 96 + x, y] = ((i + 1) * 24, 0, 0, 255)
                if idx == 18:
                    cover18[lid] = cover18.get(lid, 0) + 1
                    if lid in SPECIAL_C.get(kind, {}):
                        special18[lid] = special18.get(lid, 0) + 1
    out.save(os.path.join(MASK, kind + "_battle_mask.png"))
    # anchor centroid frame 18
    anchors = {}
    for i, lid in enumerate(limbs):
        pts = [(x, y) for y in range(128) for x in range(96)
               if px[18 * 96 + x, y][3] > 128
               and int(round(px[18 * 96 + x, y][0] / 24)) - 1 == i]
        if pts:
            ax = sum(p[0] for p in pts) / len(pts)
            ay = sum(p[1] for p in pts) / len(pts)
            # anchor = piksel mask terdekat centroid (centroid cincin/
            # rantai bisa jatuh di lubang kosong bentuknya)
            bx, by = min(pts, key=lambda p: (p[0] - ax) ** 2 + (p[1] - ay) ** 2)
            anchors[lid] = [round(bx / 96 - 0.5, 3), round(by / 128 - 1.0, 3)]
    return cover18, special18, anchors


def main():
    qa = {"party": {}, "mask_cover18": {}, "special_px18": {}, "anchors": {}}
    for name in PARTY:
        qa["party"][name] = polish_party(name)
        print(name, "kombo poles volume/ekspresi ok")
    for npc in ("prisoner", "petugas", "pemuja", "tahanan2", "pendengar"):
        im = Image.open(os.path.join(ART, npc + "_v145_sheet.png")).convert("RGBA")
        for idx in range(28):
            fr = im.crop((idx * 96, 0, idx * 96 + 96, 128))
            polish_frame(fr, idx, npc)
            im.paste(fr, (idx * 96, 0))
        im.save(os.path.join(ART, npc + "_v145_sheet.png"))
        print(npc, "sheet NPC poles volume/ekspresi ok")
    for kind in v146.LIMBS:
        cover, special, anchors = make_sheet_and_mask(kind)
        qa["mask_cover18"][kind] = cover
        qa["special_px18"][kind] = special
        qa["anchors"][kind] = anchors
        print(kind, "sheet+mask special-persis ok", special)
    # contact sheet karakter v147 (stance semua foe + party stance)
    cols = 5
    kinds = FOE_SHEETS
    rows = (len(kinds) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * 150, rows * 216), (10, 14, 8, 255))
    d = ImageDraw.Draw(sheet)
    for i, k in enumerate(kinds):
        im = Image.open(os.path.join(ART, k + "_v145_sheet.png")).convert("RGBA")
        fr = im.crop((18 * 96, 0, 19 * 96, 128)).resize((144, 192), Image.NEAREST)
        x, y = (i % cols) * 150, (i // cols) * 216
        sheet.alpha_composite(fr, (x + 3, y + 3))
        d.text((x + 6, y + 198), k.upper(), fill=(236, 226, 196), font=font(13))
    sheet.save(os.path.join(QC, "karakter-v147.png"))
    # GIF highlight special persis: guard gelang, sipir perisai, boss topeng, dog rahang
    gif = []
    for kind in ("guard", "sipir", "boss", "dog"):
        sheet_im = Image.open(os.path.join(ART, v146.SHEET[kind] + "_v145_sheet.png")).convert("RGBA").crop((18 * 96, 0, 19 * 96, 128))
        mask = Image.open(os.path.join(MASK, kind + "_battle_mask.png")).convert("RGBA").crop((18 * 96, 0, 19 * 96, 128))
        for li, lid in enumerate(v146.LIMBS[kind]):
            canvas = Image.new("RGBA", (520, 300), (14, 18, 10, 255))
            gd = ImageDraw.Draw(canvas)
            gd.text((18, 12), "HIGHLIGHT LIMB v147 - " + kind.upper(), fill=(236, 226, 196), font=font(20))
            gd.text((18, 258), lid.upper() + " terang persis bentuk, tanpa bulat", fill=(201, 168, 58), font=font(17))
            base = sheet_im.resize((192, 256), Image.NEAREST)
            dim = Image.new("RGBA", (96, 128), (0, 0, 0, 0))
            bright = Image.new("RGBA", (96, 128), (0, 0, 0, 0))
            mp = mask.load()
            for yy in range(128):
                for xx in range(96):
                    r, g, b, a = mp[xx, yy]
                    if a < 128:
                        continue
                    if int(round(r / 24)) - 1 == li:
                        bright.putpixel((xx, yy), (255, 196, 84, 150))
                    else:
                        dim.putpixel((xx, yy), (4, 4, 8, 120))
            canvas.alpha_composite(base, (170, 36))
            canvas.alpha_composite(dim.resize((192, 256), Image.NEAREST), (170, 36))
            canvas.alpha_composite(bright.resize((192, 256), Image.NEAREST), (170, 36))
            gif.append(canvas.convert("RGB"))
    gif[0].save(os.path.join(QC, "highlight-special-v147.gif"),
                save_all=True, append_images=gif[1:], duration=420, loop=0)
    json.dump(qa, open(os.path.join(QC, "qa-v147.json"), "w"), indent=1)
    print("QC v147 ok; anchors:")
    print(json.dumps(qa["anchors"]))


if __name__ == "__main__":
    main()
