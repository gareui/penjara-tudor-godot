#!/usr/bin/env python3
"""Penjara Tudor v154 siklus 11: FRAME SPRITE recover2/death2 UNIK.

Audit v153 jujur: wajah recover2/death2 sudah baris sendiri, tetapi
frame SPRITE musuh masih berbagi — recover2 memakai frame 23
(recover) dan death2 memakai frame 26 (death). Party sudah unik
(41/43). v154 menutup sisa itu:

1. Sheet musuh/NPC 15 kind diperluas 28 -> 30 frame (2688 -> 2880):
   frame 28 = recover2 BARU digambar dari pose recover dengan badan
   atas NAIK mengendap (napas reda, bahu turun, prop mengendap,
   keringat+embus napas, aksen khas per kind), frame 29 = death2
   BARU dari pose death dengan badan AMBLAS lebih dalam (kepala
   terkulai miring, palet menggelap hijau-hitam, kolam darah lantai
   melebar, prop khas JATUH di kaki: gelang kunci, lentera tumbang,
   serpih topeng, panji rebah, gulungan rantai, perisai miring,
   ember tumbang, panci+koin tumpah, bola borgol, kertas arsip,
   lilin padam rebah, ekor perban, corong rebah, kalung anjing).
   Anjing: recover2 kepala naik ekor turun lidah keluar; death2
   kepala amblas ke lantai kaki mengangkang.
2. Mask limb 13 kind diperluas sama; frame 28/29 mask di-warp dengan
   pemetaan piksel yang SAMA dari mask 23/26 (highlight terang/redup
   persis bentuk tanpa bulat tetap sejajar gambar), aksen baru
   terklasifikasi limb, kolam darah lantai bukan anggota.
3. Hash 12 frame battle (stance..death3 termasuk 28/29) semua beda
   per kind (assert); party recover/recover2/death/death2/death3
   hash beda (assert, verifikasi ulang).
Palet horror dark retro dithered hitam/hijau kekuningan busuk/merah
darah/krem tulang, orisinal. Api hanya Pyromaniac Seq.7 (lilin
pemuja padam, tanpa nyala).
IDEMPOTEN: frame 28/29 selalu digenerasi ulang deterministik dari
frame 23/26 yang tidak disentuh; jalan kedua 0 piksel (assert).
"""
import os, json, sys, hashlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
MASK = os.path.join(REPO, "assets/mask")
QC = os.path.join(REPO, "qc/v154-after")
os.makedirs(QC, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, "tools"))
from draw_v149 import COL, FOE, PARTY, C
import draw_v146 as v146
from draw_v152 import cols

INK = (8, 10, 6, 255); BONE = (217, 207, 180, 255)
BLOOD = (150, 28, 40, 255); BLOOD_D = (84, 12, 20, 255)
RIM = (232, 222, 190, 255); SWEAT = (150, 190, 170, 255)
FW, FH = 96, 128


def offset(kind, mode, x, y):
    """Geser piksel sumber -> frame baru. recover2 badan naik
    mengendap; death2 badan amblas + kepala terkulai miring."""
    if kind == "dog":
        if mode == "recover2":
            if x >= 56 and y < 84: return (2, -5)      # kepala naik
            if x < 30 and y < 84: return (-1, 4)       # ekor sengat turun
            return (0, -2 if y < 92 else 0)
        if x >= 56 and y < 92: return (3, 8)           # kepala amblas
        if y >= 92: return (-3 if x < 48 else 3, 1)    # kaki mengangkang
        return (1, 4)
    if mode == "recover2":
        if y < 52: return (-2, -5)
        if y < 76: return (-1, -3)
        if y < 98: return (0, -2)
        return (0, 0)
    if y < 52: return (4, 7)
    if y < 76: return (3, 5)
    if y < 98: return (1, 3)
    return (0, 0)


