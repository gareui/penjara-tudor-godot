#!/usr/bin/env python3
"""Penjara Tudor v25 siklus 10: sheet/portrait/mask KHUSUS 3 elite labirin
(v24 elite hanya tint oranye di atas sheet guard/dog/cultist) + portrait
NPC quest Pengikis Garam.

Kartu identitas (skill penjara-tudor-pixel-art):
- guard_elite Penjaga Elite Labirin: tegak disiplin (penjaga biasa
  bungkuk berperut), bahu sangat lebar, kaki panjang tumpuan rapat,
  kepala tinggi. Pauldron besi bahu kiri layar, crest merah helm,
  gelang kunci BESAR + kunci gantung (bagian khusus terbaca), selempang
  merah kusam, segel amber dada. Siluet: tiang tegak berbahu segitiga.
- cultist_elite Pemuja Elite Bawah: lebih jangkung-kurus dari pemuja
  biasa, pinggang hilang, kelim jubah sangat lebar, tudung runcing
  tinggi, emblem matahari tulang, lentera lilin sangkar besar di tangan
  kiri anatomis (bagian khusus; lilin fisik, bukan api Seq.7).
- dog_elite Anjing Elite Jeruji: anjing kurus + plat armor punggung
  bergerigi, kalung duri besi, pelat rahang bawah besi, ujung ekor
  sengat amber. Siluet: massa horizontal berpelat.
Beda >=3 unsur tubuh vs versi biasa: lebar bahu, rasio dada-pinggul,
posisi kepala, tekukan punggung, jarak kaki, ruang siku.
Dimensi/pivot sheet sama persis roster (explore 72x96 / anjing 96x72,
battle 120x160 / 160x120 sel x2, portrait 288x360) -> animasi/save aman.
"""
import importlib.util, json, math, os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "tools", fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
v17 = _load("v17", "draw_v17.py")
v16, v14 = v17.v16, v17.v14
Pen, C, shade = v14.Pen, v14.C, v14.shade
INK, BONE, BONE_D, AMBER, AMBER_L = v14.INK, v14.BONE, v14.BONE_D, v14.AMBER, v14.AMBER_L
BLOOD, BLOOD_L, MOSS, IRON, IRON_D = v14.BLOOD, v14.BLOOD_L, v14.MOSS, v14.IRON, v14.IRON_D
ART, QC = v14.ART, os.path.join(ROOT, "qc")
MASK = os.path.join(ROOT, "assets", "mask")

v16.ID.update({
 "guard_elite": dict(coat=(52, 56, 68), vest=(32, 34, 44), trim=BLOOD, accent=AMBER,
                     hair=IRON_D, pants=(36, 38, 46), skin=(172, 126, 92),
                     gear="club", clen=0.72, bulk=1.14),
 "cultist_elite": dict(coat=(78, 26, 32), vest=(40, 16, 20), trim=BONE_D, accent=AMBER_L,
                       hair=(36, 14, 16), pants=(30, 18, 22), skin=(218, 198, 172),
                       gear="candle", clen=0.86, bulk=0.94),
})
v16.BODY.update({
 # tegak: hunch 0.2 (biasa 1.8), belly 1 (5), leg 38 (33), sho 1.62,
 # stance rapat 1.25 (1.55), kepala tinggi neck 0.6
 "guard_elite": dict(sho=1.62, waist=1.02, hem=0.98, leg=38, torso=34, head_w=0.98,
                     head_h=1.02, stance=1.25, arm=1.38, hunch=0.2, belly=1.0,
                     neck=0.6, sho_drop=0.0),
 # jangkung: leg 45 torso 40 (biasa 41/38), sho 0.70, waist 0.50,
 # hem 1.30, hunch 1.2 (2.6), kepala sempit tinggi
 "cultist_elite": dict(sho=0.70, waist=0.50, hem=1.30, leg=45, torso=40, head_w=0.76,
                       head_h=1.22, stance=0.62, arm=0.86, hunch=1.2, belly=0.0,
                       neck=0.2, sho_drop=1.6),
})

