#!/usr/bin/env python3
"""Penjara Tudor v31: sprite SOLID bervolume (feedback Klein: sprite
sekarang kayak stickman gepeng, tidak punya volume; harus kokoh, walau
potongan-potongan tetap terlihat solid: badan/bahu/dada/lengan/kaki
punya massa dan bidang terang/gelap).

Audit sumber sheet saat ini (v30):
- hero/guard/sipir: tools/draw_v16.py (humanoid, BODY sho/waist/arm)
- sela/prisoner/cultist/boss/wraith/sela_wraith/dog: draw_v17.py
- sipir_sumur/penakar (miniboss): draw_v22.py; elite x3: draw_v25.py
- portrait tinta: draw_v17/v19/v22/v25; mask limb: draw_v18/v22/v25
  (mask = ID warna per piksel opak sheet battle, anchor _limb_defs)
- dimensi: explore sel 72x96 (anjing 96x72) x2, 6 kolom x 7 baris;
  battle sel 120x160 (anjing 160x120) x2, 6x5; portrait 288x360.
  Pivot = bawah-tengah sel (telapak), frame-by-frame poses v14.

Metode v31 (proses sheet v30, BUKAN stretch horizontal seragam):
1. Tiap sel frame diturunkan ke resolusi gambar asli (setengah, NEAREST)
   supaya piksel tetap chunky, lalu tiap BARIS: setiap segmen opak
   (run) dilebarkan mengelilingi pusat segmennya sendiri. Segmen sempit
   (lengan/kaki/rantai) melebar proporsional paling banyak, segmen lebar
   (torso/jubah) lebih sedikit; pita bahu/dada dan kaki diperkuat, pita
   kepala diredam supaya kepala tidak membalon. Faktor per aktor:
   tokoh ramping (hero/tahanan/pemuja/Sela) paling banyak, yang sudah
   masif (boss/penakar/elite penjaga) paling sedikit, identitas siluet
   antar tokoh dipertahankan.
2. Pass kolom serupa (lebih lemah) memberi kedalaman dada pada pose
   samping, ketebalan lengan horizontal saat menyerang, dan kedalaman
   badan anjing; ekspansi ke bawah dilarang di pita kaki dan ke atas di
   puncak kepala -> pivot telapak + tinggi frame persis sama.
3. Bidang volume 3 nilai per segmen: bidang terang kiri (cahaya
   lentera, konsisten shading lama), bidang tengah asli, bidang gelap
   kanan; outline gelap 1px di tepi segmen, bidang atas terang
   (bahu/puncak), bidang bawah gelap (underside). Palet/identitas/
   aksesori tidak diganti, hanya dimassakan.
4. Mask battle di-warp dengan geometri IDENTIK (run dihitung dari alpha
   sheet, bukan mask) tanpa shading -> alpha mask == alpha sheet persis,
   warna ID utuh, target limb sejajar frame demi frame.
5. Portrait: bust sudah lebar, masalahnya bidang datar. Diberi massa
   bahu/dada tambahan di atas piksel latar saja (aksesori di sisi tidak
   tertutup), gradasi bidang terang-kiri -> gelap-kanan pada figur, dan
   bayang bawah. Portrait anjing: figur (non-latar) di-warp per segmen
   seperti sprite-nya.
6. Dimensi sheet/portrait/mask, jumlah frame, pivot: TIDAK berubah,
   scripts/main.gd tidak perlu disentuh. Proyek .piskel diperbarui
   mengikuti sheet baru.

PENTING: script ini memproses PNG yang ada. Menjalankannya dua kali
akan memassakan dua kali, jadi ada penjaga hash (qc/manifest-v31.json):
file yang hash-nya sudah sama dengan hasil v31 dilewati. Untuk mengulang
dari nol, kembalikan sheet/portrait/mask dari git (v30) dulu.
"""
import base64, hashlib, io, json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, "assets", "art")
MASK = os.path.join(ROOT, "assets", "mask")
PISKEL = os.path.join(ROOT, "assets", "piskel")
QC = os.path.join(ROOT, "qc")

