#!/usr/bin/env python3
"""v117 visual overhaul: volume 3-nilai baked ke sheet/portrait/props.

Sumber SELALU original v116 (git 6bd1ef6) agar rerun tidak dobel-apply.
Alpha dipertahankan persis (mask battle tetap selaras, pivot tidak berubah).
Teknik per sel frame:
- gradien silinder melintasi bbox siluet: terang di 34% lebar (sisi lentera
  kiri), gelap di tepi kanan -> badan tidak lagi slab datar;
- rim amber tipis di tepi kiri/atas, bayang dalam di tepi kanan/bawah;
- lipatan kain: garis vertikal gelap-terang berpasangan hanya di bidang
  warna datar lebar (jubah/mantel), mengikuti kolom bbox;
- wajah: piksel kulit diterangkan sedikit + kontras mata dipertahankan;
- posterisasi lembut ke kelipatan 6 agar chunky pixel, bukan gradasi mush.
Environment (lantai/tembok/props): kontras + tekstur retak/lumut deterministik
+ tepi aus terang, satu bahasa batu lembap/jelaga/linen.
"""
import hashlib
import io
import json
import math
import os
import subprocess
import sys

from PIL import Image, ImageEnhance, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "6bd1ef6"
ART = os.path.join(ROOT, "assets", "art")


def save_png(im, path):
    # kuantisasi palet 256: PCK tidak membengkak, alpha persis
    im.quantize(colors=256, method=Image.Quantize.FASTOCTREE).save(path, optimize=True)


def original(path):
    data = subprocess.check_output(
        ["git", "-C", ROOT, "show", f"{BASE}:{path}"])
    return Image.open(io.BytesIO(data)).convert("RGBA")


def clamp(v):
    return max(0, min(255, int(round(v))))


def shade_cell(cell, strength=1.0, folds=True):
    """cell: Image RGBA satu frame. Alpha tidak diubah. (numpy)"""
    import numpy as np
    arr = np.asarray(cell).astype(np.float32)
    alpha = arr[:, :, 3]
    ys, xs = np.nonzero(alpha > 0)
    if len(xs) == 0:
        return cell
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    h, w = alpha.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    u = (xx - x0) / max(1, x1 - x0)
    v = (yy - y0) / max(1, y1 - y0)
    vol = 1.0 + strength * (0.16 * np.exp(-((u - 0.34) ** 2) / 0.045)
                            - 0.20 * np.maximum(0.0, u - 0.62) / 0.38
                            - 0.10 * np.maximum(0.0, 0.14 - u) / 0.14)
    vol *= 1.0 - 0.10 * strength * v
    solid = alpha > 0
    edge_l = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    edge_r = solid & ~np.pad(solid, ((0, 0), (0, 1)))[:, 1:]
    edge_t = solid & ~np.pad(solid, ((1, 0), (0, 0)))[:-1, :]
    edge_b = solid & ~np.pad(solid, ((0, 1), (0, 0)))[1:, :]
    warm = np.zeros_like(vol)
    rim = edge_l | edge_t
    vol = np.where(rim, vol * (1.0 + 0.20 * strength), vol)
    warm = np.where(rim, 14.0 * strength, warm)
    vol = np.where(edge_r | edge_b, vol * (1.0 - 0.26 * strength), vol)
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    skin = (r > 120) & (r > g) & (g > b) & ((r - b) > 35) & (lum > 95)
    if folds and (x1 - x0) > 40:
        cloth = solid & ~skin & (lum > 25) & (lum < 175) & (v > 0.28)
        for fr in (0.30, 0.52, 0.74):
            fc = int(x0 + (x1 - x0) * fr)
            for d, f in ((0, 0.80), (1, 0.80), (2, 1.10), (3, 1.10)):
                col = np.zeros_like(solid)
                if 0 <= fc + d < w:
                    col[:, fc + d] = True
                vol = np.where(cloth & col, vol * f, vol)
    vol = np.where(skin, vol * 1.07, vol)
    out = np.zeros_like(arr)
    for i, add in enumerate((warm, warm * 0.55, -warm * 0.25)):
        q = np.round((arr[:, :, i] * vol + add) / 6.0) * 6.0
        out[:, :, i] = np.clip(q, 0, 255)
    out[:, :, 3] = alpha
    out[~solid] = 0
    return Image.fromarray(out.astype(np.uint8), "RGBA")


def process_sheet(name, cols, rows, strength=1.0):
    rel = f"assets/art/{name}.png"
    im = original(rel)
    cw, ch = im.width // cols, im.height // rows
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    for ry in range(rows):
        for cx in range(cols):
            cell = im.crop((cx * cw, ry * ch, (cx + 1) * cw, (ry + 1) * ch))
            out.alpha_composite(shade_cell(cell, strength), (cx * cw, ry * ch))
    assert out.getchannel("A").tobytes() == im.getchannel("A").tobytes(), name
    save_png(out, os.path.join(ART, name + ".png"))
    return rel


