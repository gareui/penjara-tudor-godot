#!/usr/bin/env python3
"""Penjara Tudor v18 siklus 3: poles punggung boss / kerudung wraith /
jendela jeruji + mask ID limb per frame battle (target kiri-kanan khusus).

Mask: satu PNG per kind musuh, ukuran+pivot identik sheet battle. Tiap
piksel opak sprite diberi ID anggota tubuh terdekat dari anchor main.gd
(_limb_defs) dalam ruang sel; warna ID = indeks di manifest. Runtime
membaca piksel mask di titik ketuk (frame aktif) -> ID limb, fallback
anchor terdekat bila ketuk di ruang kosong dekat badan. Kiri/kanan
anatomis: tangan kanan musuh di sisi kiri layar (menghadap pemain).

Poles bersifat idempoten: punggung boss/kerudung hanya mengubah piksel
pucat yang masih ada; jendela digambar ulang deterministik.
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, "assets", "art")
MASK = os.path.join(ROOT, "assets", "mask")
QC = os.path.join(ROOT, "qc")
os.makedirs(MASK, exist_ok=True)

# Anchor disalin persis dari scripts/main.gd _limb_defs (fraksi w/h sprite,
# titik kaki 0,0; u=0.5+ax, v=1+ay dalam sel).
BASE = [("kepala", 0.0, -0.88), ("torso", 0.0, -0.54),
        ("tangan_kanan", -0.25, -0.44), ("tangan_kiri", 0.25, -0.44),
        ("kaki_kanan", -0.11, -0.15), ("kaki_kiri", 0.11, -0.15)]
DOG = [("kepala", -0.34, -0.62), ("rahang", -0.42, -0.52), ("torso", 0.02, -0.48),
       ("kaki_depan_kanan", -0.20, -0.20), ("kaki_depan_kiri", -0.10, -0.11),
       ("kaki_belakang_kanan", 0.22, -0.14), ("kaki_belakang_kiri", 0.32, -0.16),
       ("ekor_sengat", 0.34, -0.72)]
def _fix(base, fixes):
    return [(lid, fixes.get(lid, (ax, ay))[0], fixes.get(lid, (ax, ay))[1]) for lid, ax, ay in base]

LIMBS = {
    "guard": _fix(BASE + [("gelang_kunci", -0.26, -0.34)], {"gelang_kunci": (-0.23, -0.35)}),
    "cultist": _fix(BASE + [("lentera_lilin", 0.27, -0.40)],
                    {"tangan_kanan": (-0.19, -0.47), "tangan_kiri": (0.22, -0.52), "lentera_lilin": (0.20, -0.44)}),
    "boss": _fix([("kepala", -0.13, -0.87)] + BASE[1:] + [("topeng", 0.15, -0.90)],
                 {"kepala": (-0.11, -0.84), "topeng": (0.11, -0.84)}),
    "sipir": _fix(BASE + [("perisai", -0.28, -0.45), ("rantai_borgol", 0.27, -0.34)],
                  {"tangan_kanan": (-0.22, -0.44), "perisai": (-0.24, -0.45), "rantai_borgol": (0.18, -0.35)}),
    "wraith": _fix(BASE + [("sayap_kabut", -0.40, -0.72), ("panji", 0.30, -0.45)],
                   {"tangan_kiri": (0.21, -0.48), "sayap_kabut": (-0.34, -0.74)}),
    "sela_wraith": _fix([("kepala", -0.06, -0.85)] + BASE[1:] +
                        [("rantai", -0.19, -0.36), ("kerudung", 0.09, -0.86)],
                        {"tangan_kanan": (-0.19, -0.46), "tangan_kiri": (0.21, -0.42)}),
    "dog": DOG,
}

def id_color(i):
    # R = indeks terenkode (dibaca runtime), G/B variasi hue untuk QC overlay
    return ((i + 1) * 24, (i * 67 + 40) % 256, (i * 131 + 90) % 256, 255)

SPECIAL = {"gelang_kunci", "lentera_lilin", "topeng", "perisai", "rantai_borgol",
           "sayap_kabut", "panji", "rantai", "kerudung", "rahang", "ekor_sengat"}

# ---------- poles 1: punggung boss (explore baris jalan-atas) ----------
def polish_boss_back():
    path = os.path.join(ART, "boss_explore_sheet.png")
    im = Image.open(path).convert("RGBA")
    cw, ch = im.width // 6, im.height // 7
    px = im.load(); changed = 0
    for col in range(6):
        ox, oy = col * cw, 2 * ch  # baris 2 = jalan atas (punggung)
        # piksel topeng pucat di area kepala -> tudung/rambut gelap belakang
        pale = [(x, y) for y in range(oy, oy + int(ch * 0.36))
                for x in range(ox, ox + cw)
                if px[x, y][3] > 200 and px[x, y][0] > 175 and px[x, y][1] > 158 and px[x, y][2] > 120]
        if len(pale) < 40:
            continue
        xs = [p[0] for p in pale]; ys = [p[1] for p in pale]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        cx = (x0 + x1) / 2.0
        for x, y in pale:
            t = (x - x0) / max(1, x1 - x0)          # cahaya lentera dari kiri
            v = (y - y0) / max(1, y1 - y0)
            base = (74 - 34 * t, 62 - 28 * t, 84 - 34 * t)   # ungu-abu tudung
            if abs(x - cx) <= 1.2:
                base = (30, 26, 38)                  # belahan tengah punggung kepala
            if v > 0.82:
                base = tuple(c * 0.62 for c in base)  # bayang kerah
            if (x - x0) % 7 == 0 and v > 0.25:
                base = tuple(c * 0.78 for c in base)  # helai rambut/tudung
            px[x, y] = (int(base[0]), int(base[1]), int(base[2]), 255)
            changed += 1
        d = ImageDraw.Draw(im)
        # emblem berlian darah di punggung mantel + jahitan bahu
        ex, ey = ox + cw // 2, oy + int(ch * 0.44)
        d.polygon([(ex, ey - 9), (ex + 7, ey), (ex, ey + 9), (ex - 7, ey)], fill=(122, 34, 36, 255))
        d.polygon([(ex, ey - 4), (ex + 3, ey), (ex, ey + 4), (ex - 3, ey)], fill=(206, 129, 54, 255))
        d.line([(ox + int(cw * 0.30), oy + int(ch * 0.34)), (ox + int(cw * 0.70), oy + int(ch * 0.34))],
               fill=(24, 20, 30, 255), width=2)
    im.save(path)
    print("boss punggung: piksel topeng->tudung", changed)

# ---------- poles 2: kerudung wraith (Sela wraith + gema) ----------
def polish_hood(sheet, rows, pale_test, strength=1.0, top_frac=0.40):
    path = os.path.join(ART, sheet)
    im = Image.open(path).convert("RGBA")
    cw, ch = im.width // 6, im.height // rows
    px = im.load(); changed = 0
    for row in range(rows):
        for col in range(6):
            ox, oy = col * cw, row * ch
            pale = [(x, y) for y in range(oy, oy + int(ch * top_frac))
                    for x in range(ox, ox + cw)
                    if px[x, y][3] > 200 and pale_test(px[x, y])]
            if len(pale) < 60:
                continue
            xs = [p[0] for p in pale]; ys = [p[1] for p in pale]
            x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
            if x1 - x0 < cw * 0.12 or y1 - y0 < ch * 0.08:
                continue
            for x, y in pale:
                t = (x - x0) / max(1, x1 - x0)
                v = (y - y0) / max(1, y1 - y0)
                r, g, b, a = px[x, y]
                f = 1.0
                if t < 0.20 or t > 0.80:
                    f = 1.0 - 0.48 * strength       # sisi kerudung tenggelam
                elif t < 0.32 or t > 0.68:
                    f = 1.0 - 0.26 * strength
                if v < 0.14:
                    f *= 1.0 - 0.30 * strength       # bayang bawah tudung
                if v > 0.86 and (x - x0) % 9 < 4:
                    f *= 1.0 - 0.45 * strength       # ujung kerudung robek berumbai
                if (x - x0) % 11 == 0 and 0.2 < v < 0.9:
                    f *= 1.0 - 0.18 * strength       # lipatan kain vertikal
                px[x, y] = (int(r * f), int(g * f), int(b * min(1.0, f * 1.04)), a)
                changed += 1
    im.save(path)
    print(sheet, "kerudung dipoles piksel", changed)

# ---------- poles 3: jendela jeruji malam ----------
def polish_window():
    im = Image.new("RGBA", (96, 96), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # kusen batu
    d.rectangle([4, 2, 92, 88], fill=(52, 48, 44, 255))
    d.rectangle([4, 2, 92, 8], fill=(74, 68, 60, 255))
    d.rectangle([4, 2, 10, 88], fill=(66, 60, 54, 255))
    d.rectangle([86, 2, 92, 88], fill=(38, 35, 33, 255))
    for i in range(7):  # retak batu kusen
        x = 8 + i * 13
        d.line([(x, 84), (x + 3, 88)], fill=(30, 28, 26, 255), width=1)
    # kaca malam: gradasi biru-abu, cahaya bulan kiri atas
    for y in range(10, 84):
        t = (y - 10) / 74.0
        col = (int(58 - 26 * t), int(66 - 26 * t), int(84 - 30 * t), 255)
        d.line([(14, y), (82, y)], fill=col)
    d.ellipse([18, 12, 44, 38], fill=(196, 198, 186, 255))       # bulan pucat
    d.ellipse([26, 10, 48, 36], fill=(52, 60, 78, 255))          # gerhana sebagian
    for sx, sy in [(58, 18), (70, 28), (52, 34), (76, 14)]:      # bintang redup
        d.point((sx, sy), fill=(210, 212, 200, 255))
    # siluet atap jauh di bawah
    d.polygon([(14, 84), (14, 68), (34, 60), (52, 68), (66, 62), (82, 70), (82, 84)],
              fill=(22, 24, 32, 255))
    # jeruji besi vertikal + palang, karat di kaki jeruji
    for bx in (24, 40, 56, 72):
        d.rectangle([bx, 8, bx + 5, 86], fill=(18, 18, 22, 255))
        d.line([(bx + 1, 10), (bx + 1, 84)], fill=(74, 74, 82, 255), width=1)
        d.rectangle([bx, 76, bx + 5, 86], fill=(96, 58, 38, 255))
        d.ellipse([bx - 1, 44, bx + 6, 52], fill=(30, 30, 36, 255))  # cincin jeruji
    d.rectangle([12, 42, 84, 48], fill=(16, 16, 20, 255))
    d.line([(12, 43), (84, 43)], fill=(70, 70, 78, 255), width=1)
    # ambang bawah + tetesan lembap
    d.rectangle([0, 86, 96, 94], fill=(62, 57, 50, 255))
    d.rectangle([0, 86, 96, 89], fill=(88, 81, 70, 255))
    for dx in (20, 46, 68):
        d.line([(dx, 90), (dx, 95)], fill=(36, 40, 48, 255), width=2)
    im.save(os.path.join(ART, "jendela_jeruji.png"))
    print("jendela jeruji digambar ulang (malam, bulan gerhana, karat)")

# ---------- mask ID limb per frame ----------
def make_masks():
    manifest = {"version": 18, "note": "ID warna per indeks; anchor dari main.gd _limb_defs; "
                "tangan/kaki kanan musuh di kiri layar", "kinds": {}}
    report = []
    for kind, limbs in LIMBS.items():
        sheet = Image.open(os.path.join(ART, kind + "_battle_sheet.png")).convert("RGBA")
        cw, ch = sheet.width // 6, sheet.height // 5
        mask = Image.new("RGBA", sheet.size, (0, 0, 0, 0))
        sp, mp = sheet.load(), mask.load()
        anchors = [(lid, (0.5 + ax) * cw, (1.0 + ay) * ch) for lid, ax, ay in limbs]
        counts = {lid: 0 for lid, _, _ in limbs}
        for row in range(5):
            for col in range(6):
                ox, oy = col * cw, row * ch
                for y in range(ch):
                    for x in range(cw):
                        if sp[ox + x, oy + y][3] < 128:
                            continue
                        best, bd = 0, 1e18
                        for i, (lid, axp, ayp) in enumerate(anchors):
                            # bobot x lebih besar: pisahkan kiri/kanan tegas
                            dist = ((x - axp) * 1.35) ** 2 + (y - ayp) ** 2
                            if lid in SPECIAL and dist < (ch * 0.20) ** 2:
                                dist *= 0.45  # bagian khusus kecil tetap bisa diketuk, tanpa mencuri lengan
                            if dist < bd:
                                bd, best = dist, i
                        mp[ox + x, oy + y] = id_color(best)
                        if row == 0 and col == 0:
                            counts[limbs[best][0]] += 1
        mask.save(os.path.join(MASK, kind + "_battle_mask.png"))
        manifest["kinds"][kind] = {
            "sheet": kind + "_battle_sheet.png", "mask": kind + "_battle_mask.png",
            "cell": [cw, ch], "rows": ["idle", "attack", "skill", "hurt", "death"],
            "limbs": [{"id": lid, "index": i, "color": list(id_color(i)[:3]),
                       "anchor": [ax, ay], "idle_px": counts[lid]}
                      for i, (lid, ax, ay) in enumerate(limbs)]}
        # QC kiri-kanan dari centroid mask frame idle
        cent = {}
        for i, (lid, _, _) in enumerate(limbs):
            pts = [(x, y) for y in range(ch) for x in range(cw)
                   if mp[x, y][:3] == id_color(i)[:3]]
            if pts:
                cent[lid] = (sum(p[0] for p in pts) / len(pts),
                             sum(p[1] for p in pts) / len(pts), len(pts))
        checks = []
        if "tangan_kanan" in cent and "tangan_kiri" in cent:
            checks.append(("tangan_kanan kiri layar", cent["tangan_kanan"][0] < cent["tangan_kiri"][0]))
            checks.append(("kaki_kanan kiri layar", cent["kaki_kanan"][0] < cent["kaki_kiri"][0]))
        if kind == "dog":
            checks.append(("rahang kiri ekor", cent["rahang"][0] < cent["ekor_sengat"][0]))
        for lid, _, _ in limbs:
            checks.append((lid + " punya piksel", counts[lid] > 30))
        ok = all(c for _, c in checks)
        report.append((kind, ok, counts, [n for n, c in checks if not c]))
        print(kind, "mask OK" if ok else "mask GAGAL " + str([n for n, c in checks if not c]), counts)
    with open(os.path.join(QC, "manifest-v18.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    return report

def overlay_qc():
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
        small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 17)
    except Exception:
        font = small = ImageFont.load_default()
    kinds = list(LIMBS.keys())
    cell_w, cell_h = 300, 430
    sheet = Image.new("RGBA", (cell_w * 4, cell_h * 2), (24, 22, 26, 255))
    d = ImageDraw.Draw(sheet)
    for i, kind in enumerate(kinds):
        spr = Image.open(os.path.join(ART, kind + "_battle_sheet.png")).convert("RGBA")
        msk = Image.open(os.path.join(MASK, kind + "_battle_mask.png")).convert("RGBA")
        cw, ch = spr.width // 6, spr.height // 5
        frame = spr.crop((0, 0, cw, ch)); mframe = msk.crop((0, 0, cw, ch))
        mframe.putalpha(mframe.split()[3].point(lambda a: int(a * 0.55)))
        comp = Image.new("RGBA", (cw, ch), (40, 37, 40, 255))
        comp.alpha_composite(frame); comp.alpha_composite(mframe)
        comp.thumbnail((cell_w - 20, cell_h - 90))
        x0, y0 = (i % 4) * cell_w, (i // 4) * cell_h
        sheet.alpha_composite(comp, (x0 + (cell_w - comp.width) // 2, y0 + 36))
        d.text((x0 + 14, y0 + 8), kind, fill=(232, 217, 187, 255), font=font)
        legend = " ".join("%d:%s" % (j + 1, lid) for j, (lid, _, _) in enumerate(LIMBS[kind]))
        # legenda dua baris kecil
        words, lines, cur = legend.split(), [], ""
        for w in words:
            if len(cur) + len(w) > 34:
                lines.append(cur); cur = w
            else:
                cur = (cur + " " + w).strip()
        lines.append(cur)
        for li, ln in enumerate(lines[:3]):
            d.text((x0 + 12, y0 + cell_h - 62 + li * 20), ln, fill=(190, 182, 166, 255), font=small)
    sheet.save(os.path.join(QC, "mask-overlay-v18.png"))
    # strip semua frame guard+boss+dog (mask per frame terbukti berubah)
    rows_out = []
    for kind in ("guard", "boss", "dog"):
        msk = Image.open(os.path.join(MASK, kind + "_battle_mask.png")).convert("RGBA")
        msk.thumbnail((900, 1000))
        rows_out.append((kind, msk))
    W = max(m.width for _, m in rows_out) + 130
    H = sum(m.height + 8 for _, m in rows_out)
    strip = Image.new("RGBA", (W, H), (24, 22, 26, 255))
    d = ImageDraw.Draw(strip); y = 0
    for kind, m in rows_out:
        d.text((10, y + 10), kind, fill=(232, 217, 187, 255), font=font)
        strip.alpha_composite(m, (125, y)); y += m.height + 8
    strip.save(os.path.join(QC, "mask-frames-v18.png"))
    print("overlay QC: qc/mask-overlay-v18.png + qc/mask-frames-v18.png")

if __name__ == "__main__":
    import sys
    if "--mask-only" in sys.argv:
        rep = make_masks(); overlay_qc()
        assert all(ok for _, ok, _, _ in rep), "mask QC gagal"
        print("mask saja selesai"); raise SystemExit
    polish_boss_back()
    # Sela wraith: wajah/kerudung pucat abu (saturasi rendah, terang)
    pale_grey = lambda c: c[0] > 120 and abs(c[0] - c[2]) < 42 and c[2] >= c[0] - 10
    polish_hood("sela_wraith_battle_sheet.png", 5, pale_grey, 1.0)
    polish_hood("sela_wraith_explore_sheet.png", 7, pale_grey, 1.0)
    # Gema: tudung biru-abu terang, poles lebih lembut
    pale_blue = lambda c: c[2] > 130 and c[2] > c[0] + 18
    polish_hood("wraith_battle_sheet.png", 5, pale_blue, 0.65, 0.30)
    polish_hood("wraith_explore_sheet.png", 7, pale_blue, 0.65, 0.30)
    polish_window()
    rep = make_masks()
    overlay_qc()
    assert all(ok for _, ok, _, _ in rep), "mask QC gagal"
    print("draw_v18 selesai")