# faktor massa per aktor: ramping dapat paling banyak, masif paling sedikit
ACTORS = {
    "hero": 1.15, "sela": 0.95, "guard": 0.85, "sipir": 1.0,
    "prisoner": 1.10, "cultist": 0.95, "boss": 0.72, "wraith": 0.80,
    "sela_wraith": 0.90, "dog": 1.10, "guard_elite": 0.80,
    "cultist_elite": 0.95, "dog_elite": 1.10, "sipir_sumur": 0.90,
    "penakar": 0.78,
}
DOGS = {"dog", "dog_elite"}
MASK_KINDS = ["guard", "cultist", "boss", "sipir", "wraith", "sela_wraith",
              "dog", "sipir_sumur", "penakar", "guard_elite",
              "cultist_elite", "dog_elite"]
PORTRAITS = list(ACTORS) + ["bram", "petugas", "tahanan2", "pemuja", "garam"]
ROW_FRAMES = {"explore": [4, 6, 6, 6, 6, 3, 6], "battle": [4, 6, 6, 3, 6]}  # v14 ROW_FRAMES


def _runs(line):
    """[(x0,x1)] segmen True pada array bool 1D."""
    d = np.diff(np.concatenate(([0], line.view(np.int8), [0])))
    starts = np.flatnonzero(d == 1)
    ends = np.flatnonzero(d == -1) - 1
    return list(zip(starts.tolist(), ends.tolist()))


def _expand(wdt, factor):
    """Ekspansi per sisi (px resolusi gambar) menurut lebar segmen:
    segmen sempit (lengan/kaki) melebar jauh lebih proporsional."""
    if wdt <= 3:
        k = 0.55
    elif wdt <= 7:
        k = 0.45
    elif wdt <= 13:
        k = 0.32
    elif wdt <= 24:
        k = 0.21
    elif wdt <= 40:
        k = 0.14
    else:
        k = 0.075
    return max(1, int(round(wdt * k * factor)))


def _band(y_frac, dog):
    """Penguat per pita tubuh (baris): bahu/dada + kaki kuat, kepala reda."""
    if dog:
        return 1.15 if y_frac > 0.55 else 1.0   # kaki anjing
    if y_frac < 0.18:
        return 0.55                              # kepala/topi
    if y_frac < 0.42:
        return 1.18                              # bahu/dada
    if y_frac < 0.70:
        return 1.0                               # pinggang/kelim
    return 1.12                                  # kaki


_SHADE_CACHE = {}
_IDX_CACHE = {}


def _shade_factors(nw):
    if nw not in _SHADE_CACHE:
        t = np.arange(nw) / max(1, nw - 1)
        f = np.ones(nw, np.float32)
        left = t < 0.22
        f[left] = 1.24 - 0.24 * (t[left] / 0.22)
        right = t > 0.66
        f[right] = 1.0 - 0.30 * ((t[right] - 0.66) / 0.34)
        f[0] *= 0.45
        f[-1] *= 0.45
        _SHADE_CACHE[nw] = f
    return _SHADE_CACHE[nw]


def _resample_idx(wdt, nw):
    key = (wdt, nw)
    if key not in _IDX_CACHE:
        _IDX_CACHE[key] = np.round(
            np.arange(nw) * (wdt - 1) / max(1, nw - 1)).astype(int)
    return _IDX_CACHE[key]


def _warp_rows(src, ref_alpha, factor, dog, shade):
    """Lebarkan tiap segmen opak per baris + bidang terang/gelap.
    src/ref_alpha: array HxWx4 / HxW. Geometri hanya dari ref_alpha,
    jadi mask bisa memakai geometri sheet persis."""
    h, w = ref_alpha.shape
    out = np.zeros_like(src)
    for y in range(h):
        band = _band(y / max(1, h - 1), dog)
        for x0, x1 in _runs(ref_alpha[y] > 128):
            wdt = x1 - x0 + 1
            e = _expand(wdt, factor * band)
            nx0, nx1 = max(0, x0 - e), min(w - 1, x1 + e)
            nw = nx1 - nx0 + 1
            idx = x0 + _resample_idx(wdt, nw)
            seg = src[y, idx].astype(np.float32)
            if shade:  # bidang terang kiri / tengah / gelap kanan + outline
                seg[:, :3] *= _shade_factors(nw)[:, None]
            out[y, nx0:nx1 + 1] = np.clip(seg, 0, 255).astype(np.uint8)
    return out