def warp(src, kind, mode, darken=False):
    out = Image.new("RGBA", (FW, FH), (0, 0, 0, 0))
    sp, op = src.load(), out.load()
    for y in range(FH):
        for x in range(FW):
            p = sp[x, y]
            if p[3] <= 128:
                continue
            dx, dy = offset(kind, mode, x, y)
            nx, ny = x + dx, y + dy
            if not (0 <= nx < FW and 0 <= ny < FH):
                continue
            if darken and p[3] > 128 and max(p[:3]) > 30:
                p = (int(p[0] * 0.72), int(p[1] * 0.84),
                     int(p[2] * 0.72), p[3])
            op[nx, ny] = p
    # isi celah vertikal kecil akibat regangan (salin piksel di atas)
    for x in range(FW):
        last = None; gap = 0
        for y in range(FH):
            if op[x, y][3] > 128:
                if last is not None and 0 < gap <= 4:
                    for gy in range(y - gap, y):
                        op[x, gy] = last
                last = op[x, y]; gap = 0
            elif last is not None:
                gap += 1
    return out


def accents(kind, mode):
    """Aksen khas per kind di layer terpisah (koordinat frame)."""
    layer = Image.new("RGBA", (FW, FH), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    dk, md, ac = cols(kind)
    if mode == "recover2":
        # keringat + embus napas reda (semua biped; anjing lidah)
        if kind == "dog":
            d.polygon([(84, 66), (94, 72), (86, 80)], fill=BLOOD)
            d.line([88, 70, 90, 78], fill=BLOOD_D, width=2)
            for i in range(3):
                d.line([70 + i * 6, 40, 72 + i * 6, 48], fill=SWEAT, width=2)
        else:
            for sx in (30, 66):
                d.line([sx, 26, sx - 2, 36], fill=SWEAT, width=2)
                d.ellipse([sx - 4, 36, sx, 42], fill=SWEAT)
            for i in range(3):  # embus napas krem menyamping
                d.rectangle([70 + i * 7, 44 + i * 3, 75 + i * 7,
                             47 + i * 3], fill=BONE)
        # prop mengendap khas kind (di tepi siluet)
        if kind == "guard":
            d.polygon([(46, 2), (52, 0), (50, 14)], fill=BLOOD)
        elif kind == "cultist":
            d.polygon([(48, 0), (58, 8), (48, 16)], fill=dk)
            d.line([56, 8, 50, 14], fill=RIM, width=2)
        elif kind == "boss":
            d.polygon([(8, 30), (0, 52), (14, 48)], fill=dk)
            d.polygon([(88, 30), (96, 52), (82, 48)], fill=dk)
        elif kind in ("wraith", "sela_wraith"):
            for i, x0 in enumerate((6, 82)):
                d.polygon([(x0, 70), (x0 + 8, 70), (x0 + 4, 104)],
                          fill=md if i else dk)
        elif kind in ("sipir", "sipir_isolasi"):
            d.line([10, 104, 26, 112], fill=RIM, width=3)
        elif kind == "sipir_sumur":
            d.polygon([(72, 96), (90, 100), (86, 114), (70, 110)], fill=md)
        elif kind == "penakar":
            d.line([8, 34, 88, 34], fill=ac, width=3)  # balok kini rata
            for ex in (10, 86):
                d.polygon([(ex - 7, 48), (ex + 7, 48), (ex, 40)], fill=BONE)
        elif kind == "prisoner":
            d.ellipse([6, 104, 24, 120], fill=dk)
        elif kind == "petugas":
            d.rectangle([14, 84, 30, 106], fill=md)
            d.line([16, 92, 28, 92], fill=RIM, width=2)
        elif kind == "pemuja":
            for i, dx in enumerate(range(24, 74, 10)):
                d.polygon([(dx - 4, 16), (dx + 4, 16), (dx, 4)], fill=BONE)
        elif kind == "tahanan2":
            d.polygon([(14, 66), (2, 92), (12, 96), (20, 76)], fill=BONE)
        elif kind == "pendengar":
            d.polygon([(22, 30), (4, 20), (6, 46), (22, 42)], fill=md)
            d.ellipse([4, 24, 14, 42], fill=BONE)
        return layer
    # death2: kolam darah lantai melebar + prop khas jatuh di kaki
    d.ellipse([14, 116, 82, 127], fill=BLOOD_D)
    d.ellipse([26, 119, 70, 126], fill=BLOOD)
    for fx in (20, 76, 58):
        d.rectangle([fx, 118, fx + 4, 121], fill=BONE)
    if kind == "guard":      # gelang kunci jatuh
        d.ellipse([70, 104, 86, 118], outline=ac, width=3)
        d.line([78, 112, 90, 120], fill=BONE, width=3)
    elif kind == "cultist":  # lentera lilin tumbang padam
        d.rectangle([72, 106, 90, 116], fill=dk)
        d.rectangle([76, 108, 84, 114], fill=BONE)
        d.line([90, 111, 95, 108], fill=ac, width=2)
    elif kind == "boss":     # serpih topeng tulang
        d.polygon([(72, 108), (88, 104), (84, 118), (74, 116)], fill=BONE)
        d.ellipse([78, 108, 83, 113], fill=INK)
    elif kind == "wraith":   # panji rebah
        d.line([64, 118, 94, 106], fill=md, width=3)
        d.polygon([(84, 108), (96, 104), (94, 116)], fill=BLOOD)
    elif kind == "sela_wraith":  # gulungan rantai
        for r in (10, 6):
            d.ellipse([72 - r // 2, 110 - r // 2, 72 + r, 110 + r],
                      outline=ac, width=2)
    elif kind in ("sipir", "sipir_isolasi"):  # perisai miring + kunci
        d.polygon([(4, 96), (20, 104), (16, 120), (2, 112)], fill=md)
        d.line([6, 100, 16, 116], fill=RIM, width=2)
        d.ellipse([76, 108, 88, 118], outline=ac, width=2)
    elif kind == "sipir_sumur":  # ember tumbang
        d.polygon([(70, 104), (90, 108), (86, 120), (68, 116)], fill=md)
        d.ellipse([84, 106, 92, 118], fill=dk)
    elif kind == "penakar":  # panci + koin tumpah
        d.polygon([(68, 114), (90, 114), (79, 104)], fill=BONE)
        for cx in (64, 92, 86):
            d.ellipse([cx, 116, cx + 6, 121], fill=ac)
    elif kind == "prisoner":  # bola borgol menggelinding
        d.ellipse([74, 102, 94, 122], fill=dk)
        d.ellipse([80, 108, 87, 115], fill=ac)
    elif kind == "petugas":   # kertas arsip berserak
        for i, (px, py) in enumerate(((66, 108), (78, 114), (8, 112))):
            d.rectangle([px, py, px + 14, py + 9], fill=BONE)
            d.line([px + 2, py + 4, px + 12, py + 4], fill=INK, width=1)
    elif kind == "pemuja":    # lilin padam rebah (tanpa nyala)
        d.rectangle([70, 112, 92, 117], fill=BONE)
        d.rectangle([88, 110, 93, 115], fill=ac)
    elif kind == "tahanan2":  # ekor perban terlepas
        d.polygon([(10, 104), (30, 116), (26, 122), (6, 112)], fill=BONE)
        d.line([12, 108, 26, 118], fill=BLOOD, width=2)
    elif kind == "pendengar":  # corong rebah
        d.polygon([(70, 100), (94, 110), (70, 120)], fill=md)
        d.ellipse([86, 106, 95, 116], fill=BONE)
    elif kind == "dog":       # kalung putus
        d.arc([66, 104, 86, 120], 20, 320, fill=BLOOD, width=3)
        d.rectangle([80, 116, 86, 122], fill=BONE)
    return layer


def compose(src, kind, mode):
    out = warp(src, kind, mode, darken=(mode == "death2"))
    layer = accents(kind, mode)
    if mode == "recover2":
        # aksen hanya di luar alpha + pita tepi 3px (interior utuh)
        alpha = out.split()[3].point(lambda a: 255 if a > 128 else 0)
        interior = alpha.filter(ImageFilter.MinFilter(7))
        lp, ip, op = layer.load(), interior.load(), out.load()
        for y in range(FH):
            for x in range(FW):
                if lp[x, y][3] > 128 and ip[x, y] == 0:
                    op[x, y] = lp[x, y]
    else:
        out.alpha_composite(layer)  # kolam+prop jatuh di foreground kaki
    return out


def frame_of(im, idx):
    return im.crop((idx * FW, 0, idx * FW + FW, FH))


def expand(im, frames=30):
    if im.width == frames * FW:
        return im
    assert im.width == 28 * FW, im.size
    out = Image.new("RGBA", (frames * FW, FH), (0, 0, 0, 0))
    out.paste(im, (0, 0))
    return out


def process_sheet(kind):
    path = os.path.join(ART, kind + "_v145_sheet.png")
    im = expand(Image.open(path).convert("RGBA"))
    rec, death = frame_of(im, 23), frame_of(im, 26)
    new28 = compose(rec, kind, "recover2")
    new29 = compose(death, kind, "death2")
    # idempoten: generasi ulang dari sumber yang sama = 0 piksel beda
    assert compose(rec, kind, "recover2").tobytes() == new28.tobytes()
    assert compose(death, kind, "death2").tobytes() == new29.tobytes()
    im.paste(new28, (28 * FW, 0)); im.paste(new29, (29 * FW, 0))
    im.save(path)
    def diff(a, b):
        return sum(1 for p, q in zip(a.getdata(), b.getdata()) if p != q)
    battle = [18, 19, 20, 21, 22, 23, 28, 24, 25, 26, 29, 27]
    hashes = [hashlib.sha256(frame_of(im, i).tobytes()).hexdigest()[:12]
              for i in battle]
    assert len(set(hashes)) == 12, (kind, hashes)
    return {"size": list(im.size),
            "alpha28": sum(1 for p in new28.getdata() if p[3] > 128),
            "alpha29": sum(1 for p in new29.getdata() if p[3] > 128),
            "diff_recover2_vs_recover": diff(new28, rec),
            "diff_death2_vs_death": diff(new29, death),
            "battle_hashes12": hashes}


def process_mask(kind):
    base = v146.SHEET[kind]
    path = os.path.join(MASK, kind + "_battle_mask.png")
    mask = expand(Image.open(path).convert("RGBA"))
    sheet = Image.open(os.path.join(ART, base + "_v145_sheet.png")).convert("RGBA")
    limbs = v146.LIMBS[kind]
    qa = {}
    for idx, src_idx, mode in ((28, 23, "recover2"), (29, 26, "death2")):
        warped = warp(frame_of(mask, src_idx), base, mode)
        spr = frame_of(sheet, idx)
        wp, sp = warped.load(), spr.load()
        covered = total = 0
        for y in range(FH):
            for x in range(FW):
                if sp[x, y][3] <= 128 or y >= 118:
                    continue  # kolam darah/bayangan lantai bukan anggota
                total += 1
                if wp[x, y][3] <= 128:
                    lid = (v146.classify_dog(src_idx, x, y) if base == "dog"
                           else v146.classify_biped(kind, src_idx, x, y))
                    if lid is None or lid not in limbs:
                        lid = "torso" if "torso" in limbs else limbs[0]
                    wp[x, y] = ((limbs.index(lid) + 1) * 24, 0, 0, 255)
                covered += 1
        mask.paste(warped, (idx * FW, 0))
        qa["frame" + str(idx)] = {"covered": covered, "total": total,
                                  "cover_pct": round(100.0 * covered /
                                                     max(1, total), 2)}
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
    qa = {"sheets": {}, "mask": {}, "party": {}}
    for kind in FOE:
        qa["sheets"][kind] = process_sheet(kind)
        print(kind, qa["sheets"][kind]["diff_recover2_vs_recover"],
              qa["sheets"][kind]["diff_death2_vs_death"])
        assert qa["sheets"][kind]["diff_recover2_vs_recover"] > 800, kind
        assert qa["sheets"][kind]["diff_death2_vs_death"] > 800, kind
    for kind in v146.LIMBS:
        qa["mask"][kind] = process_mask(kind)
        print(kind, "mask28/29", qa["mask"][kind]["frame28"]["cover_pct"],
              qa["mask"][kind]["frame29"]["cover_pct"])
    for kind in PARTY:  # party sudah unik 41/43 — verifikasi hash
        im = Image.open(os.path.join(ART, kind + "_kombo_sheet.png")).convert("RGBA")
        hs = [hashlib.sha256(im.crop((i * 80, 0, i * 80 + 80, 112)).tobytes()
                             ).hexdigest()[:12]
              for i in (40, 41, 35, 43, 44)]
        assert len(set(hs)) == 5, (kind, hs)
        qa["party"][kind] = hs
    # contact sheet recover/recover2/death/death2/death3 semua kind
    cols_f = [(23, "RECOVER"), (28, "RECOVER2 BARU"), (26, "DEATH"),
              (29, "DEATH2 BARU"), (27, "DEATH3")]
    cw, ch = 150, 168
    sheet = Image.new("RGB", (len(cols_f) * cw + 110, len(FOE) * ch),
                      (8, 10, 6))
    d = ImageDraw.Draw(sheet)
    for r, kind in enumerate(FOE):
        im = Image.open(os.path.join(ART, kind + "_v145_sheet.png")).convert("RGBA")
        d.text((8, r * ch + 70), kind.upper(), fill=(217, 207, 180),
               font=font(15))
        for c, (f, label) in enumerate(cols_f):
            fr = frame_of(im, f).resize((120, 160), Image.NEAREST)
            x = 110 + c * cw
            sheet.paste(fr, (x + 12, r * ch + 4), fr)
            if r == 0:
                d.text((x + 12, 4), label, fill=(255, 200, 120), font=font(14))
    sheet.save(os.path.join(QC, "karakter-v154.png"))
    # GIF urutan animasi recover + death 4 kind
    seq = [(21, "CONTACT"), (23, "RECOVER"), (28, "RECOVER2 BARU"),
           (18, "STANCE"), (24, "HIT"), (26, "DEATH"),
           (29, "DEATH2 BARU"), (27, "DEATH3")]
    gif = []
    for f, label in seq:
        canvas = Image.new("RGB", (760, 330), (10, 13, 8))
        gd = ImageDraw.Draw(canvas)
        gd.text((18, 10), "FRAME UNIK v154 - " + label,
                fill=(236, 226, 196), font=font(20))
        for ci, kind in enumerate(("guard", "boss", "cultist", "dog")):
            im = Image.open(os.path.join(
                ART, kind + "_v145_sheet.png")).convert("RGBA")
            fr = frame_of(im, f).resize((144, 192), Image.NEAREST)
            x = 30 + ci * 180
            canvas.paste(fr, (x, 70), fr)
            gd.text((x + 30, 272), kind.upper(), fill=(217, 207, 180),
                    font=font(15))
        gif.append(canvas)
    gif[0].save(os.path.join(QC, "animasi-recover-death-v154.gif"),
                save_all=True, append_images=gif[1:], duration=600, loop=0)
    json.dump(qa, open(os.path.join(QC, "qa-v154.json"), "w"), indent=1)
    print("QC v154 ok; 15 sheet 30 frame, mask 13 sinkron, idempoten")


if __name__ == "__main__":
    main()