def _head_geom(name, w, h, pose, dirn):
    bd = v16.BODY[name]; s = h / 96.0
    cx = w / 2 + pose.get("lean", 0) * 5 * s
    ground = h - 2.5 * s; crouch = pose.get("crouch", 0) * 9 * s
    hip_y = ground - bd["leg"] * s + crouch
    sho_y = hip_y - bd["torso"] * s
    head_h = 13.5 * s * bd["head_h"]; head_w = 10.5 * s * bd["head_w"]
    head_top = sho_y - head_h - 2.5 * s + bd["neck"] * s + pose.get("breathe", 0) * 1.0 * s
    side = dirn in ("left", "right"); f = 1 if dirn != "left" else -1
    hx = cx + (f * (1.6 + bd["hunch"] * 1.6) * s if side else bd["hunch"] * 0.7 * s)
    hy = head_top + bd["hunch"] * 0.8 * s
    return s, cx, sho_y, hip_y, hx, hy, head_w, head_h, side, f

def humanoid25(name, w, h, pose, dirn="down", detail=1, body_override=None):
    im = v16.humanoid(name, w, h, pose, dirn, detail, body_override)
    if pose.get("dead", 0) > 0:
        return im
    d = ImageDraw.Draw(im)
    s, cx, sho_y, hip_y, hx, hy, hw, hh, side, f = _head_geom(name, w, h, pose, dirn)
    bd = v16.BODY[name]; bulk = v16.ID[name]["bulk"]
    tw = 10.6 * s * bulk * bd["sho"] * (0.62 if side else 1.0)
    if name == "guard_elite":
        # helm visor + crest merah tegak (penjaga biasa crest tipis)
        x0, x1 = hx - hw * 0.58, hx + hw * 0.58
        d.polygon([(x0, hy + hh * 0.62), (x1, hy + hh * 0.62),
                   (hx + hw * 0.30, hy - 3.4 * s), (hx - hw * 0.30, hy - 3.4 * s)],
                  fill=(92, 96, 106, 255), outline=INK)
        d.polygon([(x0, hy + hh * 0.62), (hx - 1.2 * s, hy + hh * 0.62),
                   (hx - hw * 0.30, hy - 3.4 * s)], fill=(126, 130, 140, 255))
        for i in range(5):  # crest merah bergerigi
            bx = hx - 4.4 * s + i * 2.2 * s
            d.polygon([(bx, hy - 3.0 * s), (bx + 2.0 * s, hy - 3.0 * s),
                       (bx + 1.0 * s, hy - (7.6 - abs(i - 2) * 1.1) * s)], fill=BLOOD, outline=INK)
        if dirn != "up":  # celah visor
            d.rectangle([hx - hw * 0.42, hy + hh * 0.40, hx + hw * 0.42,
                         hy + hh * 0.40 + 2.2 * s], fill=(10, 11, 13, 255))
        if not side:
            # pauldron besi besar bahu kiri layar + paku amber
            px, py = cx - tw * 0.98, sho_y + 1.0 * s
            d.polygon([(px - 3.4 * s, py + 8.6 * s), (px - 1.0 * s, py - 2.6 * s),
                       (px + 8.6 * s, py - 1.2 * s), (px + 9.6 * s, py + 7.6 * s)],
                      fill=(104, 108, 118, 255), outline=INK)
            d.polygon([(px - 1.0 * s, py - 2.6 * s), (px + 4.0 * s, py - 2.0 * s),
                       (px + 4.4 * s, py + 7.8 * s), (px - 3.4 * s, py + 8.6 * s)],
                      fill=(140, 144, 154, 255))
            for i in range(3):
                d.ellipse([px + (0.6 + i * 3.2) * s, py + 4.6 * s,
                           px + (2.4 + i * 3.2) * s, py + 6.4 * s], fill=AMBER)
            # selempang merah kusam diagonal + segel amber dada
            d.polygon([(cx - tw * 0.72, sho_y + 4.0 * s), (cx - tw * 0.30, sho_y + 3.0 * s),
                       (cx + tw * 0.66, hip_y - 2.0 * s), (cx + tw * 0.30, hip_y - 1.0 * s)],
                      fill=(110, 40, 42, 255), outline=INK)
            d.polygon([(cx + 1.0 * s, sho_y + 10.0 * s), (cx + 4.2 * s, sho_y + 13.2 * s),
                       (cx + 1.0 * s, sho_y + 16.4 * s), (cx - 2.2 * s, sho_y + 13.2 * s)],
                      fill=AMBER, outline=INK)
            # gelang kunci BESAR di pergelangan kiri layar + 3 kunci gantung
            gx, gy = cx - tw * 1.02, hip_y - 6.0 * s
            d.ellipse([gx - 5.2 * s, gy - 5.2 * s, gx + 5.2 * s, gy + 5.2 * s],
                      outline=AMBER, width=max(2, int(2.2 * s)))
            d.ellipse([gx - 5.2 * s, gy - 5.2 * s, gx + 5.2 * s, gy + 5.2 * s],
                      outline=INK, width=1)
            for i, ox in enumerate((-3.4, 0.0, 3.4)):
                kx = gx + ox * s; ky = gy + 5.0 * s
                d.line([(kx, ky), (kx, ky + 6.4 * s)], fill=IRON, width=max(1, int(1.8 * s)))
                d.rectangle([kx, ky + 4.4 * s, kx + 2.6 * s, ky + 6.4 * s], fill=IRON)
    elif name == "cultist_elite":
        # tudung runcing tinggi + pita tulang (pemuja biasa tudung rendah)
        d.polygon([(hx - hw * 0.72, hy + hh + 4.0 * s), (hx - hw * 0.60, hy - 2.0 * s),
                   (hx + 1.6 * s, hy - 11.5 * s), (hx + hw * 0.62, hy - 2.0 * s),
                   (hx + hw * 0.72, hy + hh + 4.0 * s),
                   (hx + hw * 0.40, hy + hh * 0.30), (hx - hw * 0.40, hy + hh * 0.30)],
                  fill=(52, 18, 22, 255), outline=INK)
        d.polygon([(hx - hw * 0.72, hy + hh + 4.0 * s), (hx - hw * 0.60, hy - 2.0 * s),
                   (hx - hw * 0.10, hy - 6.0 * s), (hx - hw * 0.40, hy + hh * 0.30)],
                  fill=(88, 32, 36, 255))
        d.line([(hx - hw * 0.58, hy + 1.6 * s), (hx + hw * 0.58, hy + 1.6 * s)],
               fill=BONE_D, width=max(1, int(1.6 * s)))
        if not side:
            # emblem matahari tulang dada + tali simpul merah
            ex, ey = cx, sho_y + 11.0 * s
            for i in range(8):
                a = i * math.pi / 4
                d.line([(ex + math.cos(a) * 3.4 * s, ey + math.sin(a) * 3.4 * s),
                        (ex + math.cos(a) * 6.0 * s, ey + math.sin(a) * 6.0 * s)],
                       fill=BONE, width=max(1, int(1.5 * s)))
            d.ellipse([ex - 3.2 * s, ey - 3.2 * s, ex + 3.2 * s, ey + 3.2 * s],
                      fill=BONE_D, outline=INK)
            d.ellipse([ex - 1.4 * s, ey - 1.4 * s, ex + 1.4 * s, ey + 1.4 * s], fill=BLOOD)
            # lentera lilin sangkar besar tangan kanan layar (bagian khusus)
            lx, ly = cx + tw * 1.06, hip_y - 12.0 * s
            d.line([(lx, ly - 9.0 * s), (lx, ly - 4.6 * s)], fill=IRON, width=max(1, int(1.6 * s)))
            d.rectangle([lx - 5.4 * s, ly - 4.6 * s, lx + 5.4 * s, ly + 7.6 * s],
                        fill=(30, 24, 20, 255), outline=INK)
            for ox in (-5.4, -1.8, 1.8, 5.4):
                d.line([(lx + ox * s, ly - 4.6 * s), (lx + ox * s, ly + 7.6 * s)],
                       fill=IRON, width=max(1, int(1.3 * s)))
            d.rectangle([lx - 2.2 * s, ly + 1.6 * s, lx + 2.2 * s, ly + 7.2 * s], fill=BONE)
            d.ellipse([lx - 1.7 * s, ly - 3.4 * s, lx + 1.7 * s, ly + 1.8 * s],
                      fill=(255, 196, 96, 255))  # nyala lilin fisik kecil
    return im