def _warp_cols(src, ref_alpha, factor):
    """Pass kolom (kedalaman): segmen vertikal dilebarkan ke atas/bawah
    lebih lemah; kaki tidak turun (pivot), puncak tidak naik."""
    h, w = ref_alpha.shape
    out = np.zeros_like(src)
    for x in range(w):
        for y0, y1 in _runs(ref_alpha[:, x] > 128):
            hgt = y1 - y0 + 1
            e = min(4, _expand(hgt, factor * 0.55))
            ny0 = y0 if y0 < h * 0.06 else max(0, y0 - e)
            ny1 = y1 if y1 > h * 0.90 else min(h - 1, y1 + e)
            nh = ny1 - ny0 + 1
            idx = y0 + _resample_idx(hgt, nh)
            out[ny0:ny1 + 1, x] = src[idx, x]
    return out


def _top_bottom_planes(arr):
    """Bidang atas terang (bahu/puncak kepala) + bidang bawah gelap."""
    a = arr[:, :, 3] > 128
    f = np.ones(a.shape, np.float32)
    above = np.zeros_like(a); above[1:] = a[:-1]
    below = np.zeros_like(a); below[:-1] = a[1:]
    f[a & ~above] *= 1.16
    f[a & ~below] *= 0.58
    out = arr.astype(np.float32)
    out[:, :, :3] *= f[:, :, None]
    return np.clip(out, 0, 255).astype(np.uint8)


def solidify_cell(cell, factor, dog, shade=True, ref=None):
    """Satu sel frame (resolusi gambar). ref=(alpha_awal, alpha_setelah_baris)
    untuk mask agar geometri identik dengan sheet-nya.
    Return (hasil, alpha_awal, alpha_setelah_baris)."""
    arr = np.asarray(cell).copy()
    alpha0 = ref[0] if ref else arr[:, :, 3].copy()
    step1 = _warp_rows(arr, alpha0, factor, dog, shade)
    alpha1 = ref[1] if ref else step1[:, :, 3].copy()
    step2 = _warp_cols(step1, alpha1, factor)
    if shade:
        step2 = _top_bottom_planes(step2)
    return Image.fromarray(step2, "RGBA"), alpha0, alpha1


