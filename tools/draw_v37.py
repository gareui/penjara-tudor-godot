#!/usr/bin/env python3
"""v37 visual: model item Garam Segel, sheet/portrait/mask khusus Sipir
Isolasi (armor berkerak garam + patina hijau + cap segel perisai + mata
pucat lelah), poles keterbacaan roster (kontras nilai + outline tepi
gelap, siluet/mask tidak berubah). Deterministik, tanpa aset luar."""
import hashlib, os, shutil
from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(__file__), "..")
ART = os.path.join(ROOT, "assets/art")
MASK = os.path.join(ROOT, "assets/mask")
QC = os.path.join(ROOT, "qc/v37-after")
os.makedirs(QC, exist_ok=True)

def h2(x, y, s=0):
    return int(hashlib.md5(f"{x},{y},{s}".encode()).hexdigest()[:6], 16)

# ---------- 1) model item garam 128x128 (keluarga item_daun) ----------
def item_garam():
    im = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    OUT = (16, 13, 12, 255)
    # bayangan lantai
    d.ellipse([18, 102, 108, 120], fill=(70, 68, 72, 255), outline=OUT, width=3)
    # kantong linen: trapesium bervolume 3 nilai
    d.polygon([(38, 52), (90, 52), (100, 104), (28, 104)], fill=(122, 102, 74, 255), outline=OUT, width=3)
    d.polygon([(38, 52), (56, 52), (50, 104), (28, 104)], fill=(150, 128, 92, 255))   # sisi terang kiri
    d.polygon([(76, 52), (90, 52), (100, 104), (82, 104)], fill=(88, 72, 50, 255))     # sisi gelap kanan
    d.line([(38, 52), (90, 52)], fill=OUT, width=3)
    # lipatan + jahitan tambalan
    for x in (48, 64, 80):
        d.line([(x, 58), (x - 3, 100)], fill=(88, 72, 50, 255), width=2)
    d.rectangle([58, 80, 76, 96], fill=(104, 86, 60, 255), outline=(60, 46, 32, 255), width=2)
    for i in range(4):
        d.line([(60 + i * 5, 80), (60 + i * 5, 84)], fill=(216, 201, 165, 255), width=2)
    # leher kantong terikat tali
    d.polygon([(46, 52), (82, 52), (76, 38), (52, 38)], fill=(104, 86, 60, 255), outline=OUT, width=3)
    d.rectangle([44, 46, 84, 54], fill=(66, 48, 34, 255), outline=OUT, width=2)
    d.line([(82, 50), (94, 62)], fill=(66, 48, 34, 255), width=4)
    d.line([(46, 50), (36, 64)], fill=(66, 48, 34, 255), width=4)
    # tumpukan kristal garam menyembul dari mulut kantong
    for (cx, cy, r) in [(52, 36, 11), (66, 30, 13), (79, 37, 10), (59, 40, 9), (72, 42, 8)]:
        d.polygon([(cx - r, cy + r // 2), (cx, cy - r), (cx + r, cy + r // 2)],
                  fill=(238, 236, 224, 255), outline=(120, 118, 104, 255), width=2)
        d.polygon([(cx, cy - r), (cx + r, cy + r // 2), (cx, cy + r // 2)],
                  fill=(205, 203, 188, 255))
    for (x, y) in [(50, 26), (70, 18), (84, 28), (60, 14)]:
        d.line([(x - 4, y), (x + 4, y)], fill=(255, 252, 240, 255), width=2)
        d.line([(x, y - 4), (x, y + 4)], fill=(255, 252, 240, 255), width=2)
    # cap segel lilin merah + stempel belah ketupat
    d.ellipse([50, 60, 78, 88], fill=(140, 44, 38, 255), outline=(66, 20, 18, 255), width=3)
    d.ellipse([55, 64, 68, 76], fill=(174, 85, 68, 255))
    d.polygon([(64, 66), (72, 74), (64, 82), (56, 74)], outline=(240, 214, 170, 255), width=3)
    d.ellipse([61, 71, 67, 77], fill=(240, 214, 170, 255))
    # tag belah ketupat amber khas item Tudor
    d.polygon([(104, 92), (120, 108), (104, 124), (88, 108)], fill=(190, 138, 52, 255), outline=OUT, width=3)
    d.polygon([(104, 100), (112, 108), (104, 116), (96, 108)], fill=(232, 186, 96, 255))
    im.save(os.path.join(ART, "item_garam.png"))
    return im

# ---------- 2) Sipir Isolasi dari sheet sipir ----------
def isolasi_sheet(src_name, dst_name, cell_w, cell_h):
    im = Image.open(os.path.join(ART, src_name)).convert("RGBA")
    px = im.load(); W, H = im.size
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0)); op = out.load()
    for y in range(H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            # armor biru-abu -> baja pucat berpatina hijau garam
            if b > r + 8 and b >= g:  # keluarga biru-abu armor
                lum = (r + g + b) / 3.0
                r = int(lum * 0.92); g = int(lum * 1.02 + 6); b = int(lum * 0.94)
            # merah segel dibuat lebih kusam/tua
            elif r > 110 and r > g + 40 and r > b + 40:
                r = int(r * 0.82); g = int(g * 0.8); b = int(b * 0.8)
            # mata amber -> pucat lelah (tidak pernah tidur)
            elif r > 200 and 140 < g < 210 and b < 130:
                r, g, b = 232, 228, 196
            op[x, y] = (r, g, b, a)
    # kerak garam: piksel tepi atas (transparan di atasnya) diputihkan
    # + bintik kerak deterministik pada armor terang di paruh atas sel
    for y in range(H):
        for x in range(W):
            r, g, b, a = op[x, y]
            if a == 0:
                continue
            above = op[x, y - 3][3] if y >= 3 else 0
            lum = (r + g + b) / 3.0
            cy = y % cell_h
            if above == 0 and lum > 60 and cy < cell_h * 0.85:
                op[x, y] = (236, 234, 220, a)          # garis kerak di bahu/helm/perisai
            elif lum > 95 and cy < cell_h * 0.62 and h2(x // 3, y // 3, 37) % 23 == 0:
                op[x, y] = (226, 224, 208, a)          # bintik garam menempel
            elif lum > 80 and h2(x // 2, y, 71) % 61 == 0:
                op[x, y] = (96, 122, 96, a)            # lelehan patina hijau
    out.save(os.path.join(ART, dst_name))
    return out

def isolasi_portrait():
    im = Image.open(os.path.join(ART, "sipir_portrait.png")).convert("RGBA")
    px = im.load(); W, H = im.size
    for y in range(H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            if b > r + 8 and b >= g:
                lum = (r + g + b) / 3.0
                px[x, y] = (int(lum * 0.92), int(lum * 1.02 + 6), int(lum * 0.94), a)
            elif r > 110 and r > g + 40 and r > b + 40:
                px[x, y] = (int(r * 0.82), int(g * 0.8), int(b * 0.8), a)
            elif r > 200 and 140 < g < 210 and b < 130:
                px[x, y] = (232, 228, 196, a)
    # kerak garam di bahu/helm + cincin kunci jeruji besar di dada bawah
    for y in range(H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if a and (r + g + b) / 3.0 > 95 and y < H * 0.62 and h2(x // 3, y // 3, 37) % 19 == 0:
                px[x, y] = (230, 228, 212, a)
    d = ImageDraw.Draw(im)
    kx, ky = W - 62, H - 78
    d.ellipse([kx - 26, ky - 26, kx + 26, ky + 26], outline=(196, 158, 84, 255), width=7)
    d.line([(kx + 14, ky + 20), (kx + 34, ky + 52)], fill=(196, 158, 84, 255), width=8)
    d.line([(kx + 34, ky + 52), (kx + 22, ky + 54)], fill=(196, 158, 84, 255), width=7)
    d.line([(kx + 28, ky + 42), (kx + 17, ky + 44)], fill=(196, 158, 84, 255), width=7)
    d.ellipse([34, H - 92, 84, H - 42], fill=(128, 40, 34, 255), outline=(66, 20, 18, 255), width=4)
    d.polygon([(59, H - 82), (74, H - 67), (59, H - 52), (44, H - 67)], outline=(240, 214, 170, 255), width=4)
    im.save(os.path.join(ART, "sipir_isolasi_portrait.png"))
    return im

# ---------- 3) poles keterbacaan roster ----------
ROSTER = ["hero", "sela", "guard", "prisoner", "cultist", "boss", "sipir",
          "wraith", "sela_wraith", "dog", "sipir_sumur", "penakar",
          "guard_elite", "dog_elite", "cultist_elite",
          "bram", "petugas", "garam", "tahanan2", "pemuja"]

def polish(path):
    im = Image.open(path).convert("RGBA")
    px = im.load(); W, H = im.size
    src = im.copy(); sp = src.load()
    for y in range(H):
        for x in range(W):
            r, g, b, a = sp[x, y]
            if a == 0:
                continue
            # regang nilai menjauhi abu tengah: wajah/pakaian lebih terbaca
            def stretch(v):
                return max(0, min(255, int(128 + (v - 128) * 1.10)))
            r, g, b = stretch(r), stretch(g), stretch(b)
            # saturasi halus agar aksen identitas tidak tenggelam di gelap
            lum = (r + g + b) / 3.0
            r = max(0, min(255, int(lum + (r - lum) * 1.08)))
            g = max(0, min(255, int(lum + (g - lum) * 1.08)))
            b = max(0, min(255, int(lum + (b - lum) * 1.08)))
            # tepi siluet terang digelapkan 1px: badan lepas dari latar
            edge = (x == 0 or sp[x - 1, y][3] == 0 or x == W - 1 or sp[x + 1, y][3] == 0
                    or y == 0 or sp[x, y - 1][3] == 0 or y == H - 1 or sp[x, y + 1][3] == 0)
            if edge and lum > 92:
                r, g, b = int(r * 0.42), int(g * 0.40), int(b * 0.42)
            px[x, y] = (r, g, b, a)
    im.save(path)

if __name__ == "__main__":
    g = item_garam()
    eb = isolasi_sheet("sipir_explore_sheet.png", "sipir_isolasi_explore_sheet.png", 144, 192)
    bb = isolasi_sheet("sipir_battle_sheet.png", "sipir_isolasi_battle_sheet.png", 288, 320)
    pr = isolasi_portrait()
    shutil.copy(os.path.join(MASK, "sipir_battle_mask.png"),
                os.path.join(MASK, "sipir_isolasi_battle_mask.png"))
    polish(os.path.join(ART, "sipir_isolasi_explore_sheet.png"))
    polish(os.path.join(ART, "sipir_isolasi_battle_sheet.png"))
    for name in ROSTER:
        for suf in ("_explore_sheet.png", "_battle_sheet.png"):
            p = os.path.join(ART, name + suf)
            if os.path.exists(p):
                polish(p)
    # contact sheet QC: item + sipir isolasi battle/explore + portrait
    sheet = Image.new("RGBA", (288 + 144 + 288 + 128, 340), (24, 22, 28, 255))
    sheet.alpha_composite(bb.crop((0, 0, 288, 320)), (0, 10))
    sheet.alpha_composite(eb.crop((0, 0, 144, 192)).resize((216, 288), Image.NEAREST), (288, 30))
    sheet.alpha_composite(pr.resize((216, 270), Image.NEAREST), (504, 40))
    sheet.alpha_composite(g.resize((128, 128), Image.NEAREST), (720, 180))
    sheet.convert("RGB").save(os.path.join(QC, "aset-v37.png"))
    print("v37 art ok:", os.listdir(QC))
