#!/usr/bin/env python3
"""v43 (siklus 10): poles visual satu bahasa warna.

Audit v42: rim amber v40 menyatukan tepi, tapi nilai tengah roster/props/
item/portrait masih beda generasi (v34/v35/v37/v39/v42) — sebagian datar
abu, sebagian hangat. Pass grade tunggal untuk semua sheet, portrait,
props, item, lantai/tembok:
- kurva S sangat halus (kontras lokal naik, hitam/putih tidak clipping);
- saturasi +7% agar aksen identitas (merah kusam, kuningan, teal
  Pendengar, ungu Sela) terbaca di HP tanpa jadi kartun;
- split-tone: bayangan sedikit dingin ungu-biru, highlight sedikit hangat
  amber (bahasa lentera vs gelap penjara, sejalan lighting LUT v33).
Alpha TIDAK berubah (assert) -> mask limb/pivot/animasi/save aman.
Grade tidak idempoten: penanda qc/v43-after/applied.json mencegah
jalan kedua menumpuk grade. Contact roster/props/item/portrait sesudah.
"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(__file__), "..")
ART = os.path.join(ROOT, "assets/art")
QC = os.path.join(ROOT, "qc/v43-after")
os.makedirs(QC, exist_ok=True)
MARK = os.path.join(QC, "applied.json")

def grade43(path):
    im = Image.open(path).convert("RGBA")
    a = np.asarray(im).astype(np.float32)
    alpha = a[:, :, 3]
    rgb = a[:, :, :3] / 255.0
    # kurva S halus: x + k*sin(pi*(x-0.5)) bentuk, k kecil
    rgb = np.clip(rgb + 0.055 * np.sin(np.pi * (rgb - 0.5)) * -1.0 * -1.0, 0, 1)
    # saturasi +7%
    lum = (0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2])[:, :, None]
    rgb = np.clip(lum + (rgb - lum) * 1.07, 0, 1)
    # split-tone: bayangan dingin, highlight hangat (kuat menurut jarak lum)
    lum2 = lum[:, :, 0]
    shadow_w = np.clip(0.5 - lum2, 0, 0.5) * 2.0   # 1 di hitam
    high_w = np.clip(lum2 - 0.5, 0, 0.5) * 2.0     # 1 di putih
    rgb[:, :, 0] += high_w * 0.020 - shadow_w * 0.006
    rgb[:, :, 1] += high_w * 0.008 - shadow_w * 0.002
    rgb[:, :, 2] += shadow_w * 0.022 - high_w * 0.014
    rgb = np.clip(rgb, 0, 1)
    out = np.dstack([rgb * 255.0, alpha]).astype(np.uint8)
    assert (out[:, :, 3] == np.asarray(im)[:, :, 3]).all(), path
    # piksel transparan penuh tetap nol agar tidak ada halo warna
    out[alpha == 0] = 0
    Image.fromarray(out, "RGBA").save(path)
    return int((alpha > 128).sum())

def contact(names, fname, cell, cols, crop=None):
    rows = (len(names) + cols - 1) // cols
    out = Image.new("RGB", (cols * cell[0], rows * cell[1]), (26, 23, 33))
    d = ImageDraw.Draw(out)
    for idx, name in enumerate(names):
        p = os.path.join(ART, name + ".png")
        if not os.path.exists(p):
            continue
        im = Image.open(p)
        if crop:
            im = im.crop(crop(im))
        im.thumbnail((cell[0] - 12, cell[1] - 30))
        x, y = (idx % cols) * cell[0], (idx // cols) * cell[1]
        out.paste(im, (x + (cell[0] - im.width) // 2, y + 24), im if im.mode == "RGBA" else None)
        d.text((x + 8, y + 6), name, fill=(240, 220, 170))
    out.save(os.path.join(QC, fname))

def main():
    if os.path.exists(MARK):
        print("v43 grade sudah diterapkan (applied.json) — lewati agar tidak menumpuk")
        return
    sheets = sorted(glob.glob(os.path.join(ART, "*_sheet.png")))
    portraits = sorted(glob.glob(os.path.join(ART, "*_portrait*.png")))
    items = sorted(glob.glob(os.path.join(ART, "item_*.png")))
    props = [os.path.join(ART, n + ".png") for n in
             ("barrel", "crate", "bones", "chains", "bed", "altar", "torch",
              "meja_sita", "lemari_arsip", "jendela_jeruji", "rak_arsip",
              "sumur", "floor_stone", "wall_stone", "title_bg", "splash_logo")]
    files = sheets + portraits + items + [p for p in props if os.path.exists(p)]
    total = sum(grade43(p) for p in files)
    print("v43 grade", len(files), "file,", total, "px opak")
    with open(MARK, "w") as fh:
        json.dump({"files": len(files), "opaque_px": total}, fh)
    roster = ["hero", "sela", "guard", "cultist", "dog", "sipir", "boss",
              "wraith", "sela_wraith", "sipir_sumur", "penakar", "guard_elite",
              "dog_elite", "cultist_elite", "sipir_isolasi", "prisoner"]
    contact([n + "_battle_sheet" for n in roster], "roster-v43.png", (150, 185), 8,
            crop=lambda im: (0, 0, im.width // 6, im.height // 5))
    contact([os.path.basename(p)[:-4] for p in props if os.path.exists(p)],
            "lingkungan-v43.png", (150, 165), 8)
    contact([os.path.basename(p)[:-4] for p in items], "item-v43.png", (130, 150), 8)
    contact(["hero_portrait", "sela_portrait", "boss_portrait", "pendengar_portrait",
             "pendengar_portrait_waspada", "sipir_isolasi_portrait", "bram_portrait",
             "garam_portrait"], "portrait-v43.png", (150, 205), 8)
    print("contact ok")

if __name__ == "__main__":
    main()
