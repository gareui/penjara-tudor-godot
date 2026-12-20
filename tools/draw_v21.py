#!/usr/bin/env python3
"""v21 pixel orisinal: model daun pahit (obat infeksi), prop sumur vertikal,
dan strip siluet hitam roster/miniboss untuk QC skill penjara-tudor-pixel-art.

Gambar langsung di grid akhir (pensil 1px, bidang datar, tanpa gradasi halus):
- assets/art/item_daun.png 128x128 (keluarga model item yang ada)
- assets/art/sumur.png 128x128 (bibir sumur batu + rantai + ember)
- qc/siluet-v21.png strip hitam 1x + qc/contact-v21-2x.png pembesaran nearest
Sumber editable = berkas ini; jalankan ulang untuk regenerasi.
"""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "assets" / "art"
QC = ROOT / "qc"

# Palet skill: arang, batu/besi, kulit/sepia, lumut, tulang/linen, merah kusam, amber
INK = (16, 15, 18, 255)
STONE_D, STONE_M, STONE_L = (48, 49, 54, 255), (81, 82, 87, 255), (133, 130, 123, 255)
MOSS_D, MOSS_M, MOSS_L = (38, 45, 37, 255), (66, 78, 54, 255), (114, 122, 80, 255)
BONE_D, BONE_M, BONE_L = (101, 85, 68, 255), (161, 140, 107, 255), (216, 201, 165, 255)
RED_D, RED_M = (66, 31, 36, 255), (120, 52, 54, 255)
AMBER_D, AMBER_M, AMBER_L = (130, 68, 33, 255), (206, 129, 54, 255), (255, 211, 138, 255)
SEPIA_D, SEPIA_M = (55, 39, 32, 255), (103, 74, 54, 255)


def span(d, y, x0, x1, col):
    d.line([(x0, y), (x1, y)], fill=col)