def solidify_sheet(im, rows, factor, dog, shade=True, ref_sheet=None):
    """Sheet penuh: per sel turun setengah resolusi -> solid -> naik x2.
    Return (sheet_baru, refs_per_sel) untuk dipakai mask."""
    cw, ch = im.width // 6, im.height // rows
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    refs = []
    for r in range(rows):
        for c in range(6):
            box = (c * cw, r * ch, (c + 1) * cw, (r + 1) * ch)
            cell = im.crop(box).resize((cw // 2, ch // 2), Image.NEAREST)
            ref = None
            if ref_sheet is not None:
                ref = ref_sheet[(r, c)]
            solid, a0, a1 = solidify_cell(cell, factor, dog, shade, ref)
            refs.append(((r, c), (a0, a1)))
            out.alpha_composite(solid.resize((cw, ch), Image.NEAREST), (c * cw, r * ch))
    return out, dict(refs)


# ---------------- portrait ----------------
BG_PALETTE = [(86, 78, 68), (88, 80, 70), (80, 72, 62), (58, 52, 46),
              (56, 50, 44), (24, 20, 26)]


def _bg_mask(arr):
    """Piksel latar portrait tinta (panel arsir + gelap), bukan figur."""
    rgb = arr[:, :, :3].astype(np.int16)
    bg = np.zeros(rgb.shape[:2], bool)
    for col in BG_PALETTE:
        bg |= np.abs(rgb - np.array(col)).sum(axis=2) < 26
    return bg


def _sample_coat(arr, bg, x0, x1, y0, y1):
    """Warna mantel median di kotak sampel (piksel non-latar, non-hitam)."""
    box = arr[y0:y1, x0:x1, :3].reshape(-1, 3)
    keep = ~bg[y0:y1, x0:x1].reshape(-1)
    box = box[keep]
    box = box[box.sum(axis=1) > 90]
    if len(box) == 0:
        return (52, 46, 42)
    return tuple(int(v) for v in np.median(box, axis=0))


def solidify_portrait(name, im):
    arr = np.asarray(im.convert("RGBA")).copy()
    h, w = arr.shape[:2]
    bg = _bg_mask(arr)
    margin = 16
    inner = np.zeros((h, w), bool)
    inner[margin:h - margin, margin:w - margin] = True
    if name in DOGS:
        # figur anjing di-warp per segmen seperti sprite; latar utuh
        fig = arr.copy()
        fig[:, :, 3] = np.where(bg | ~inner, 0, 255).astype(np.uint8)
        solid, _, _ = solidify_cell(Image.fromarray(fig, "RGBA"), 0.85, True)
        sarr = np.asarray(solid)
        take = sarr[:, :, 3] > 128
        arr[take] = sarr[take]
        return Image.fromarray(arr, "RGBA")
    # massa bahu/dada: poligon bahu melebar, hanya menimpa piksel latar
    coat_l = _sample_coat(arr, bg, int(w * 0.14), int(w * 0.32),
                          int(h * 0.72), int(h * 0.97))
    coat_r = _sample_coat(arr, bg, int(w * 0.68), int(w * 0.86),
                          int(h * 0.72), int(h * 0.97))
    dark_r = tuple(max(18, int(c * 0.42)) for c in coat_r)  # bidang gelap kanan
    light_l = tuple(min(255, int(c * 0.98)) for c in coat_l)
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    d.polygon([(w * 0.21, h * 0.58), (w * 0.045, h * 0.975),
               (w * 0.31, h * 0.975), (w * 0.31, h * 0.64)], fill=light_l + (255,))
    d.polygon([(w * 0.79, h * 0.58), (w * 0.955, h * 0.975),
               (w * 0.69, h * 0.975), (w * 0.69, h * 0.64)], fill=dark_r + (255,))
    # bidang atas bahu (terang, kena lentera dari atas-kiri)
    d.polygon([(w * 0.21, h * 0.58), (w * 0.045, h * 0.975),
               (w * 0.10, h * 0.975), (w * 0.27, h * 0.60)],
              fill=tuple(min(255, int(c * 1.14)) for c in coat_l) + (255,))
    oarr = np.asarray(overlay)
    paint = (oarr[:, :, 3] > 128) & bg & inner
    arr[paint] = oarr[paint]
    bg = _bg_mask(arr) & ~paint
    # gradasi bidang figur: terang kiri -> tengah asli -> gelap kanan,
    # bayang bawah; latar & bingkai tidak disentuh
    xs = np.linspace(0, 1, w, dtype=np.float32)
    fx = np.where(xs < 0.5, 1.13 - 0.26 * xs, 1.0 - 0.44 * (xs - 0.5))
    fy = np.ones(h, np.float32)
    fy[int(h * 0.90):] = np.linspace(1.0, 0.88, h - int(h * 0.90))
    f = (fy[:, None] * fx[None, :]).astype(np.float32)
    fig = inner & ~bg
    out = arr.astype(np.float32)
    out[:, :, :3] = np.where(fig[:, :, None],
                             np.clip(out[:, :, :3] * f[:, :, None], 0, 255),
                             out[:, :, :3])
    return Image.fromarray(out.astype(np.uint8), "RGBA")


# ---------------- piskel / manifest / QC ----------------
def save_piskel(name, frames, fps=10):
    """Sama format draw_from_zero_v14.save_piskel (chunk frame sejajar)."""
    w, h = frames[0].size
    chunk = Image.new("RGBA", (w * len(frames), h), (0, 0, 0, 0))
    for i, fr in enumerate(frames):
        chunk.alpha_composite(fr, (i * w, 0))
    buf = io.BytesIO(); chunk.save(buf, "PNG")
    layer = {"name": "Layer 1", "opacity": 1, "frameCount": len(frames),
             "chunks": [{"layout": [[i] for i in range(len(frames))],
                         "base64PNG": "data:image/png;base64," +
                         base64.b64encode(buf.getvalue()).decode()}]}
    doc = {"modelVersion": 2, "piskel": {
        "name": name, "description": "Penjara Tudor v31 solid bervolume",
        "fps": fps, "height": h, "width": w, "layers": [json.dumps(layer)]}}
    with open(os.path.join(PISKEL, name + ".piskel"), "w") as fh:
        json.dump(doc, fh)


def sheet_frames(im, rows, kind):
    cw, ch = im.width // 6, im.height // rows
    frames = []
    for r in range(rows):
        for c in range(ROW_FRAMES[kind][r]):
            frames.append(im.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch)))
    return frames


def _sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def _fill(im, rows):
    """% piksel opak frame idle (baris0 kolom0)."""
    cw, ch = im.width // 6, im.height // rows
    a = np.asarray(im.crop((0, 0, cw, ch)))[:, :, 3]
    return round(100.0 * float((a > 128).mean()), 1)