def dog_elite(w, h, pose, dirn="side"):
    im = v17.dog17(w, h, pose, dirn)
    if pose.get("dead", 0) > 0:
        return im
    d = ImageDraw.Draw(im); s = h / 86.0
    ground = h - 2.5 * s; crouch = pose.get("crouch", 0) * 6 * s
    body_y = ground - 37 * s + crouch; cx = w / 2 + 5 * s
    # plat armor punggung 3 segmen bergerigi + paku
    for i, ox in enumerate((-22, -6, 10)):
        x = cx + ox * s; y = body_y - 13.5 * s
        d.polygon([(x, y + 7 * s), (x + 3 * s, y - 2 * s), (x + 8 * s, y - 6.5 * s),
                   (x + 13 * s, y - 2 * s), (x + 15 * s, y + 7 * s)],
                  fill=(96, 100, 108, 255) if i % 2 else (74, 78, 88, 255), outline=INK)
        d.polygon([(x + 3 * s, y - 2 * s), (x + 8 * s, y - 6.5 * s),
                   (x + 8 * s, y + 7 * s), (x, y + 7 * s)], fill=(128, 132, 140, 255))
        for px in (3.5, 11.0):
            d.ellipse([x + px * s, y + 2.6 * s, x + (px + 2.2) * s, y + 4.8 * s], fill=AMBER)
    # kalung duri besi di leher
    nx, ny = cx - 31 * s, body_y - 4 * s
    for i in range(5):
        yy = ny - 8 * s + i * 4.4 * s
        d.polygon([(nx, yy), (nx + 4.6 * s, yy + 2.0 * s), (nx - 3.4 * s, yy + 2.2 * s)],
                  fill=IRON, outline=INK)
    d.line([(nx + 2 * s, ny - 9 * s), (nx + 5 * s, ny + 12 * s)], fill=BLOOD,
           width=max(2, int(2.6 * s)))
    # pelat rahang bawah besi (rahang = bagian khusus, terbaca)
    hx, hy = cx - 40 * s, body_y - 10 * s + pose.get("lean", 0) * 4 * s
    open_j = pose.get("jaw", 0.25); jy = hy + 3.6 * s + open_j * 7.6 * s
    d.polygon([(hx + 9 * s, jy + 1.2 * s), (hx - 13 * s, jy + 2.2 * s),
               (hx - 10 * s, jy + 5.6 * s), (hx + 7 * s, jy + 5.6 * s)],
              fill=(104, 108, 116, 255), outline=INK)
    for i in range(4):
        d.ellipse([hx + (-9 + i * 5.4) * s, jy + 2.8 * s,
                   hx + (-7 + i * 5.4) * s, jy + 4.8 * s], fill=AMBER)
    return im

