#!/usr/bin/env python3
"""Penjara Tudor v148 siklus 5: identitas badan per kind.

Audit v147: 15 sheet musuh/NPC memakai template badan sama — mantel
hijau busuk + selempang merah diagonal yang sama persis, identitas
hanya dari prop. v148 memetakan ramp mantel hijau + selempang merah
terang ke ramp khas per kind (luminansi dijaga, palet tetap horror
dark retro: hitam / hijau kekuningan busuk / merah darah / krem
tulang). Merah darah gelap (gore/mata) tidak disentuh. Geometri
alpha tidak berubah -> mask limb/special v147 tetap persis.
Party kombo: Sela plum gelap, Bram cokelat-olive, Garam garam pucat;
Hero tetap olive (identitas pemain). Anjing cokelat-abu.
Idempoten: warna target bukan warna sumber ramp, jalan kedua no-op.
"""
import os, json
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
QC = os.path.join(REPO, "qc/v148-after")
os.makedirs(QC, exist_ok=True)

# ramp sumber (palet terbatas v145-v147)
COAT = [(24, 30, 18), (38, 48, 28), (52, 58, 44), (74, 84, 40),
        (122, 132, 62), (168, 170, 96)]
SASH = [(126, 20, 32), (180, 35, 48)]  # selempang terang; gore gelap tetap

# ramp target per kind: 6 tingkat mantel + 2 tingkat selempang
RAMPS = {
    # penjaga: olive tetap, selempang kuningan penjaga
    "guard": (COAT, [(122, 92, 30), (168, 128, 42)]),
    # pemuja lilin: cokelat lilin leleh, selempang krem lilin
    "cultist": ([(30, 24, 16), (46, 36, 22), (62, 50, 34), (86, 68, 42),
                 (128, 102, 58), (172, 140, 88)],
                [(150, 124, 78), (196, 164, 104)]),
    # boss: mantel darah-hitam tetap khas, selempang darah tetap
    "boss": ([(22, 16, 16), (36, 24, 24), (52, 36, 36), (74, 50, 48),
              (116, 78, 72), (160, 116, 104)], SASH),
    # wraith: kabut tulang pucat
    "wraith": ([(26, 30, 28), (42, 48, 44), (58, 64, 58), (82, 90, 80),
                (130, 138, 120), (176, 182, 158)],
               [(96, 104, 92), (138, 148, 128)]),
    "sela_wraith": ([(28, 24, 30), (44, 38, 46), (60, 52, 62), (84, 74, 86),
                     (132, 118, 134), (178, 164, 180)],
                    [(104, 88, 112), (148, 128, 156)]),
    # sipir: besi kelabu-hijau, selempang besi
    "sipir": ([(22, 28, 26), (36, 44, 40), (50, 58, 54), (70, 82, 76),
               (112, 126, 116), (156, 170, 158)],
              [(84, 96, 96), (122, 138, 136)]),
    # isolasi: dingin pucat kapur
    "sipir_isolasi": ([(24, 28, 32), (38, 44, 50), (54, 62, 68), (76, 88, 94),
                       (120, 134, 140), (166, 180, 184)],
                      [(92, 108, 118), (134, 154, 164)]),
    # sumur: basah teal gelap
    "sipir_sumur": ([(16, 30, 30), (26, 46, 44), (38, 62, 58), (54, 86, 78),
                     (92, 130, 116), (140, 176, 158)],
                    [(52, 104, 100), (78, 146, 138)]),
    # penakar: kuningan timbang
    "penakar": ([(30, 28, 16), (46, 44, 24), (62, 58, 36), (88, 82, 48),
                 (134, 124, 70), (180, 168, 104)],
                [(140, 110, 36), (190, 150, 52)]),
    # tahanan: cokelat abu kain kasar
    "prisoner": ([(28, 24, 20), (44, 38, 32), (60, 52, 44), (84, 72, 60),
                  (130, 112, 92), (176, 154, 128)],
                 [(104, 84, 60), (146, 120, 86)]),
    # petugas sita: tinta arsip biru-kelabu gelap
    "petugas": ([(20, 24, 32), (32, 38, 50), (46, 54, 68), (66, 78, 96),
                 (106, 122, 146), (152, 168, 190)],
                [(78, 96, 128), (112, 136, 176)]),
    # pemuja: amber lilin doa
    "pemuja": ([(32, 26, 14), (50, 40, 20), (68, 54, 30), (94, 74, 40),
                (142, 112, 58), (188, 150, 92)],
               [(158, 116, 44), (204, 154, 64)]),
    # tahanan2: kelabu sel baru
    "tahanan2": ([(26, 26, 24), (42, 42, 38), (58, 58, 52), (82, 82, 74),
                  (130, 130, 118), (176, 176, 162)],
                 [(100, 98, 88), (142, 140, 126)]),
    # pendengar: teal dengar gelap
    "pendengar": ([(16, 28, 28), (26, 44, 42), (38, 60, 56), (54, 84, 76),
                   (94, 128, 112), (142, 174, 154)],
                  [(58, 110, 96), (86, 152, 132)]),
    # anjing: cokelat-abu bulu, dada krem tulang
    "dog": ([(30, 24, 18), (48, 38, 28), (66, 52, 40), (92, 72, 54),
             (140, 112, 84), (186, 154, 120)],
            [(120, 96, 66), (166, 136, 96)]),
}
PARTY_RAMPS = {
    "hero": (COAT, SASH),
    "sela": ([(28, 20, 28), (44, 32, 42), (60, 46, 56), (84, 66, 78),
              (132, 106, 120), (178, 150, 164)],
             [(110, 62, 84), (152, 90, 116)]),
    "bram": ([(30, 26, 16), (48, 42, 24), (66, 56, 36), (92, 78, 48),
              (140, 120, 72), (186, 162, 108)],
             [(124, 92, 44), (168, 128, 66)]),
    "garam": ([(28, 30, 26), (46, 48, 42), (64, 66, 58), (90, 92, 80),
               (140, 142, 126), (188, 190, 172)],
              [(118, 120, 104), (162, 164, 146)]),
}