def main():
    os.makedirs(QC, exist_ok=True)
    manifest_path = os.path.join(QC, "manifest-v31.json")
    old = {}
    if os.path.exists(manifest_path):
        old = json.load(open(manifest_path)).get("files", {})
    manifest = {"version": "v31", "method": "segmen-per-baris + bidang 3 nilai",
                "actors": {}, "files": {}}
    if os.path.exists(manifest_path):
        manifest["actors"] = json.load(open(manifest_path)).get("actors", {})
    contact_rows = []   # (label, before_img, after_img)
    skipped = 0

    def flush_manifest():
        with open(manifest_path, "w") as fh:
            json.dump(manifest, fh, indent=1)

    def already_done(path):
        rel = os.path.relpath(path, ROOT)
        return rel in old and old[rel].get("after") == _sha(path)

    for name, factor in ACTORS.items():
        dog = name in DOGS
        info = dict(manifest["actors"].get(name, {})); info["factor"] = factor
        battle_refs = None
        exp_before = exp_after = None
        for kind, rows in (("explore", 7), ("battle", 5)):
            path = os.path.join(ART, f"{name}_{kind}_sheet.png")
            rel = os.path.relpath(path, ROOT)
            before = Image.open(path).convert("RGBA")
            if already_done(path):
                skipped += 1
                manifest["files"][rel] = old[rel]
                # .piskel turunan selalu disinkronkan dari sheet saat ini
                save_piskel(f"{name}_{kind}", sheet_frames(before, rows, kind))
                info[kind] = {**info.get(kind, {}), "size": list(before.size),
                              "frames": sum(ROW_FRAMES[kind]),
                              "idle_fill_after": _fill(before, rows)}
                if kind == "battle":
                    # refs tetap dibutuhkan bila mask belum diproses
                    _, battle_refs = solidify_sheet(before, rows, factor, dog)
                print(name, kind, "sudah v31, dilewati")
                continue
            after, refs = solidify_sheet(before, rows, factor, dog)
            if kind == "explore":
                exp_before, exp_after = before, after
            assert after.size == before.size
            # pivot: dasar bbox tiap frame tidak berubah
            cw, ch = before.width // 6, before.height // rows
            for r in range(rows):
                for c in range(6):
                    box = (c * cw, r * ch, (c + 1) * cw, (r + 1) * ch)
                    bb0 = before.crop(box).split()[3].getbbox()
                    bb1 = after.crop(box).split()[3].getbbox()
                    assert bb0 and bb1 and bb0[3] == bb1[3], (name, kind, r, c, bb0, bb1)
            after.save(path, optimize=True)
            save_piskel(f"{name}_{kind}", sheet_frames(after, rows, kind))
            manifest["files"][rel] = {"before": _sha_bytes(before), "after": _sha(path)}
            flush_manifest()
            info[kind] = {"size": list(after.size), "frames": sum(ROW_FRAMES[kind]),
                          "idle_fill_before": _fill(before, rows),
                          "idle_fill_after": _fill(after, rows)}
            if kind == "battle":
                battle_refs = refs
                contact_rows.append((name, before, after, exp_before, exp_after))
            print(name, kind, after.size, "fill idle",
                  info[kind]["idle_fill_before"], "->", info[kind]["idle_fill_after"])
        # mask: geometri identik sheet battle, tanpa shading
        if name in MASK_KINDS:
            mpath = os.path.join(MASK, f"{name}_battle_mask.png")
            rel = os.path.relpath(mpath, ROOT)
            mbefore = Image.open(mpath).convert("RGBA")
            sheet_after = Image.open(os.path.join(ART, f"{name}_battle_sheet.png"))
            if already_done(mpath):
                skipped += 1
                manifest["files"][rel] = old[rel]
                print(name, "mask sudah v31, dilewati")
            else:
                mafter, _ = solidify_sheet(mbefore, 5, factor, dog,
                                           shade=False, ref_sheet=battle_refs)
                assert mafter.size == mbefore.size == sheet_after.size
                # bukti sejajar: alpha mask == alpha sheet, warna ID utuh
                # footprint opak identik (alpha sheet sela_wraith semi-
                # transparan 196-254, mask selalu 255; yang penting >128)
                assert ((np.asarray(mafter)[:, :, 3] > 128) ==
                        (np.asarray(sheet_after)[:, :, 3] > 128)).all(), name + " mask alpha"
                ids_before = {tuple(px) for px in
                              np.asarray(mbefore).reshape(-1, 4) if px[3] > 128}
                ids_after = {tuple(px) for px in
                             np.asarray(mafter).reshape(-1, 4) if px[3] > 128}
                assert ids_before == ids_after, name + " mask ID berubah"
                mafter.save(mpath, optimize=True)
                manifest["files"][rel] = {"before": _sha_bytes(mbefore),
                                          "after": _sha(mpath)}
                flush_manifest()
                cw, ch = mafter.width // 6, mafter.height // 5
                idle = np.asarray(mafter.crop((0, 0, cw, ch))).reshape(-1, 4)
                counts = {}
                for px in idle:
                    if px[3] > 128:
                        counts[int(px[0])] = counts.get(int(px[0]), 0) + 1
                info["mask_idle_id_px"] = counts
                assert all(v > 30 for v in counts.values()), (name, counts)
                print(name, "mask sejajar, ID idle px", counts)
        manifest["actors"][name] = info

    for name in PORTRAITS:
        path = os.path.join(ART, f"{name}_portrait.png")
        rel = os.path.relpath(path, ROOT)
        before = Image.open(path).convert("RGBA")
        if already_done(path):
            skipped += 1
            manifest["files"][rel] = old[rel]
            save_piskel(f"{name}_portrait", [before], 1)
            print(name, "portrait sudah v31, dilewati")
            continue
        after = solidify_portrait(name, before)
        assert after.size == before.size == (288, 360)
        after.save(path, optimize=True)
        save_piskel(f"{name}_portrait", [after], 1)
        manifest["files"][rel] = {"before": _sha_bytes(before), "after": _sha(path)}
        flush_manifest()
        print(name, "portrait", after.size)

    if contact_rows:
        _contact(contact_rows)
    with open(manifest_path, "w") as fh:
        json.dump(manifest, fh, indent=1)
    print("selesai; dilewati (sudah v31):", skipped,
          "| contact: qc/contact-v31-solid.png | manifest: qc/manifest-v31.json")


