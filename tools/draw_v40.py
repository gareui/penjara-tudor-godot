#!/usr/bin/env python3
"""v40 (siklus 7): poles visual karakter/lingkungan/props/ikon.

Audit screenshot v39: roster/props terbaca, tapi tepi siluet sisi lentera
(kiri-atas) masih menyatu dengan latar gelap di beberapa aktor lama
(guard/cultist/dog/sipir/wraith/NPC) dan props/item belum satu bahasa
cahaya dengan bust v39. Pass ini, untuk semua sheet explore+battle,
props, dan model item:
- rim amber 1px di tepi kiri/atas siluet (cahaya lentera dari kiri),
  dibaurkan ke warna amber tetap (konvergen bila dijalankan ulang);
- outline bawah/kanan digelapkan (badan lepas dari lantai/latar);
- regang nilai sangat halus (1.04) agar wajah/pakaian tidak mundur.
Alpha tidak berubah sama sekali -> mask limb, pivot, animasi, save aman.
Contact sheet qc/v40-after/roster-v40.png + props-v40.png.
"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(__file__), "..")
ART = os.path.join(ROOT, "assets/art")
QC = os.path.join(ROOT, "qc/v40-after")
os.makedirs(QC, exist_ok=True)
RIM = np.array([232, 163, 78], np.float32)


def polish40(path):
    im = Image.open(path).convert("RGBA")
    a = np.asarray(im).astype(np.float32)
    alpha = a[:, :, 3] > 128
    if not alpha.any():
        return 0
    rgb = a[:, :, :3]
    rgb = np.clip(128 + (rgb - 128) * 1.04, 0, 255)
    # tepi kiri/atas = rim amber; tepi kanan/bawah = gelap
    left = np.zeros_like(alpha); left[:, 1:] = alpha[:, :-1]
    up = np.zeros_like(alpha); up[1:, :] = alpha[:-1, :]
    right = np.zeros_like(alpha); right[:, :-1] = alpha[:, 1:]
    down = np.zeros_like(alpha); down[:-1, :] = alpha[1:, :]
    rim_edge = alpha & (~left | ~up)
    dark_edge = alpha & (~right | ~down) & ~rim_edge
    lum = rgb.mean(axis=2)
    rim_sel = rim_edge & (lum < 215)
    rgb[rim_sel] = rgb[rim_sel] * 0.52 + RIM * 0.48
    rgb[dark_edge] *= 0.55
    out = np.dstack([np.clip(rgb, 0, 255), a[:, :, 3]]).astype(np.uint8)
    # alpha persis sama (mask/pivot aman)
    assert (out[:, :, 3] == np.asarray(im)[:, :, 3]).all()
    Image.fromarray(out, "RGBA").save(path)
    return int(rim_sel.sum())


def main():
    sheets = sorted(glob.glob(os.path.join(ART, "*_sheet.png")))
    props = [os.path.join(ART, n + ".png") for n in
             ("barrel", "crate", "bones", "chains", "bed", "altar", "torch",
              "meja_sita", "lemari_arsip", "jendela_jeruji", "rak_arsip",
              "sumur", "floor_stone", "wall_stone")]
    items = sorted(glob.glob(os.path.join(ART, "item_*.png")))
    total = 0
    for p in sheets + [p for p in props if os.path.exists(p)] + items:
        total += polish40(p)
    print("v40 polish", len(sheets), "sheet", len(items), "item rim px", total)
    # contact roster battle idle
    names = ["hero", "sela", "guard", "cultist", "dog", "sipir", "boss",
             "wraith", "sela_wraith", "sipir_sumur", "penakar", "guard_elite",
             "dog_elite", "cultist_elite", "sipir_isolasi", "prisoner"]
    out = Image.new("RGB", (8 * 150, 2 * 185), (26, 23, 33))
    d = ImageDraw.Draw(out)
    for idx, name in enumerate(names):
        p = os.path.join(ART, f"{name}_battle_sheet.png")
        if not os.path.exists(p):
            continue
        im = Image.open(p)
        cell_w = im.width // 6
        cell_h = im.height // 5
        fr = im.crop((0, 0, cell_w, cell_h))
        fr.thumbnail((130, 150))
        x, y = (idx % 8) * 150, (idx // 8) * 185
        out.paste(fr, (x + 10, y + 22), fr)
        d.text((x + 8, y + 5), name, fill=(240, 220, 170))
    out.save(os.path.join(QC, "roster-v40.png"))
    # contact props+item
    tiles = [os.path.basename(p)[:-4] for p in props if os.path.exists(p)] + \
            [os.path.basename(p)[:-4] for p in items]
    cols = 8
    rows = (len(tiles) + cols - 1) // cols
    out2 = Image.new("RGB", (cols * 130, rows * 130), (26, 23, 33))
    d2 = ImageDraw.Draw(out2)
    for idx, name in enumerate(tiles):
        im = Image.open(os.path.join(ART, name + ".png"))
        im.thumbnail((110, 96))
        x, y = (idx % cols) * 130, (idx // cols) * 130
        out2.paste(im, (x + 10, y + 24), im)
        d2.text((x + 6, y + 5), name, fill=(240, 220, 170))
    out2.save(os.path.join(QC, "props-v40.png"))
    print("v40 contact ok", tiles)


if __name__ == "__main__":
    main()