def recolor(path, ramp):
    coat, sash = ramp
    mapping = {}
    for src, dst in zip(COAT, coat):
        if src != dst:
            mapping[src] = dst
    for src, dst in zip(SASH, sash):
        if src != dst:
            mapping[src] = dst
    im = Image.open(path).convert("RGBA")
    px = im.load()
    changed = 0
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a > 0 and (r, g, b) in mapping:
                nr, ng, nb = mapping[(r, g, b)]
                px[x, y] = (nr, ng, nb, a)
                changed += 1
    if changed:
        im.save(path)
    return changed


def font(sz):
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sz)
    except Exception:
        return ImageFont.load_default()


def main():
    report = {}
    for kind, ramp in RAMPS.items():
        p = os.path.join(ART, kind + "_v145_sheet.png")
        report[kind] = recolor(p, ramp)
    for kind, ramp in PARTY_RAMPS.items():
        p = os.path.join(ART, kind + "_kombo_sheet.png")
        report[kind + "_kombo"] = recolor(p, ramp)
    # contact sheet stance frame 18 musuh + idle party
    kinds = list(RAMPS.keys())
    cols, cw, ch = 5, 150, 210
    rows = (len(kinds) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * cw, rows * ch), (10, 12, 8, 255))
    d = ImageDraw.Draw(sheet)
    for i, kind in enumerate(kinds):
        im = Image.open(os.path.join(ART, kind + "_v145_sheet.png")).convert("RGBA")
        frame = im.crop((18 * 96, 0, 19 * 96, 128)).resize((120, 160), Image.NEAREST)
        x, y = (i % cols) * cw + 15, (i // cols) * ch + 8
        sheet.alpha_composite(frame, (x, y))
        d.text((x + 4, y + 166), kind.upper(), fill=(217, 207, 180, 255), font=font(15))
    sheet.save(os.path.join(QC, "karakter-v148.png"))
    with open(os.path.join(QC, "qa-v148.json"), "w") as f:
        json.dump({"recolored_px": report}, f, indent=1)
    print(json.dumps(report))


if __name__ == "__main__":
    main()