# ---------- portrait tinta elite + Pengikis Garam ----------
v17.INK_CFG.update({
 "guard_elite": dict(skin=(172, 126, 92), coat=(44, 48, 60), panel=(110, 40, 42),
                     gear="elitehelm", brow=3, mouth=-1, gaze=-2, jaw=1.0),
 "cultist_elite": dict(skin=(218, 198, 172), coat=(66, 22, 28), panel=(40, 16, 20),
                       gear="tallhood", brow=2, mouth=-2, gaze=0, jaw=0.74, accent="sun"),
 "garam": dict(skin=(186, 142, 104), coat=(66, 72, 52), panel=(92, 84, 62),
               gear="beard", brow=2, mouth=0, gaze=3, jaw=0.94),
})
def ink_portrait25(name):
    if name == "dog_elite":
        # bust anjing elite utuh di latar tinta (plat/kalung/rahang besi)
        im = Image.new("RGBA", (192, 224), (24, 20, 26, 255)); d = ImageDraw.Draw(im)
        d.polygon([(0, 0), (124, 0), (98, 224), (0, 224)], fill=(80, 72, 62, 255))
        for i in range(44):
            x = i * 5 - 40; d.line([(x, 224), (x + 66, 70)], fill=(56, 50, 44, 255), width=1)
        fr = dog_elite(192, 144, dict(jaw=0.6, arm=0.4))
        im.alpha_composite(fr.resize((240, 180), Image.NEAREST), (-26, 34))
        d = ImageDraw.Draw(im)
        for i in range(24):
            y = 150 + i * 3; d.line([(96 + i, y), (104 + i, y + 4)], fill=(10, 9, 10, 255), width=1)
        d.line([(30, 96), (22, 150)], fill=(255, 211, 138, 255), width=2)
        return im
    im = v17.ink_portrait(name); d = ImageDraw.Draw(im)
    cfg = v17.INK_CFG[name]
    fx0, fx1 = 96 - 34 * cfg["jaw"], 96 + 34 * cfg["jaw"]
    if name == "guard_elite":
        d.polygon([(fx0 - 4, 66), (fx1 + 4, 66), (fx1 - 12, 18), (fx0 + 12, 18)],
                  fill=(92, 96, 106, 255), outline=INK)
        d.polygon([(fx0 - 4, 66), (90, 66), (fx0 + 12, 18)], fill=(126, 130, 140, 255))
        for i in range(5):
            bx = 74 + i * 11
            d.polygon([(bx, 20), (bx + 9, 20), (bx + 4.5, 20 - (26 - abs(i - 2) * 5))],
                      fill=BLOOD, outline=INK)
        d.rectangle([fx0 + 8, 56, fx1 - 8, 68], fill=(10, 11, 13, 255))
        # pauldron + selempang + gelang kunci besar
        d.polygon([(18, 196), (30, 142), (76, 132), (84, 196)], fill=(104, 108, 118, 255), outline=INK)
        d.polygon([(30, 142), (54, 136), (56, 196), (18, 196)], fill=(140, 144, 154, 255))
        d.polygon([(58, 148), (82, 142), (150, 224), (118, 224)], fill=(110, 40, 42, 255), outline=INK)
        d.ellipse([128, 168, 164, 204], outline=AMBER, width=6)
        for ox in (136, 146, 156):
            d.line([(ox, 202), (ox, 220)], fill=IRON, width=4)
            d.rectangle([ox, 212, ox + 7, 220], fill=IRON)
    elif name == "cultist_elite":
        d.polygon([(fx0 - 14, 140), (fx0 - 10, 30), (100, -6), (fx1 + 10, 30),
                   (fx1 + 14, 140), (fx1 - 8, 52), (fx0 + 8, 52)],
                  fill=(52, 18, 22, 255), outline=INK)
        d.polygon([(fx0 - 14, 140), (fx0 - 10, 30), (82, 8), (fx0 + 8, 52)],
                  fill=(88, 32, 36, 255))
        d.line([(fx0 - 8, 34), (fx1 + 8, 34)], fill=BONE_D, width=4)
        ex, ey = 96, 178  # emblem matahari tulang
        for i in range(8):
            a = i * math.pi / 4
            d.line([(ex + math.cos(a) * 12, ey + math.sin(a) * 12),
                    (ex + math.cos(a) * 22, ey + math.sin(a) * 22)], fill=BONE, width=4)
        d.ellipse([84, 166, 108, 190], fill=BONE_D, outline=INK)
        d.ellipse([91, 173, 101, 183], fill=BLOOD)
        # lentera sangkar besar kanan
        d.rectangle([146, 148, 182, 204], fill=(30, 24, 20, 255), outline=INK)
        for ox in (146, 158, 170, 182):
            d.line([(ox, 148), (ox, 204)], fill=IRON, width=3)
        d.rectangle([158, 178, 170, 202], fill=BONE)
        d.ellipse([159, 156, 169, 178], fill=(255, 196, 96, 255))
    elif name == "garam":
        # kristal garam putih di janggut/bahu + karung garam + pengikis
        for (gx, gy, gr) in [(78, 128, 5), (96, 146, 6), (112, 126, 4), (58, 158, 5), (132, 160, 5)]:
            d.polygon([(gx, gy - gr), (gx + gr, gy), (gx, gy + gr), (gx - gr, gy)],
                      fill=(232, 228, 214, 255), outline=INK)
        d.polygon([(128, 224), (138, 168), (172, 158), (186, 224)],
                  fill=(150, 138, 108, 255), outline=INK)  # karung garam
        d.ellipse([140, 152, 178, 172], fill=(232, 228, 214, 255), outline=INK)
        d.line([(44, 224), (74, 168)], fill=(88, 62, 38, 255), width=6)  # gagang pengikis
        d.polygon([(66, 178), (86, 158), (94, 166), (76, 188)], fill=IRON, outline=INK)
    return im