def draw_daun():
    """Ikat daun pahit: 5 daun menjari dari simpul tali, satu daun layu merah
    kusam sebagai penanda identitas (obat, bukan makanan). Sel 128, massa
    utama di tengah, cahaya kiri-atas, outline gelap 2px di skala model."""
    img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # bayangan kontak patah
    d.ellipse([30, 104, 98, 116], fill=(0, 0, 0, 110))
    # daun: (ujung x,y, lebar) dari simpul (64,88)
    leaves = [(28, 30, 13), (46, 16, 14), (66, 12, 15), (86, 20, 14), (100, 38, 12)]
    for i, (tx, ty, w) in enumerate(leaves):
        base = (64, 88)
        # bentuk daun: dua sisi melengkung kasar (poligon piksel, tanpa AA)
        mx, my = (base[0] + tx) // 2, (base[1] + ty) // 2
        dx, dy = tx - base[0], ty - base[1]
        ln = max(1.0, (dx * dx + dy * dy) ** 0.5)
        px, py = -dy / ln, dx / ln
        left = (mx + px * w, my + py * w)
        right = (mx - px * w * 0.72, my - py * w * 0.72)
        fill = RED_M if i == 4 else (MOSS_M if i % 2 else MOSS_L)
        d.polygon([base, left, (tx, ty), right], fill=fill, outline=INK)
        # bidang terang sisi kiri + tulang daun
        d.polygon([base, left, (tx, ty)], fill=MOSS_L if i != 4 else RED_D)
        d.line([base, (tx, ty)], fill=MOSS_D if i != 4 else RED_D, width=2)
        # takik gigitan di tepi (jejak penjara, bukan daun segar pasar)
        d.ellipse([left[0] - 4, left[1] - 4, left[0] + 4, left[1] + 4], fill=(0, 0, 0, 0))
    for sx, sy in [(40, 104), (88, 102)]:  # daun layu menjuntai dari simpul
        d.polygon([(64, 88), (sx, sy), (sx + (10 if sx < 64 else -10), sy - 16)], fill=MOSS_D, outline=INK)
    # batang berkumpul + simpul tali linen
    for tx, ty, _ in leaves:
        d.line([(64, 92), ((64 + tx) // 2, (88 + ty) // 2 + 6)], fill=SEPIA_M, width=3)
    d.rectangle([54, 84, 74, 98], fill=BONE_M, outline=INK)
    for y in (89, 93, 97):
        span(d, y, 55, 73, BONE_D)
    span(d, 87, 54, 70, BONE_L)
    # ujung tali menjuntai + segel amber kecil (keluarga item Tudor)
    d.line([(70, 100), (78, 112)], fill=BONE_D, width=3)
    d.polygon([(64, 104), (70, 110), (64, 116), (58, 110)], fill=AMBER_M, outline=INK)
    img.save(ART / "item_daun.png")
    return img


def draw_sumur():
    """Bibir sumur vertikal: cincin batu elips, mulut hitam pekat, tiang
    rantai + ember miring. Prop dunia 128, alas elips mengikuti lantai."""
    img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([14, 92, 114, 116], fill=(0, 0, 0, 120))  # kontak lantai
    # dinding cincin (bawah elips)
    d.pieslice([18, 52, 110, 104], 0, 180, fill=STONE_M, outline=INK)
    for x in range(26, 104, 13):  # sambungan batu vertikal
        d.line([(x, 82), (x - 2, 100)], fill=STONE_D, width=2)
    span(d, 92, 24, 104, STONE_D)
    # bibir atas + mulut sumur
    d.ellipse([18, 40, 110, 84], fill=STONE_L, outline=INK)
    d.ellipse([28, 47, 100, 77], fill=(9, 9, 12, 255), outline=STONE_D)
    d.arc([28, 47, 100, 77], 180, 330, fill=STONE_M, width=3)  # rim dalam terang
    # retak + lumut di bibir kiri bawah
    d.line([(34, 74), (42, 82), (40, 92)], fill=INK, width=2)
    for x, y in [(24, 84), (30, 90), (96, 88), (102, 80)]:
        d.rectangle([x, y, x + 6, y + 4], fill=MOSS_M)
    # tiang + palang + rantai ke ember
    d.rectangle([100, 14, 108, 66], fill=SEPIA_D, outline=INK)
    d.rectangle([58, 12, 110, 20], fill=SEPIA_M, outline=INK)
    span(d, 13, 60, 108, BONE_D)
    for y in range(20, 44, 6):  # mata rantai
        d.ellipse([62, y, 70, y + 7], outline=STONE_L, width=2)
    # ember miring di mulut sumur
    d.polygon([(52, 44), (80, 40), (76, 62), (56, 64)], fill=STONE_M, outline=INK)
    d.polygon([(52, 44), (80, 40), (78, 48), (54, 52)], fill=(9, 9, 12, 255))
    span(d, 56, 55, 77, STONE_D)
    d.line([(56, 46), (66, 34), (76, 42)], fill=STONE_L, width=2)  # gagang
    # sorot amber kecil di tepi kiri (lentera pemain, bukan api kekuatan)
    d.arc([18, 40, 110, 84], 150, 215, fill=AMBER_M, width=3)
    img.save(ART / "sumur.png")
    return img


def silhouette_strip():
    """Strip hitam roster dari sheet eksplorasi asli (frame idle depan):
    uji siluet skill — massa tubuh harus terbaca tanpa warna/alat."""
    kinds = ["hero", "guard", "sipir", "cultist", "boss", "dog", "wraith", "sela"]
    cells = []
    for k in kinds:
        sheet = Image.open(ART / f"{k}_explore_sheet.png").convert("RGBA")
        # sheet 864x1344: 9 kolom? frame dihitung dari _frame_src game;
        # ambil sel pertama baris pertama sesuai proporsi aktor.
        fw, fh = sheet.width // 6, sheet.height // 7  # kontrak _frame_src game
        frame = sheet.crop((0, 0, fw, fh))
        bbox = frame.getbbox()
        if bbox:
            frame = frame.crop(bbox)
        black = Image.new("RGBA", frame.size, (0, 0, 0, 0))
        alpha = frame.split()[3].point(lambda a: 255 if a > 24 else 0)
        black.paste((0, 0, 0, 255), (0, 0), alpha)
        cells.append((k, frame, black))
    h = max(c[1].height for c in cells) + 8
    w = sum(max(c[1].width, c[2].width) for c in cells) + 8 * (len(cells) + 1)
    strip = Image.new("RGBA", (w, h * 2), (216, 201, 165, 255))  # latar krem skill
    x = 8
    for _, frame, black in cells:
        strip.alpha_composite(frame, (x, h - frame.height - 4))
        strip.alpha_composite(black, (x, h * 2 - black.height - 4))
        x += max(frame.width, black.width) + 8
    strip.save(QC / "siluet-v21.png")
    strip.resize((strip.width * 2, strip.height * 2), Image.NEAREST).save(QC / "contact-v21-2x.png")
    return kinds


if __name__ == "__main__":
    QC.mkdir(exist_ok=True)
    daun = draw_daun()
    sumur = draw_sumur()
    kinds = silhouette_strip()
    for name, im in [("item_daun", daun), ("sumur", sumur)]:
        cols = {p for p in im.getdata() if p[3] > 0}
        print(name, im.size, "warna opak:", len(cols))
    print("siluet roster:", ", ".join(kinds))
