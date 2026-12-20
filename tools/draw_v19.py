#!/usr/bin/env python3
"""Penjara Tudor v19 siklus 4: portrait tinta khas tiap NPC dialog
(Bram/petugas sita/tahanan sel baru/pemuja sekarat — tidak lagi meminjam
portrait musuh generik), model dokumen lore + rak arsip, poles item
roti/penenang untuk kebutuhan Sela. Basis gaya tools/draw_v17.py
(bust tinta 192x224 -> file game 288x360, arsiran tangan, rim amber).
Semua orisinal; api tetap hanya Seq.7 (tidak ada nyala di portrait)."""
import importlib.util, math, os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("v17", os.path.join(ROOT, "tools", "draw_v17.py"))
v17 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v17)
v14 = v17.v14
ART, PISKEL, QC = v14.ART, v14.PISKEL, os.path.join(ROOT, "qc")
os.makedirs(QC, exist_ok=True)
_sh = v17._sh
AMBER, AMBER_L, BLOOD, BLOOD_L = v14.AMBER, v14.AMBER_L, v14.BLOOD, v14.BLOOD_L
BONE, BONE_D, IRON, IRON_D, MOSS = v14.BONE, v14.BONE_D, v14.IRON, v14.IRON_D, v14.MOSS

# Kartu identitas NPC: massa wajah/postur beda, bukan cuma aksesori.
v17.INK_CFG.update({
 # Bram: penjaga tua, rahang lebar lelah, janggut abu pendek, tatapan turun.
 "bram": dict(skin=(196, 152, 112), coat=(64, 60, 52), panel=(88, 80, 62),
              gear="beard", brow=1, mouth=-1, gaze=-2, jaw=1.04),
 # Petugas sita: wajah sempit rapi, kerah tinggi juru catat, tatapan menilai.
 "petugas": dict(skin=(210, 176, 140), coat=(52, 54, 64), panel=(70, 74, 88),
                 gear="hat", brow=3, mouth=0, gaze=3, jaw=0.84),
 # Tahanan sel baru: kepala sempit, rahang tajam lapar, tatapan menyamping.
 "tahanan2": dict(skin=(176, 132, 96), coat=(82, 70, 52), panel=(58, 48, 36),
                  gear="beard", brow=4, mouth=-2, gaze=4, jaw=0.86),
 # Pemuja sekarat: kurus, tudung turun, mata cekung menghadap lilin padam.
 "pemuja": dict(skin=(202, 178, 150), coat=(74, 28, 32), panel=(48, 18, 22),
                gear="hood", brow=-2, mouth=-2, gaze=-4, jaw=0.74, accent="sun"),
})