def game_portrait25(name):
    ink = ink_portrait25(name)
    im = Image.new("RGBA", (288, 360), (26, 22, 28, 255)); d = ImageDraw.Draw(im)
    for y in range(360):
        t = y / 360
        d.line([(0, y), (288, y)], fill=(int(26 + 10 * t), int(22 + 8 * t), int(28 + 6 * t), 255))
    im.alpha_composite(ink.resize((288, 336), Image.NEAREST), (0, 12))
    d = ImageDraw.Draw(im)
    d.rectangle([4, 4, 283, 355], outline=(150, 132, 100, 255), width=3)
    d.rectangle([10, 10, 277, 349], outline=(60, 52, 44, 255), width=1)
    for cx, cy in [(4, 4), (283, 4), (4, 355), (283, 355)]:
        d.polygon([(cx, cy - 6), (cx + 6, cy), (cx, cy + 6), (cx - 6, cy)], fill=(206, 129, 54, 255))
    return im

# ---------- mask ID limb (anchor sinkron main.gd) ----------
BASE = [("kepala", 0.0, -0.88), ("torso", 0.0, -0.54),
        ("tangan_kanan", -0.25, -0.44), ("tangan_kiri", 0.25, -0.44),
        ("kaki_kanan", -0.11, -0.15), ("kaki_kiri", 0.11, -0.15)]