def _sha_bytes(im):
    buf = io.BytesIO(); im.save(buf, "PNG")
    return hashlib.sha256(buf.getvalue()).hexdigest()


def _contact(rows):
    """Contact sheet sebelum|sesudah: battle idle + attack, explore idle."""
    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
        small = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
    except OSError:
        font = small = ImageFont.load_default()
    cell_w, cell_h, label_w = 150, 205, 118
    W = label_w + cell_w * 6
    H = 34 + cell_h * len(rows)
    out = Image.new("RGBA", (W, H), (36, 33, 40, 255))
    d = ImageDraw.Draw(out)
    heads = ["battle idle SEBELUM", "battle idle v31", "attack SEBELUM",
             "attack v31", "explore SEBELUM", "explore v31"]
    for i, t in enumerate(heads):
        d.text((label_w + i * cell_w + 6, 8), t, fill=(227, 215, 187, 255), font=small)
    for ri, (name, before, after, exp_before, exp_after) in enumerate(rows):
        y = 34 + ri * cell_h
        d.text((8, y + cell_h // 2 - 10), name, fill=(255, 211, 138, 255), font=font)
        cw, ch = before.width // 6, before.height // 5
        picks = [(before, 0, 0), (after, 0, 0), (before, 1, 3), (after, 1, 3)]
        for i, (im, r, c) in enumerate(picks):
            fr = im.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch))
            fr.thumbnail((cell_w - 8, cell_h - 10), Image.NEAREST)
            out.alpha_composite(fr, (label_w + i * cell_w + 4, y + 5))
        for i, exp in enumerate((exp_before, exp_after)):
            if exp is None:
                continue
            ecw, ech = exp.width // 6, exp.height // 7
            fr = exp.crop((0, 0, ecw, ech))
            fr.thumbnail((cell_w - 8, cell_h - 10), Image.NEAREST)
            out.alpha_composite(fr, (label_w + (4 + i) * cell_w + 4, y + 5))
        d.line([(0, y + cell_h - 1), (W, y + cell_h - 1)], fill=(70, 64, 74, 255))
    out.save(os.path.join(QC, "contact-v31-solid.png"), optimize=True)
    print("contact", out.size)


if __name__ == "__main__":
    main()