def npc_ink(name):
    im = v17.ink_portrait(name)
    d = ImageDraw.Draw(im)
    if name == "bram":
        # topi penjaga tua terangkat di dahi + lencana kusam + gelang kunci dada
        d.ellipse([52, 18, 140, 40], fill=(46, 44, 40, 255))
        d.polygon([(62, 30), (68, 6), (124, 6), (130, 30)], fill=(62, 58, 52, 255))
        d.rectangle([64, 24, 128, 32], fill=(96, 28, 32, 255))
        d.ellipse([88, 8, 104, 24], fill=AMBER)
        d.ellipse([92, 12, 100, 20], fill=BLOOD)
        for i in range(5):  # janggut abu: garis terang di atas janggut gelap
            x = 76 + i * 9
            d.line([(x, 108), (x + 3, 142)], fill=(128, 122, 110, 255), width=1)
        d.ellipse([128, 148, 150, 170], outline=IRON, width=3)  # gelang kunci
        for i, dx in enumerate((132, 140, 147)):
            d.line([(dx, 166), (dx, 182)], fill=IRON, width=3)
            d.line([(dx, 178), (dx + 5, 178)], fill=IRON, width=2)
        d.line([(58, 62), (70, 66)], fill=(60, 42, 34, 255), width=2)  # kerut mata
        d.line([(122, 66), (134, 62)], fill=(60, 42, 34, 255), width=2)
    elif name == "petugas":
        # ganti topi hero jadi topi juru sita datar + kacamata + buku ledger
        d.rectangle([50, 4, 142, 34], fill=(30, 28, 34, 255))
        d.rectangle([44, 30, 148, 38], fill=(30, 28, 34, 255))
        d.rectangle([50, 26, 142, 32], fill=AMBER)
        for cx in (78, 114):  # kacamata bundar juru catat
            d.ellipse([cx - 13, 58, cx + 13, 82], outline=(206, 170, 96, 255), width=2)
        d.line([(91, 66), (101, 66)], fill=(206, 170, 96, 255), width=2)
        d.polygon([(96, 122), (96, 150), (82, 138)], fill=(226, 214, 182, 255))  # kerah kertas
        d.polygon([(96, 122), (110, 138), (96, 150)], fill=(196, 182, 150, 255))
        d.polygon([(118, 168), (176, 156), (180, 214), (122, 224)], fill=(74, 52, 36, 255))  # ledger
        d.polygon([(124, 172), (170, 162), (172, 206), (128, 214)], fill=BONE)
        for i in range(4):
            y = 176 + i * 9
            d.line([(130, y), (166, y - 6)], fill=(90, 78, 60, 255), width=2)
        d.line([(132, 200), (160, 194)], fill=BLOOD, width=3)  # coretan merah
        d.ellipse([34, 158, 52, 176], outline=AMBER, width=3)  # timbangan kecil dada
        d.line([(43, 150), (43, 176)], fill=AMBER, width=2)
        d.line([(28, 156), (58, 156)], fill=AMBER, width=2)
    elif name == "tahanan2":
        # rambut dicukur kasar (tutup janggut panjang jadi kerah kain), bekas luka
        d.ellipse([58, 14, 134, 48], fill=(40, 32, 24, 255))
        for i in range(12):
            x = 62 + i * 6
            d.line([(x, 20), (x + 2, 38)], fill=(86, 70, 50, 255), width=1)
        d.polygon([(66, 112), (126, 112), (118, 140), (74, 140)], fill=(96, 84, 64, 255))
        d.line([(118, 52), (128, 88)], fill=(150, 84, 70, 255), width=3)  # bekas luka pipi
        d.line([(120, 60), (126, 58)], fill=(52, 32, 28, 255), width=2)
        d.line([(122, 74), (128, 72)], fill=(52, 32, 28, 255), width=2)
        for i in range(6):  # jahitan tambalan dada
            x = 58 + i * 7
            d.line([(x, 168), (x + 4, 168)], fill=BONE, width=2)
        d.rectangle([52, 160, 96, 196], outline=(44, 36, 26, 255), width=2)
        d.ellipse([140, 150, 156, 166], outline=IRON, width=3)  # belenggu pergelangan
    elif name == "pemuja":
        # lelehan lilin di dahi + lingkaran mata cekung + lilin padam di dada
        d.polygon([(88, 30), (104, 30), (100, 58), (92, 58)], fill=(226, 214, 182, 255))
        d.ellipse([90, 52, 102, 66], fill=(216, 201, 165, 255))
        for cx in (78, 112):
            d.ellipse([cx - 12, 76, cx + 12, 86], fill=(70, 48, 44, 255))
        d.rectangle([128, 160, 144, 204], fill=BONE)  # lilin padam (tanpa nyala)
        d.rectangle([128, 160, 136, 204], fill=(226, 214, 182, 255))
        d.line([(136, 160), (136, 150)], fill=(30, 24, 20, 255), width=2)
        d.ellipse([122, 200, 150, 210], fill=(150, 136, 108, 255))
        for i in range(8):  # arsir cekung pipi lebih rapat
            y = 84 + i * 3
            d.line([(112, y), (122, y + 3)], fill=(64, 40, 38, 255), width=1)
    return im

def game_frame(ink):
    im = Image.new("RGBA", (288, 360), (26, 22, 28, 255))
    d = ImageDraw.Draw(im)
    for y in range(360):
        t = y / 360
        d.line([(0, y), (288, y)], fill=(int(26 + 10 * t), int(22 + 8 * t), int(28 + 6 * t), 255))
    im.alpha_composite(ink.resize((288, 336), Image.NEAREST), (0, 12))
    d = ImageDraw.Draw(im)
    d.rectangle([4, 4, 283, 355], outline=(150, 132, 100, 255), width=3)
    d.rectangle([10, 10, 277, 349], outline=(60, 52, 44, 255), width=1)
    for cx, cy in [(4, 4), (283, 4), (4, 355), (283, 355)]:
        d.polygon([(cx, cy - 6), (cx + 6, cy), (cx, cy + 6), (cx - 6, cy)], fill=AMBER)
    return im

def item_dokumen():
    """Model dokumen lore 128x128: lembar lipat, sudut sobek, segel Tudor."""
    p = v14.Pen(64, 64)
    p.ell(10, 52, 44, 8, (0, 0, 0, 90))
    p.poly([(16, 8), (44, 4), (52, 14), (48, 56), (18, 58)], BONE)
    p.poly([(16, 8), (32, 6), (30, 58), (18, 58)], (226, 214, 182, 255))
    p.poly([(44, 4), (52, 14), (42, 16)], BONE_D)  # sudut terlipat/sobek
    for i in range(5):
        y = 18 + i * 7
        p.line([(22, y), (44 - (i % 2) * 8, y - 1)], (96, 82, 62, 255), 2)
    p.line([(22, 48), (36, 47)], BLOOD, 2)  # coretan nama
    p.ell(38, 42, 13, 13, BLOOD_L)  # segel lilin
    p.ell(41, 45, 7, 7, BLOOD)
    p.poly([(44, 45), (47, 48), (44, 52), (41, 48)], AMBER_L)
    p.outline()
    return p.im.resize((128, 128), Image.NEAREST)