LIMBS25 = {
 "guard_elite": [("kepala", 0.0, -0.88), ("torso", 0.0, -0.54),
                 ("tangan_kanan", -0.25, -0.44), ("tangan_kiri", 0.25, -0.44),
                 ("kaki_kanan", -0.11, -0.15), ("kaki_kiri", 0.11, -0.15),
                 ("gelang_kunci", -0.23, -0.35)],
 "cultist_elite": [("kepala", 0.0, -0.88), ("torso", 0.0, -0.54),
                   ("tangan_kanan", -0.19, -0.47), ("tangan_kiri", 0.22, -0.52),
                   ("kaki_kanan", -0.11, -0.15), ("kaki_kiri", 0.11, -0.15),
                   ("lentera_lilin", 0.20, -0.44)],
 "dog_elite": [("kepala", -0.34, -0.62), ("rahang", -0.42, -0.52),
               ("torso", 0.02, -0.48), ("kaki_depan_kanan", -0.20, -0.20),
               ("kaki_depan_kiri", -0.10, -0.11), ("kaki_belakang_kanan", 0.22, -0.14),
               ("kaki_belakang_kiri", 0.32, -0.16), ("ekor_sengat", 0.34, -0.72)],
}
SPECIAL = {"gelang_kunci", "lentera_lilin", "rahang", "ekor_sengat"}
def id_color(i):
    return ((i + 1) * 24, (i * 67 + 40) % 256, (i * 131 + 90) % 256, 255)