def process_portrait(name):
    import numpy as np
    rel = f"assets/art/{name}.png"
    im = original(rel)
    out = shade_cell(im, strength=0.85, folds=False)
    arr = np.asarray(out).astype(np.float32)
    lum = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
    yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]]
    dark = (arr[:, :, 3] > 0) & (lum < 78) & ((xx + yy) % 7 == 0)
    lite = (arr[:, :, 3] > 0) & (lum > 150) & ((xx - yy) % 11 == 0)
    for i, f in enumerate((0.72, 0.72, 0.78)):
        arr[:, :, i] = np.where(dark, arr[:, :, i] * f, arr[:, :, i])
    for i, f in enumerate((1.06, 1.05, 1.02)):
        arr[:, :, i] = np.where(lite, arr[:, :, i] * f, arr[:, :, i])
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
    assert out.getchannel("A").tobytes() == im.getchannel("A").tobytes(), name
    save_png(out, os.path.join(ART, name + ".png"))
    return rel


def process_env(name, crack_seed):
    import numpy as np
    rel = f"assets/art/{name}.png"
    im = original(rel)
    rgb = ImageEnhance.Contrast(im.convert("RGB")).enhance(1.14)
    rgb = ImageEnhance.Color(rgb).enhance(1.06)
    arr = np.asarray(rgb).astype(np.float32)
    alpha = np.asarray(im.getchannel("A")).astype(np.float32)
    h, w = alpha.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.int64)
    hv = (xx * 73856093 ^ yy * 19349663 ^ crack_seed * 83492791) & 0xFFFF
    lum = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
    crack = (alpha > 0) & (hv % 997 < 3) & (lum > 40)
    moss = (alpha > 0) & (yy > h * 0.72) & (hv % 613 < 5)
    wear = (alpha > 0) & (hv % 1297 < 2) & (lum > 90)
    for i, f in enumerate((0.55, 0.55, 0.62)):
        arr[:, :, i] = np.where(crack, arr[:, :, i] * f, arr[:, :, i])
    arr[:, :, 0] = np.where(moss, arr[:, :, 0] * 0.72, arr[:, :, 0])
    arr[:, :, 1] = np.where(moss, arr[:, :, 1] * 0.95 + 8, arr[:, :, 1])
    arr[:, :, 2] = np.where(moss, arr[:, :, 2] * 0.70, arr[:, :, 2])
    for i, f in enumerate((1.18, 1.14, 1.05)):
        arr[:, :, i] = np.where(wear, arr[:, :, i] * f, arr[:, :, i])
    out = np.dstack([np.clip(arr, 0, 255), alpha]).astype(np.uint8)
    save_png(Image.fromarray(out, "RGBA"), os.path.join(ART, name + ".png"))
    return rel


def main():
    done = []
    sheets = [f[:-4] for f in sorted(os.listdir(ART)) if f.endswith("_sheet.png")]
    for name in sheets:
        im = original(f"assets/art/{name}.png")
        rows = 7 if name.endswith("_explore_sheet") else 5
        done.append(process_sheet(name, 6, rows))
    portraits = [f[:-4] for f in sorted(os.listdir(ART))
                 if "_portrait" in f and f.endswith(".png")]
    for name in portraits:
        done.append(process_portrait(name))
    props = ["altar", "barrel", "bed", "bones", "chains", "crate",
             "jendela_jeruji", "lemari_arsip", "meja_sita", "rak_arsip",
             "sumur", "torch"]
    for i, name in enumerate(props):
        if os.path.exists(os.path.join(ART, name + ".png")):
            rel = f"assets/art/{name}.png"
            im = original(rel)
            out = shade_cell(im, strength=0.9)
            assert out.getchannel("A").tobytes() == im.getchannel("A").tobytes()
            save_png(out, os.path.join(ART, name + ".png"))
            done.append(rel)
    for i, name in enumerate(["floor_stone", "wall_stone"]):
        done.append(process_env(name, 117 + i))
    manifest = {}
    for rel in done:
        with open(os.path.join(ROOT, rel), "rb") as fh:
            manifest[rel] = hashlib.sha256(fh.read()).hexdigest()[:16]
    with open(os.path.join(ROOT, "qc", "v117-art-manifest.json"), "w") as fh:
        json.dump({"base": BASE, "files": manifest}, fh, indent=1, sort_keys=True)
    print(f"v117 art: {len(done)} berkas (sheet={len(sheets)} "
          f"portrait={len(portraits)} props+env={len(done)-len(sheets)-len(portraits)})")


if __name__ == "__main__":
    main()