def prop_rak_arsip():
    """Rak arsip 96x96 untuk pickup lemari: volume, berkas miring, label."""
    p = v14.Pen(96, 96)
    p.poly([(14, 92), (18, 10), (74, 6), (78, 92)], (74, 56, 40, 255))
    p.poly([(18, 10), (74, 6), (84, 14), (26, 18)], (104, 80, 54, 255))
    p.poly([(74, 6), (84, 14), (86, 92), (78, 92)], (52, 40, 28, 255))
    for i in range(3):
        y = 22 + i * 24
        p.rect(22, y, 50, 20, (38, 30, 22, 255))
        for j in range(5):
            x = 25 + j * 9
            col = [(150, 128, 92, 255), (120, 96, 66, 255), (96, 84, 64, 255),
                   (128, 44, 46, 255), (84, 94, 70, 255)][(j + i) % 5]
            tilt = 3 if (j + i) % 4 == 3 else 0
            p.poly([(x, y + 18), (x + tilt, y + 3), (x + 6 + tilt, y + 3), (x + 6, y + 18)], col)
        p.rect(24, y + 20, 46, 3, (120, 92, 60, 255))
        p.rect(40, y + 21, 14, 5, BONE_D)
    p.poly([(70, 66), (88, 60), (90, 76), (72, 82)], BONE)  # berkas jatuh menyembul
    p.line([(74, 68), (86, 64)], BONE_D, 2)
    p.outline()
    return p.im

def polish_item(name):
    """Poles item kebutuhan Sela: roti belah dua / penenang label Sela."""
    im = Image.open(os.path.join(ART, "item_" + name + ".png")).convert("RGBA")
    d = ImageDraw.Draw(im)
    if name == "roti":  # garis belah: roti yang dibagi dua (janji party)
        d.line([(64, 34), (60, 96)], fill=(96, 62, 32, 255), width=5)
        d.line([(66, 36), (62, 94)], fill=(226, 182, 116, 255), width=2)
    elif name == "penenang":  # simpul kain ungu Sela di leher botol
        d.polygon([(48, 30), (80, 30), (72, 44), (56, 44)], fill=(84, 62, 104, 255))
        d.ellipse([58, 34, 70, 46], fill=(120, 96, 150, 255))
    return im

def main():
    busts = {}
    for name in ("bram", "petugas", "tahanan2", "pemuja"):
        ink = npc_ink(name)
        busts[name] = ink
        po = game_frame(ink)
        po.save(os.path.join(ART, name + "_portrait.png"), optimize=True)
        v14.save_piskel(name + "_portrait", [po], 1)
        print(name, "portrait", po.size, "warna", len(set(ink.convert("RGB").getdata())))
    strip = Image.new("RGBA", (192 * 4, 224), (24, 20, 26, 255))
    for i, name in enumerate(("bram", "petugas", "tahanan2", "pemuja")):
        strip.alpha_composite(busts[name], (i * 192, 0))
    strip.save(os.path.join(QC, "portrait-tinta-npc-v19.png"), optimize=True)
    doc = item_dokumen()
    doc.save(os.path.join(ART, "item_dokumen.png"), optimize=True)
    v14.save_piskel("item_dokumen", [doc], 1)
    rak = prop_rak_arsip()
    rak.save(os.path.join(ART, "rak_arsip.png"), optimize=True)
    v14.save_piskel("rak_arsip", [rak], 1)
    for n in ("roti", "penenang"):
        im = polish_item(n)
        im.save(os.path.join(ART, "item_" + n + ".png"), optimize=True)
        v14.save_piskel("item_" + n, [im], 1)
    sheet = Image.new("RGBA", (192 * 4, 224 + 140), (24, 20, 26, 255))
    sheet.alpha_composite(strip, (0, 0))
    sheet.alpha_composite(doc, (40, 236))
    sheet.alpha_composite(rak.resize((128, 128), Image.NEAREST), (220, 236))
    for i, n in enumerate(("roti", "penenang")):
        sheet.alpha_composite(Image.open(os.path.join(ART, "item_" + n + ".png")), (400 + i * 160, 236))
    sheet.save(os.path.join(QC, "npc-props-v19.png"), optimize=True)
    print("qc/npc-props-v19.png", sheet.size)

if __name__ == "__main__":
    main()