def make_mask(kind):
    sheet = Image.open(os.path.join(ART, kind + "_battle_sheet.png")).convert("RGBA")
    cw, ch = sheet.width // 6, sheet.height // 5
    limbs = LIMBS25[kind]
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
                        dist = ((x - axp) * 1.35) ** 2 + (y - ayp) ** 2
                        if lid in SPECIAL and dist < (ch * 0.13) ** 2:
                            dist *= 0.45
                        if dist < bd:
                            bd, best = dist, i
                    mp[ox + x, oy + y] = id_color(best)
                    if row == 0 and col == 0:
                        counts[limbs[best][0]] += 1
    mask.save(os.path.join(MASK, kind + "_battle_mask.png"))
    cent = {}
    for i, (lid, _, _) in enumerate(limbs):
        pts = [(x, y) for y in range(ch) for x in range(cw) if mp[x, y][:3] == id_color(i)[:3]]
        if pts:
            cent[lid] = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    if kind == "dog_elite":
        checks = [("kepala kiri torso", cent["kepala"][0] < cent["torso"][0]),
                  ("ekor kanan torso", cent["ekor_sengat"][0] > cent["torso"][0])]
    else:
        checks = [("tangan_kanan kiri layar", cent["tangan_kanan"][0] < cent["tangan_kiri"][0]),
                  ("kaki_kanan kiri layar", cent["kaki_kanan"][0] < cent["kaki_kiri"][0])]
    checks += [(lid + " punya piksel", counts[lid] > 30) for lid, _, _ in limbs]
    print(kind, "mask", "OK" if all(c for _, c in checks) else "GAGAL " + str([n for n, c in checks if not c]), counts)
    assert all(c for _, c in checks), kind + " mask QC gagal"
    return counts

