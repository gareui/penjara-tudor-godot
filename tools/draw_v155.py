#!/usr/bin/env python3
"""Penjara Tudor v155 siklus 12: PROP JATUH SPECIAL PERSIS + POSE LENGAN UNIK.

Audit v154 jujur: frame recover2/death2 unik, tetapi (1) mask prop
jatuh frame29 terklasifikasi limb terdekat/torso — ketuk prop jatuh
bisa terbaca torso, bukan special persis; (2) pose frame28/29 masih
turunan warp badan + aksen, belum ada anggota yang DIGAMBAR ulang
dengan pose sendiri. v155 menutup dua sisa itu:

1. Mask frame29: piksel aksen prop jatuh v154 (gelang kunci guard,
   lentera lilin cultist, serpih topeng boss, panji wraith, gulungan
   rantai Sela, perisai sipir/isolasi, ember sumur, panci rahang
   penakar, kalung anjing->rahang) diklasifikasi PERSIS ke limb
   special-nya, menang atas warp mask di bawahnya. Kolam darah
   lantai (y>=116) tetap bukan anggota. Highlight terang/redup
   persis bentuk tanpa bulat kini ikut prop jatuh.
2. Pose lengan DIGAMBAR unik (bukan warp): frame28 recover2 lengan
   kanan terangkat menjaga dada (forearm diagonal + kepalan krem +
   manset khas kind) di sisi kiri layar; frame29 death2 lengan kiri
   terkapar menyentuh lantai menyamping (tangan terbuka jari krem di
   dekat prop jatuh) + takik hem robek. Anjing: frame28 kaki depan
   terangkat menekuk, frame29 kaki depan terkapar lurus ke depan.
   Lengan/kaki gambar diklasifikasi mask tangan_kanan/tangan_kiri
   (anjing kaki_depan_kanan/kaki_depan_kiri) persis pikselnya.
Palet horror dark retro dithered hitam/hijau kekuningan busuk/merah
darah/krem tulang, orisinal. Api hanya Pyromaniac Seq.7 (lilin
pemuja padam, tanpa nyala).
IDEMPOTEN: frame28/29 selalu digenerasi ulang deterministik dari
frame23/26 (compose v154) + layer pose v155; jalan kedua 0 piksel.
"""
import os, json, sys, hashlib
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
MASK = os.path.join(REPO, "assets/mask")
QC = os.path.join(REPO, "qc/v155-after")
os.makedirs(QC, exist_ok=True)
sys.path.insert(0, os.path.join(REPO, "tools"))
from draw_v149 import FOE
import draw_v146 as v146
import draw_v154 as v154
from draw_v152 import cols

INK = (8, 10, 6, 255); BONE = (217, 207, 180, 255)
BLOOD = (150, 28, 40, 255); RIM = (232, 222, 190, 255)
FW, FH = 96, 128

# prop jatuh frame29 -> limb special persis (kind bermask saja)
FALLEN_SPECIAL = {
    "guard": "gelang_kunci", "cultist": "lentera_lilin",
    "boss": "topeng", "wraith": "panji", "sela_wraith": "rantai",
    "sipir": "perisai", "sipir_isolasi": "perisai",
    "sipir_sumur": "ember_sumur", "penakar": "rahang_ukur",
    "dog": "rahang",
}


