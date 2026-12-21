#!/usr/bin/env python3
"""v42 (siklus 9): sheet/portrait KHUSUS Pendengar Sel Dengar.

Audit v41: Pendengar memakai sheet+portrait tahanan2 — portrait berjanggut
tanpa penutup mata, padahal cerita: mata tertutup kain kotor, telinga
berdarah, duduk menghadap corong kuningan. Identitas baru (kartu skill):
- badan kurus bungkuk dalam (sh15/hip10, hs0.86, hunch12), mantel panjang
  abu-teal kusam #46524e (satu-satunya teal di roster NPC), aksen kuningan;
- penutup mata kain krem kotor melintang + simpul + dua ujung kain di sisi
  kiri layar, di SEMUA frame (idle/jalan/serangan/kena; mati rebah tetap);
- balutan telinga kanan anatomis (kanan layar) krem dengan bercak darah;
- janggut abu pendek, rambut abu acak, tangan terbelenggu (shackles).
Portrait bust 3 ekspresi: netral (kepala miring mendengar), waspada
(penutup mata ditarik rapat, mulut terbuka menahan napas, balutan darah
lebih besar), lelah (penutup mata melorot, bahu jatuh via grade dingin +
bayang bawah, mulut turun). Corong kuningan kecil di bahu kanan bawah.
Dimensi file sama keluarga NPC (sheet 864x1344, portrait 288x360).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import draw_v34 as V
from draw_v34 import ART, QC

CFG = dict(sh=15, hip=10, hs=0.86, head=(12, 14), hunch=12, coat=36,
           coat_c="#46524e", accent="#b08d3e", skin="#c2a077",
           hair="#8a8578", pants="#3a4038", gear="messy",
           weapon="shackles", beard=True, ragged=True)

CLOTH = (216, 201, 165, 255)
CLOTH_D = (150, 134, 104, 255)
CLOTH_L = (240, 230, 204, 255)
BLOOD = (140, 36, 36, 255)
BRASS = (176, 141, 62, 255)
BRASS_L = (216, 178, 92, 255)
INK = (18, 15, 20, 255)

def overlay_frame(img, cfg, pose, view):
    """Penutup mata + balutan telinga pada satu frame explore (144x192,
    skala 1.2 dari desain 120x160). Kepala dari skeleton pose yang sama."""
    j = V.skeleton(cfg, pose)
    hx, hy = j["head"]
    hw, hh = cfg["head"]
    s = 1.2
    d = ImageDraw.Draw(img, "RGBA")
    def P(x, y): return (x * s, y * s)
    if view == "side":
        # profil: penutup mata melintang dahi-mata, simpul di belakang
        d.polygon([P(hx - hw - 2, hy - 7), P(hx + hw + 1, hy - 5),
                   P(hx + hw + 1, hy + 2), P(hx - hw - 2, hy + 1)], fill=CLOTH)
        d.line([P(hx - hw - 2, hy + 1), P(hx + hw + 1, hy + 2)], fill=CLOTH_D, width=2)
        d.ellipse([P(hx - hw - 5, hy - 4), P(hx - hw + 1, hy + 3)], fill=CLOTH_D)
        d.polygon([P(hx - hw - 4, hy + 2), P(hx - hw - 1, hy + 2),
                   P(hx - hw - 3, hy + 14)], fill=CLOTH_D)
        # balutan telinga profil
        d.ellipse([P(hx - 3, hy + 1), P(hx + 5, hy + 10)], fill=CLOTH_L)
        d.ellipse([P(hx, hy + 4), P(hx + 4, hy + 8)], fill=BLOOD)
        return img
    # depan/belakang: pita kain miring tipis (kepala miring mendengar)
    tilt = 2.2
    d.polygon([P(hx - hw - 3, hy - 7 - tilt), P(hx + hw + 3, hy - 7 + tilt),
               P(hx + hw + 3, hy + 1 + tilt), P(hx - hw - 3, hy + 1 - tilt)],
              fill=CLOTH)
    d.polygon([P(hx - hw - 3, hy - 7 - tilt), P(hx - 2, hy - 7),
               P(hx - 2, hy + 1), P(hx - hw - 3, hy + 1 - tilt)], fill=CLOTH_L)
    d.line([P(hx - hw - 3, hy + 1 - tilt), P(hx + hw + 3, hy + 1 + tilt)],
           fill=CLOTH_D, width=2)
    # jahitan kain
    for i in range(4):
        x = hx - hw + 2 + i * 6
        d.line([P(x, hy - 5 + tilt * (i - 1.5) / 2), P(x + 3, hy - 5 + tilt * (i - 1.5) / 2)],
               fill=CLOTH_D, width=1)
    # simpul + dua ujung kain sisi kiri layar
    d.ellipse([P(hx - hw - 7, hy - 6 - tilt), P(hx - hw - 1, hy + 1 - tilt)], fill=CLOTH_D)
    d.polygon([P(hx - hw - 6, hy - tilt), P(hx - hw - 2, hy - tilt),
               P(hx - hw - 5, hy + 13)], fill=CLOTH)
    d.polygon([P(hx - hw - 3, hy - tilt), P(hx - hw, hy - tilt),
               P(hx - hw + 1, hy + 10)], fill=CLOTH_D)
    if view == "front":
        # balutan telinga kanan layar + darah
        d.ellipse([P(hx + hw - 2, hy + 1), P(hx + hw + 6, hy + 11)], fill=CLOTH_L)
        d.ellipse([P(hx + hw + 1, hy + 4), P(hx + hw + 5, hy + 9)], fill=BLOOD)
        d.line([P(hx + hw + 3, hy + 9), P(hx + hw + 3, hy + 14)], fill=BLOOD, width=2)
    return img

def build_sheet42():
    V.ACTORS["pendengar"] = CFG
    sheet, _mask, frames = V.build_sheet("pendengar", "explore")
    # overlay per frame dengan pose persis humanoid_frame
    rows = V.EXPLORE_ROWS
    out_frames = []
    idx = 0
    for row, count in rows:
        for i in range(6):
            fr = frames[idx].copy(); idx += 1
            if i >= count:
                out_frames.append(fr); continue
            if row == "idle":
                pose, view = V.pose_idle(i), "front"
            elif row == "walk_down":
                pose, view = V.pose_walk(i), "front"
            elif row == "walk_up":
                pose, view = V.pose_walk(i), "back"
            elif row == "walk_side":
                pose, view = V.pose_walk(i, True), "side"
            elif row == "attack":
                pose, view = V.pose_attack(i), "front"
            elif row == "hurt":
                pose, view = V.pose_hurt(i), "front"
            else:  # death
                if i >= 4:
                    # rebah: penutup mata tetap di kepala rebah (kiri bawah)
                    d = ImageDraw.Draw(fr, "RGBA")
                    d.polygon([(18, 150), (44, 142), (46, 152), (20, 160)], fill=CLOTH)
                    d.ellipse([(40, 146), (50, 156)], fill=CLOTH_L)
                    d.ellipse([(43, 149), (48, 154)], fill=BLOOD)
                    out_frames.append(fr); continue
                pose, view = V.pose_death(i), "front"
            out_frames.append(overlay_frame(fr, CFG, pose, view))
    sheet2 = Image.new("RGBA", sheet.size, (0, 0, 0, 0))
    for n, fr in enumerate(out_frames):
        sheet2.paste(fr, ((n % 6) * 144, (n // 6) * 192))
    return sheet2, out_frames

def portrait42(expr):
    V.ACTORS["pendengar"] = CFG
    V.PORTRAITS["pendengar"] = dict(cfg="pendengar", brow=0.6,
        mouth={"netral": -0.35, "waspada": -0.8, "lelah": -0.95}[expr], fw=24)
    img = V.draw_portrait("pendengar")
    d = ImageDraw.Draw(img, "RGBA")
    # wajah: cx=140, hy=140 (file 288x360), fw desain 32 -> 64px
    drop = {"netral": 0, "waspada": -4, "lelah": 10}[expr]
    tilt = {"netral": 7, "waspada": 3, "lelah": 12}[expr]
    # penutup mata kain besar melintang (menutup mata+alis sepenuhnya)
    d.polygon([(68, 112 - tilt + drop), (212, 112 + tilt + drop),
               (212, 150 + tilt + drop), (68, 150 - tilt + drop)], fill=CLOTH)
    d.polygon([(68, 112 - tilt + drop), (138, 112 + drop),
               (138, 150 + drop), (68, 150 - tilt + drop)], fill=CLOTH_L)
    d.line([(68, 150 - tilt + drop), (212, 150 + tilt + drop)], fill=CLOTH_D, width=5)
    d.line([(68, 112 - tilt + drop), (212, 112 + tilt + drop)], fill=CLOTH_D, width=3)
    for i in range(6):  # jahitan
        x = 84 + i * 22
        y = 124 + drop + tilt * (i - 2.5) / 3.0
        d.line([(x, y), (x + 11, y + tilt / 3.0)], fill=CLOTH_D, width=3)
    # simpul + ujung kain kiri
    d.ellipse([48, 116 - tilt + drop, 76, 148 - tilt + drop], fill=CLOTH_D)
    d.polygon([(54, 146 - tilt + drop), (70, 146 - tilt + drop), (58, 196)], fill=CLOTH)
    d.polygon([(66, 146 - tilt + drop), (78, 144 - tilt + drop), (80, 186)], fill=CLOTH_D)
    # balutan telinga kanan + darah (waspada lebih besar)
    bs = 1.25 if expr == "waspada" else 1.0
    d.ellipse([204, 146 + drop, 204 + 34 * bs, 146 + 44 * bs + drop], fill=CLOTH_L)
    d.ellipse([214, 158 + drop, 214 + 18 * bs, 158 + 24 * bs + drop], fill=BLOOD)
    d.line([(222, 182 + drop), (222, 202 + drop)], fill=BLOOD, width=5)
    if expr == "waspada":
        # mulut terbuka menahan napas + gigi
        d.ellipse([122, 196, 160, 216], fill=(60, 24, 24, 255))
        d.rectangle([126, 197, 156, 204], fill=(232, 221, 196, 255))
    if expr == "lelah":
        # grade dingin + bayang bawah (bahu jatuh terbaca); composite
        # agar alpha latar tidak tembus (ImageDraw RGBA mengganti alpha)
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).rectangle([0, 250, 288, 360], fill=(24, 28, 44, 70))
        img = Image.alpha_composite(img.convert("RGBA"), ov)
        d = ImageDraw.Draw(img, "RGBA")
        d.line([(118, 208), (164, 214)], fill=(70, 44, 40, 255), width=5)
    # corong kuningan kecil di bahu kanan bawah (alat dengarnya)
    d.polygon([(216, 300), (262, 278), (262, 330), (216, 316)], fill=BRASS)
    d.ellipse([248, 274, 276, 334], fill=BRASS_L)
    d.ellipse([256, 288, 272, 320], fill=(26, 18, 10, 255))
    d.line([(216, 308), (196, 322)], fill=BRASS, width=7)
    return img

def main():
    os.makedirs(os.path.join(QC, "v42-after"), exist_ok=True)
    sheet, frames = build_sheet42()
    sheet.save(os.path.join(ART, "pendengar_explore_sheet.png"))
    V.save_piskel("pendengar_explore", frames)
    print("sheet pendengar", sheet.size)
    imgs = []
    for expr, suffix in (("netral", ""), ("waspada", "_waspada"), ("lelah", "_lelah")):
        img = portrait42(expr)
        img.save(os.path.join(ART, f"pendengar_portrait{suffix}.png"))
        V.save_piskel(f"pendengar_portrait{suffix}", [img])
        imgs.append(img)
        print("portrait", expr, img.size)
    # rim amber v40 agar satu bahasa cahaya (alpha utuh)
    import draw_v40
    print("rim px", draw_v40.polish40(os.path.join(ART, "pendengar_explore_sheet.png")))
    # contact: idle/jalan/serangan + 3 portrait + siluet hitam
    out = Image.new("RGB", (6 * 160, 2 * 220), (26, 23, 33))
    d = ImageDraw.Draw(out)
    picks = [("idle", frames[0]), ("jalan", frames[6]), ("samping", frames[18]),
             ("serangan", frames[24]), ("kena", frames[30]), ("mati", frames[41])]
    for i, (label, fr) in enumerate(picks):
        t = fr.copy(); t.thumbnail((140, 190))
        out.paste(t, (i * 160 + 10, 24), t)
        d.text((i * 160 + 8, 6), "pendengar " + label, fill=(240, 220, 170))
    for i, img in enumerate(imgs):
        t = img.copy(); t.thumbnail((140, 190))
        out.paste(t, (i * 160 + 10, 244), t)
        d.text((i * 160 + 8, 226), ["netral", "waspada", "lelah"][i], fill=(240, 220, 170))
    # siluet hitam idle di latar krem (uji skill)
    import numpy as np
    a = np.asarray(frames[0])[:, :, 3] > 128
    sil = Image.fromarray(np.where(a[:, :, None],
        np.array([0, 0, 0, 255], np.uint8),
        np.array([216, 201, 165, 255], np.uint8)).astype(np.uint8), "RGBA")
    sil.thumbnail((140, 190))
    out.paste(sil, (3 * 160 + 10, 244))
    d.text((3 * 160 + 8, 226), "siluet idle", fill=(240, 220, 170))
    # pembanding tahanan2 lama
    old = Image.open(os.path.join(ART, "tahanan2_explore_sheet.png")).crop((0, 0, 144, 192))
    old.thumbnail((140, 190))
    out.paste(old, (4 * 160 + 10, 244), old)
    d.text((4 * 160 + 8, 226), "tahanan2 lama", fill=(240, 220, 170))
    oldp = Image.open(os.path.join(ART, "tahanan2_portrait.png"))
    oldp.thumbnail((140, 190))
    out.paste(oldp, (5 * 160 + 10, 244), oldp)
    d.text((5 * 160 + 8, 226), "portrait lama", fill=(240, 220, 170))
    out.save(os.path.join(QC, "v42-after", "pendengar-v42.png"))
    print("contact ok")

if __name__ == "__main__":
    main()