def main():
    os.makedirs(QC, exist_ok=True); os.makedirs(MASK, exist_ok=True)
    v14.humanoid = humanoid25
    _orig_frame = v14.frame
    def frame25(name, w, h, kind, dirn, pose):
        if name == "dog_elite":
            pp = dict(pose)
            if kind == "idle": pp["jaw"] = 0.2
            return dog_elite(w, h, pp)
        return _orig_frame(name, w, h, kind, dirn, pose)
    v14.frame = frame25
    manifest = {"version": "v25", "actors": {}}
    for name in ("guard_elite", "cultist_elite", "dog_elite"):
        fw, fh = (96, 72) if name == "dog_elite" else (72, 96)
        im, frames = v14.sheet(name, fw, fh, v14.EXPLORE_ROWS)
        im.save(os.path.join(ART, name + "_explore_sheet.png"), optimize=True)
        v14.save_piskel(name + "_explore", frames, 10)
        bw, bh = (160, 120) if name == "dog_elite" else (120, 160)
        im2, frames2 = v14.sheet(name, bw, bh, v14.BATTLE_ROWS)
        im2.save(os.path.join(ART, name + "_battle_sheet.png"), optimize=True)
        v14.save_piskel(name + "_battle", frames2, 10)
        po = game_portrait25(name)
        po.save(os.path.join(ART, name + "_portrait.png"), optimize=True)
        v14.save_piskel(name + "_portrait", [po], 1)
        counts = make_mask(name)
        manifest["actors"][name] = {
            "explore_sheet": name + "_explore_sheet.png", "cell": [fw, fh],
            "battle_sheet": name + "_battle_sheet.png", "battle_cell": [bw, bh],
            "portrait": name + "_portrait.png",
            "body": v16.BODY.get(name, "anjing berpelat armor, kalung duri, rahang besi"),
            "mask_idle_px": counts,
            "limbs": [{"id": lid, "index": i, "anchor": [ax, ay]}
                      for i, (lid, ax, ay) in enumerate(LIMBS25[name])]}
        print(name, "explore", im.size, len(frames), "battle", im2.size, len(frames2))
    po = game_portrait25("garam")
    po.save(os.path.join(ART, "garam_portrait.png"), optimize=True)
    v14.save_piskel("garam_portrait", [po], 1)
    manifest["npc_quest"] = {"garam_portrait": "garam_portrait.png"}
    # QC siluet: elite vs biasa berdampingan, tanpa gear
    strip_names = ["guard", "guard_elite", "cultist", "cultist_elite"]
    strip = Image.new("RGBA", (len(strip_names) * 3 * 40 + 16, 64), (216, 201, 165, 255)); x = 8
    for name in strip_names:
        for dirn in ("down", "right", "up"):
            if name.endswith("_elite"):
                sp = humanoid25(name, 72, 96, dict(no_gear=True), dirn).resize((36, 48), Image.NEAREST)
            else:
                sp = v17.humanoid(name, 72, 96, dict(no_gear=True), dirn).resize((36, 48), Image.NEAREST)
            strip.alpha_composite(v16.silhouette(sp), (x, 8)); x += 40
    strip.save(os.path.join(QC, "siluet-elite-v25.png"), optimize=True)
    strip.resize((strip.width * 2, strip.height * 3), Image.NEAREST).save(
        os.path.join(QC, "siluet-elite-v25-besar.png"), optimize=True)
    alts = {"guard_elite": [dict(sho=1.3, stance=1.5), dict(), dict(sho=1.9, belly=3.0)],
            "cultist_elite": [dict(sho=0.9, hem=1.05), dict(), dict(hem=1.5, torso=44)]}
    alt_im = Image.new("RGBA", (3 * 44 + 16, 2 * 58 + 12), (216, 201, 165, 255))
    for r, name in enumerate(alts):
        for c, ov in enumerate(alts[name]):
            sp = humanoid25(name, 72, 96, dict(no_gear=True), "down",
                            body_override=ov or None).resize((36, 48), Image.NEAREST)
            alt_im.alpha_composite(v16.silhouette(sp), (8 + c * 44, 6 + r * 58))
            if c == 1:
                ImageDraw.Draw(alt_im).rectangle([6 + c * 44, 4 + r * 58, 46 + c * 44, 56 + r * 58],
                                                 outline=(140, 44, 46, 255), width=2)
    alt_im.save(os.path.join(QC, "siluet-alternatif-v25.png"), optimize=True)
    contact = Image.new("RGBA", (72 * 3 + 120 + 192, 160 * 3), (24, 22, 26, 255))
    for r, name in enumerate(("guard_elite", "cultist_elite")):
        for i, dirn in enumerate(("down", "right", "up")):
            contact.alpha_composite(humanoid25(name, 72, 96, dict(weapon=0.3), dirn), (i * 72, r * 160 + 64))
        contact.alpha_composite(humanoid25(name, 120, 160, dict(weapon=-0.6, lean=0.7, crouch=0.3), "right"),
                                (216, r * 160))
        contact.alpha_composite(ink_portrait25(name).resize((137, 160), Image.NEAREST), (336, r * 160))
    contact.alpha_composite(dog_elite(192, 144, dict(jaw=0.4)), (0, 336))
    contact.alpha_composite(dog_elite(160, 120, dict(jaw=0.9, lean=0.7, crouch=0.3)), (216, 360))
    contact.alpha_composite(ink_portrait25("dog_elite").resize((137, 160), Image.NEAREST), (336, 320))
    contact.save(os.path.join(QC, "contact-elite-v25.png"), optimize=True)
    contact.resize((contact.width * 2, contact.height * 2), Image.NEAREST).save(
        os.path.join(QC, "contact-elite-v25-2x.png"), optimize=True)
    json.dump(manifest, open(os.path.join(QC, "manifest-v25.json"), "w"), indent=1)
    print("draw_v25 selesai: sheet+portrait+mask elite + portrait garam + QC")

if __name__ == "__main__":
    main()