def pose_layer(kind, mode):
    """Anggota digambar ulang pose unik (koordinat frame 96x128)."""
    layer = Image.new("RGBA", (FW, FH), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    dk, md, ac = cols(kind)
    if kind == "dog":
        if mode == "recover2":  # kaki depan terangkat menekuk
            d.polygon([(66, 78), (76, 76), (84, 92), (76, 98), (66, 88)],
                      fill=md)
            d.polygon([(76, 92), (88, 90), (90, 98), (78, 100)], fill=dk)
            d.line([84, 94, 90, 94], fill=BONE, width=2)
        else:  # kaki depan terkapar lurus ke depan di lantai
            d.polygon([(58, 104), (88, 108), (90, 116), (58, 114)], fill=md)
            for fx in (84, 88, 92):
                d.line([fx, 110, fx + 3, 116], fill=BONE, width=2)
        return layer
    if mode == "recover2":
        # lengan kanan terangkat menjaga dada: upper arm turun dari bahu
        # kiri layar, forearm diagonal naik, kepalan krem di depan dada
        d.polygon([(18, 52), (28, 50), (30, 72), (20, 74)], fill=dk)
        d.polygon([(20, 70), (30, 72), (44, 56), (36, 50)], fill=md)
        d.line([24, 68, 38, 54], fill=RIM, width=2)
        d.ellipse([36, 46, 48, 58], fill=BONE)          # kepalan
        d.line([39, 50, 45, 50], fill=INK, width=2)     # buku jari
        d.rectangle([30, 58, 38, 66], fill=ac)          # manset khas kind
    else:
        # lengan kiri terkapar menyamping menyentuh lantai, tangan
        # terbuka jari krem dekat prop jatuh + takik hem robek
        # tangan berhenti sebelum zona prop jatuh (x>=68) agar prop
        # tetap terbaca special persis, tidak tertutup lengan
        d.polygon([(58, 76), (68, 78), (70, 98), (60, 102), (55, 88)],
                  fill=dk)
        d.polygon([(54, 100), (68, 100), (70, 110), (56, 112)], fill=BONE)
        for i, fx in enumerate((58, 62, 66)):
            d.line([fx, 104, fx + 1, 112], fill=BONE, width=2)
        d.line([60, 82, 66, 98], fill=BLOOD, width=2)  # luka lengan
        for hx in (30, 44, 58):                          # takik hem robek
            d.polygon([(hx, 112), (hx + 6, 112), (hx + 3, 104)], fill=INK)
    return layer


def compose155(src, kind, mode):
    out = v154.compose(src, kind, mode)
    layer = pose_layer(kind, mode)
    if mode == "recover2":
        # lengan gambar hanya di luar alpha + pita tepi (interior utuh
        # kecuali kepalan/manset yang memang di depan dada)
        lp, op = layer.load(), out.load()
        for y in range(FH):
            for x in range(FW):
                if lp[x, y][3] > 128 and (op[x, y][3] <= 128 or x >= 30):
                    op[x, y] = lp[x, y]
    else:
        out.alpha_composite(layer)
    return out


def frame_of(im, idx):
    return im.crop((idx * FW, 0, idx * FW + FW, FH))


def process_sheet(kind):
    path = os.path.join(ART, kind + "_v145_sheet.png")
    im = Image.open(path).convert("RGBA")
    assert im.width == 30 * FW, (kind, im.size)
    rec, death = frame_of(im, 23), frame_of(im, 26)
    base28 = v154.compose(rec, kind, "recover2")
    base29 = v154.compose(death, kind, "death2")
    new28 = compose155(rec, kind, "recover2")
    new29 = compose155(death, kind, "death2")
    assert compose155(rec, kind, "recover2").tobytes() == new28.tobytes()
    assert compose155(death, kind, "death2").tobytes() == new29.tobytes()
    im.paste(new28, (28 * FW, 0)); im.paste(new29, (29 * FW, 0))
    im.save(path)
    def diff(a, b):
        return sum(1 for p, q in zip(a.getdata(), b.getdata()) if p != q)
    battle = [18, 19, 20, 21, 22, 23, 28, 24, 25, 26, 29, 27]
    hashes = [hashlib.sha256(frame_of(im, i).tobytes()).hexdigest()[:12]
              for i in battle]
    assert len(set(hashes)) == 12, (kind, hashes)
    return {"pose_diff28_vs_v154": diff(new28, base28),
            "pose_diff29_vs_v154": diff(new29, base29),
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
        # 1) anggota pose gambar persis pikselnya
        arm = ("kaki_depan_kanan" if base == "dog" else "tangan_kanan") \
            if mode == "recover2" else \
            ("kaki_depan_kiri" if base == "dog" else "tangan_kiri")
        arm_px = 0
        if arm in limbs:
            code = ((limbs.index(arm) + 1) * 24, 0, 0, 255)
            lay = pose_layer(base, mode).load()
            for y in range(FH):
                for x in range(FW):
                    if lay[x, y][3] > 128 and sp[x, y][3] > 128 and y < 118:
                        wp[x, y] = code; arm_px += 1
        # 2) prop jatuh special persis menang atas lengan di sisa tumpang tindih
        special_px = 0
        if mode == "death2" and base in FALLEN_SPECIAL:
            lid = FALLEN_SPECIAL[base]
            assert lid in limbs, (kind, lid)
            code = ((limbs.index(lid) + 1) * 24, 0, 0, 255)
            acc = v154.accents(base, "death2").load()
            for y in range(116):  # kolam darah y>=116 bukan anggota
                for x in range(FW):
                    if acc[x, y][3] > 128:
                        wp[x, y] = code; special_px += 1
        # 3) sisa alpha sprite di atas kolam: klasifikasi lama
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
        if mode == "death2" and base in FALLEN_SPECIAL:
            code_r = (limbs.index(FALLEN_SPECIAL[base]) + 1) * 24
            special_px = sum(1 for y in range(116) for x in range(FW)
                             if wp[x, y][3] > 128 and wp[x, y][0] == code_r)
        mask.paste(warped, (idx * FW, 0))
        qa["frame" + str(idx)] = {
            "covered": covered, "total": total,
            "cover_pct": round(100.0 * covered / max(1, total), 2),
            "special_px": special_px, "pose_arm_px": arm_px,
            "special_id": FALLEN_SPECIAL.get(base, "") if idx == 29 else ""}
        if idx == 29 and base in FALLEN_SPECIAL:
            assert special_px > 40, (kind, special_px)
        assert arm_px > 40, (kind, idx, arm_px)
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
        print(kind, qa["sheets"][kind]["pose_diff28_vs_v154"],
              qa["sheets"][kind]["pose_diff29_vs_v154"])
        assert qa["sheets"][kind]["pose_diff28_vs_v154"] > 100, kind
        assert qa["sheets"][kind]["pose_diff29_vs_v154"] > 100, kind
    for kind in v146.LIMBS:
        qa["mask"][kind] = process_mask(kind)
        print(kind, "mask29 special", qa["mask"][kind]["frame29"]["special_id"],
              qa["mask"][kind]["frame29"]["special_px"],
              "arm28/29", qa["mask"][kind]["frame28"]["pose_arm_px"],
              qa["mask"][kind]["frame29"]["pose_arm_px"],
              "cover", qa["mask"][kind]["frame28"]["cover_pct"],
              qa["mask"][kind]["frame29"]["cover_pct"])
    cols_f = [(23, "RECOVER"), (28, "RECOVER2 JAGA"),
              (26, "DEATH"), (29, "DEATH2 KAPAR"),
              (27, "DEATH3")]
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
                       font=font(13))
    sheet.save(os.path.join(QC, "karakter-v155.png"))
    seq = [(21, "CONTACT"), (23, "RECOVER"), (28, "RECOVER2 JAGA"),
           (18, "STANCE"), (24, "HIT"), (26, "DEATH"),
           (29, "DEATH2 PROP SPECIAL PERSIS"), (27, "DEATH3")]
    gif = []
    for f, label in seq:
        canvas = Image.new("RGB", (760, 330), (10, 13, 8))
        gd = ImageDraw.Draw(canvas)
        gd.text((18, 10), "POSE UNIK v155 - " + label,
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
    gif[0].save(os.path.join(QC, "animasi-pose-v155.gif"),
                save_all=True, append_images=gif[1:], duration=600, loop=0)
    json.dump(qa, open(os.path.join(QC, "qa-v155.json"), "w"), indent=1)
    print("QC v155 ok; prop jatuh special persis + pose lengan unik, idempoten")


if __name__ == "__main__":
    main()
