#!/usr/bin/env python3
"""Penjara Tudor v22 siklus 7: sheet/portrait/mask KHUSUS miniboss
Sipir Sumur + Penakar Rantai (v21 mereka meminjam sheet sipir/guard).

Kartu identitas (skill penjara-tudor-pixel-art):
- sipir_sumur: kolom tinggi basah, bahu lebar tapi pinggang sempit,
  kaki panjang tumpuan rapat, leher tenggelam di helm ember sumur,
  bahu kiri anatomis turun menahan gulungan rantai basah, ember besi
  berisi air lumut di tangan kiri anatomis (kanan layar). Aksen: satu
  segel amber di rantai. Siluet: tiang sempit + ember menggantung.
- penakar: berotot pendek, bahu sangat lebar meruncing ke pinggul
  sempit, lengan tebal, bungkuk menakar, celemek kulit berbelah,
  rahang alat ukur bercabang + kait di tangan, pita ukur di dahi,
  kaca pembesar satu mata, segel merah kusam di tali celemek.
  Siluet: segitiga bahu lebar + garpu ukur.
Beda >=3 unsur tubuh vs sipir/guard/boss: lebar bahu, rasio dada-
pinggul, posisi kepala, tekukan punggung, jarak kaki, ruang siku.
Dimensi/pivot sheet sama persis roster lain (explore 72x96 sel x2,
battle 120x160 sel x2, portrait 288x360) -> animasi/save aman.
Api tetap Seq.7: tidak ada nyala di kedua miniboss.
"""
import importlib.util, json, math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "tools", fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
v17 = _load("v17", "draw_v17.py")
v16, v14 = v17.v16, v17.v14
Pen, C, shade = v14.Pen, v14.C, v14.shade
INK, BONE, BONE_D, AMBER, AMBER_L = v14.INK, v14.BONE, v14.BONE_D, v14.AMBER, v14.AMBER_L
BLOOD, BLOOD_L, MOSS, IRON, IRON_D = v14.BLOOD, v14.BLOOD_L, v14.MOSS, v14.IRON, v14.IRON_D
ART, PISKEL, QC = v14.ART, v14.PISKEL, os.path.join(ROOT, "qc")
MASK = os.path.join(ROOT, "assets", "mask")

v16.ID.update({
 # coat basah lumut-besi, vest gelap, trim lumut, segel amber
 "sipir_sumur": dict(coat=(56, 66, 62), vest=(34, 42, 40), trim=MOSS, accent=AMBER,
                     hair=IRON_D, pants=(38, 44, 44), skin=(168, 138, 104),
                     gear="well_bucket", clen=0.66, bulk=1.16),
 # kulit sepia celemek, panel gelap, trim tulang, segel merah kusam
 "penakar": dict(coat=(94, 70, 46), vest=(56, 42, 28), trim=BONE_D, accent=BLOOD,
                 hair=(52, 42, 32), pants=(62, 52, 40), skin=(186, 142, 104),
                 gear="caliper", clen=0.64, bulk=1.22),
})
v16.BODY.update({
 # kolom tinggi: kaki 48 + torso 38, bahu 1.30, pinggang 0.78,
 # tumpuan rapat 0.72, leher tenggelam, bahu beban turun
 "sipir_sumur": dict(sho=1.34, waist=0.76, hem=0.70, leg=40, torso=32, head_w=0.92,
                     head_h=1.08, stance=0.70, arm=1.30, hunch=0.0, belly=0.0,
                     neck=1.2, sho_drop=3.2),
 # segitiga penakar: bahu 1.55 -> pinggang 0.82, kaki pendek 36,
 # tumpuan lebar 1.25, lengan 1.65, bungkuk 2.4, perut kerja 2.2
 "penakar": dict(sho=1.55, waist=0.82, hem=0.80, leg=36, torso=34, head_w=1.0,
                 head_h=0.94, stance=1.25, arm=1.65, hunch=2.4, belly=2.2,
                 neck=2.8, sho_drop=2.4),
})

_orig_gear = v16.gear
def gear22(p, name, hx, hy, ang, s, dirn):
    g = v16.ID[name]["gear"]
    dx, dy = math.sin(ang) * dirn, math.cos(ang)
    def pt(t, side=0): return (hx + dx * t * s - dy * side * s * dirn,
                               hy + dy * t * s + dx * side * s * dirn)
    if g == "well_bucket":
        # rantai dari tangan ke ember + ember besi miring berisi air lumut
        for i in range(4):
            q = pt(2 + i * 2.6, math.sin(i * 1.4) * 1.2)
            p.ell(q[0] - 1.3 * s, q[1] - 1.3 * s, 2.6 * s, 2.6 * s, IRON if i % 2 else IRON_D)
        ex, ey = pt(15)
        p.poly([(ex - 6.4 * s, ey - 3 * s), (ex + 6.4 * s, ey - 3 * s),
                (ex + 4.6 * s, ey + 8.6 * s), (ex - 4.6 * s, ey + 8.6 * s)], IRON_D)
        p.poly([(ex - 6.4 * s, ey - 3 * s), (ex - 1 * s, ey - 3 * s),
                (ex - 1.4 * s, ey + 8.6 * s), (ex - 4.6 * s, ey + 8.6 * s)], shade(IRON_D, 1.45))
        p.ell(ex - 6.4 * s, ey - 5.2 * s, 12.8 * s, 4.6 * s, (66, 78, 54, 255))   # air lumut
        p.ell(ex - 4.4 * s, ey - 4.6 * s, 5.4 * s, 2.2 * s, (114, 122, 80, 255))
        p.line([(ex - 6 * s, ey + 2.6 * s), (ex + 5.6 * s, ey + 2.6 * s)], BLOOD, max(1, int(1.6 * s)))
        for i, ox in enumerate((-3.4, 0.4, 3.8)):  # tetesan air dari bibir ember
            p.rect(ex + ox * s, ey + 9.4 * s + (i % 2) * 2.4 * s, 1.4 * s, 2.6 * s, (114, 140, 128, 255))
    elif g == "caliper":
        # rahang ukur bercabang: batang penggaris bertanda + dua garpu + kait
        p.limb(*pt(-5), *pt(13), max(2, int(2.8 * s)), (88, 62, 38))
        for i in range(5):  # tanda ukur tulang di batang
            q = pt(-2 + i * 3.2, 1.9); p.rect(q[0], q[1], 1.7 * s, 1.7 * s, BONE)
        for sg in (-1, 1):  # garpu rahang membuka
            a, b = pt(12, sg * 1.6), pt(23, sg * 5.2)
            p.limb(a[0], a[1], b[0], b[1], max(1, int(2.0 * s)), IRON)
            p.ell(b[0] - 1.5 * s, b[1] - 1.5 * s, 3 * s, 3 * s, IRON_D)
        q = pt(17, 0)  # sekrup tengah + segel merah kusam
        p.ell(q[0] - 2.2 * s, q[1] - 2.2 * s, 4.4 * s, 4.4 * s, AMBER)
        p.poly([pt(6, -3.4), pt(9.4, -3.4), pt(7.7, -0.6)], BLOOD)
    else:
        _orig_gear(p, name, hx, hy, ang, s, dirn)
v16.gear = gear22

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

def humanoid22(name, w, h, pose, dirn="down", detail=1, body_override=None):
    im = v16.humanoid(name, w, h, pose, dirn, detail, body_override)
    if pose.get("dead", 0) > 0:
        return im  # rebah: overlay kepala tidak mengikuti rotasi mayat
    d = ImageDraw.Draw(im)
    s, cx, sho_y, hip_y, hx, hy, hw, hh, side, f = _head_geom(name, w, h, pose, dirn)
    bd = v16.BODY[name]; bulk = v16.ID[name]["bulk"]
    tw = 10.6 * s * bulk * bd["sho"] * (0.62 if side else 1.0)
    if name == "sipir_sumur":
        # helm ember sumur: silinder besi-lumut tinggi, celah mata sempit,
        # garis tetesan basah, pita lumut; gulungan rantai di bahu kiri layar
        x0, x1 = hx - hw * 0.62, hx + hw * 0.62
        d.polygon([(x0, hy - 4.6 * s), (x1, hy - 4.6 * s), (x1 - 0.8 * s, hy + hh + 2.4 * s),
                   (x0 + 0.8 * s, hy + hh + 2.4 * s)], fill=(72, 82, 78, 255), outline=INK)
        d.polygon([(x0, hy - 4.6 * s), (hx - 1.4 * s, hy - 4.6 * s),
                   (hx - 1.8 * s, hy + hh + 2.4 * s), (x0 + 0.8 * s, hy + hh + 2.4 * s)],
                  fill=(104, 116, 108, 255))
        d.rectangle([x0, hy - 4.6 * s, x1, hy - 2.2 * s], fill=(66, 78, 54, 255))  # pita lumut
        d.rectangle([x0, hy - 4.6 * s, hx - 1.4 * s, hy - 2.2 * s], fill=(114, 122, 80, 255))
        if dirn != "up":
            d.rectangle([hx - hw * 0.44, hy + hh * 0.40, hx + hw * 0.44, hy + hh * 0.40 + 2.4 * s],
                        fill=(10, 12, 12, 255))  # celah mata
            d.rectangle([hx - 0.7 * s, hy + hh * 0.40, hx + 0.7 * s, hy + hh * 0.40 + 2.4 * s],
                        fill=(72, 82, 78, 255))
            for i in range(4):  # lubang napas + tetesan
                bx = hx - 3.6 * s + i * 2.4 * s
                d.rectangle([bx, hy + hh * 0.66, bx + 1.3 * s, hy + hh * 0.66 + 3.8 * s], fill=IRON_D)
                d.rectangle([bx, hy + hh * 0.66 + 5.4 * s, bx + 1.1 * s, hy + hh * 0.66 + 8 * s],
                            fill=(114, 140, 128, 255))
        if not side:  # gulungan rantai basah melingkari bahu kiri layar + segel amber
            for i in range(6):
                qx = cx - tw * 0.92 + i * 2.5 * s; qy = sho_y + 1.6 * s + abs(i - 2.5) * 1.1 * s
                d.ellipse([qx - 1.7 * s, qy - 1.7 * s, qx + 1.7 * s, qy + 1.7 * s],
                          outline=IRON if i % 2 else IRON_D, width=max(1, int(1.3 * s)))
            d.polygon([(cx - tw * 0.55, sho_y + 7 * s), (cx - tw * 0.55 + 2.6 * s, sho_y + 9.6 * s),
                       (cx - tw * 0.55, sho_y + 12.2 * s), (cx - tw * 0.55 - 2.6 * s, sho_y + 9.6 * s)],
                      fill=AMBER, outline=INK)
    elif name == "penakar":
        # botak + pita ukur bertanda di dahi + kaca pembesar mata kiri layar,
        # celemek kulit berbelah + segel merah, gulungan rantai bahu kanan layar
        if dirn != "up":
            d.ellipse([hx - hw * 0.52, hy - 1.8 * s, hx + hw * 0.52, hy + 4.6 * s],
                      fill=(196, 152, 112, 255))  # kulit kepala botak terang
            d.rectangle([hx - hw * 0.56, hy + 2.6 * s, hx + hw * 0.56, hy + 5.2 * s],
                        fill=BONE_D, outline=INK)  # pita ukur
            for i in range(6):
                tx = hx - hw * 0.48 + i * hw * 0.19
                d.line([(tx, hy + 2.8 * s), (tx, hy + (4.6 if i % 2 else 3.9) * s)], fill=INK,
                       width=max(1, int(0.9 * s)))
            ex, ey = hx - 2.7 * s, hy + hh * 0.52  # kaca pembesar
            d.ellipse([ex - 3.1 * s, ey - 3.1 * s, ex + 3.1 * s, ey + 3.1 * s],
                      outline=AMBER, width=max(1, int(1.5 * s)))
            d.line([(ex + 2.4 * s, ey + 2.4 * s), (hx + hw * 0.5, hy + hh + 3 * s)],
                   fill=(88, 62, 38, 255), width=max(1, int(1.4 * s)))
            d.polygon([(hx - 3.4 * s, hy + hh * 0.80), (hx + 3.4 * s, hy + hh * 0.80),
                       (hx + 2.2 * s, hy + hh + 6.4 * s), (hx - 2.2 * s, hy + hh + 6.4 * s)],
                      fill=(74, 58, 42, 255))  # janggut pendek penakar
        if not side:
            waist = 7.6 * s * bulk * bd["waist"]
            # celemek kulit berbelah dua panel + jahitan pucat + segel merah tali
            for sg in (-1, 1):
                d.polygon([(cx + sg * 1.2 * s, sho_y + 12 * s), (cx + sg * waist * 1.06, sho_y + 13 * s),
                           (cx + sg * waist * 1.22, hip_y + 13 * s), (cx + sg * 2.2 * s, hip_y + 12 * s)],
                          fill=(112, 84, 54, 255) if sg < 0 else (88, 64, 40, 255), outline=INK)
            for i in range(5):
                yy = sho_y + 16 * s + i * 4.6 * s
                d.line([(cx - waist, yy), (cx - waist + 2.6 * s, yy)], fill=BONE, width=1)
            d.polygon([(cx + waist * 0.62, hip_y - 6 * s), (cx + waist * 0.62 + 2.8 * s, hip_y - 3.2 * s),
                       (cx + waist * 0.62, hip_y - 0.4 * s), (cx + waist * 0.62 - 2.8 * s, hip_y - 3.2 * s)],
                      fill=BLOOD, outline=INK)  # segel merah kusam
            for i in range(5):  # gulungan rantai bahu kanan layar (beban ukur)
                qx = cx + tw * 0.62 + i * 2.4 * s; qy = sho_y + 2.2 * s + abs(i - 2) * 1.2 * s
                d.ellipse([qx - 1.6 * s, qy - 1.6 * s, qx + 1.6 * s, qy + 1.6 * s],
                          outline=IRON if i % 2 else IRON_D, width=max(1, int(1.3 * s)))
    return im

# ---------- portrait tinta miniboss ----------
v17.INK_CFG.update({
 "sipir_sumur": dict(skin=(172, 138, 104), coat=(52, 62, 58), panel=(66, 78, 54),
                     gear="wellhelm", brow=2, mouth=0, gaze=-2, jaw=0.86),
 "penakar": dict(skin=(190, 146, 108), coat=(88, 64, 40), panel=(112, 84, 54),
                 gear="caliperman", brow=3, mouth=-1, gaze=2, jaw=1.08, accent="waxseal"),
})
def ink_portrait22(name):
    im = v17.ink_portrait(name)  # gear tak dikenal = wajah polos + arsiran
    d = ImageDraw.Draw(im)
    fx0, fx1 = 96 - 34 * v17.INK_CFG[name]["jaw"], 96 + 34 * v17.INK_CFG[name]["jaw"]
    if name == "sipir_sumur":
        # helm ember: silinder lumut-besi menutup wajah, celah mata, tetesan,
        # gulungan rantai bahu kiri + segel amber
        d.polygon([(fx0 - 6, 8), (fx1 + 6, 8), (fx1, 132), (fx0, 132)], fill=(72, 82, 78, 255), outline=INK)
        d.polygon([(fx0 - 6, 8), (92, 8), (90, 132), (fx0, 132)], fill=(108, 120, 112, 255))
        d.rectangle([fx0 - 6, 8, fx1 + 6, 26], fill=(66, 78, 54, 255))
        d.rectangle([fx0 - 6, 8, 92, 26], fill=(114, 122, 80, 255))
        d.rectangle([fx0 + 8, 62, fx1 - 8, 76], fill=(10, 12, 12, 255))
        d.rectangle([93, 62, 99, 76], fill=(72, 82, 78, 255))
        for i in range(5):
            bx = 76 + i * 11
            d.rectangle([bx, 92, bx + 5, 116], fill=IRON_D)
            d.rectangle([bx + 1, 122, bx + 4, 136], fill=(114, 140, 128, 255))
        for i in range(14):  # arsir basah sisi gelap helm
            y = 34 + i * 7; d.line([(122, y), (130, y + 4)], fill=(40, 48, 46, 255), width=1)
        for i in range(6):
            qx, qy = 34 + i * 9, 150 + abs(i - 2.5) * 4
            d.ellipse([qx - 6, qy - 6, qx + 6, qy + 6], outline=IRON if i % 2 else IRON_D, width=3)
        d.polygon([(52, 172), (62, 184), (52, 196), (42, 184)], fill=AMBER, outline=INK)
    else:
        # botak, pita ukur dahi, kaca pembesar, janggut pendek, celemek+segel
        d.ellipse([fx0 + 2, 10, fx1 - 2, 52], fill=(206, 162, 120, 255))
        d.rectangle([fx0 - 4, 40, fx1 + 4, 56], fill=BONE_D, outline=INK)
        for i in range(9):
            tx = fx0 + 4 + i * (fx1 - fx0 - 8) / 8
            d.line([(tx, 42), (tx, 54 if i % 2 else 49)], fill=INK, width=2)
        d.ellipse([62, 58, 90, 86], outline=AMBER, width=4)  # kaca pembesar
        d.line([(86, 82), (118, 128)], fill=(88, 62, 38, 255), width=4)
        d.polygon([(74, 98), (118, 98), (108, 158), (84, 158)], fill=(74, 58, 42, 255))
        for i in range(12):
            x = 82 + i * 2.6; d.line([(x, 106 + (i % 4) * 6), (x + 3, 128 + (i % 4) * 6)],
                                      fill=(46, 36, 26, 255), width=1)
        d.line([(82, 104), (94, 102), (106, 104)], fill=(52, 32, 30, 255), width=3)
        for sg in (-1, 1):  # celemek berbelah
            d.polygon([(96 + sg * 4, 150), (96 + sg * 44, 146), (96 + sg * 52, 224),
                       (96 + sg * 8, 224)], fill=(112, 84, 54, 255) if sg < 0 else (88, 64, 40, 255),
                      outline=INK)
        for i in range(6):
            yy = 162 + i * 10; d.line([(58, yy), (66, yy)], fill=BONE, width=2)
        d.polygon([(128, 168), (140, 182), (128, 196), (116, 182)], fill=BLOOD, outline=INK)
        for i in range(5):  # gulungan rantai bahu kanan
            qx, qy = 138 + i * 9, 146 + abs(i - 2) * 4
            d.ellipse([qx - 6, qy - 6, qx + 6, qy + 6], outline=IRON if i % 2 else IRON_D, width=3)
    return im

def game_portrait22(name):
    ink = ink_portrait22(name)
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

# ---------- mask ID limb (logika v18, anchor sinkron main.gd v22) ----------
BASE = [("kepala", 0.0, -0.88), ("torso", 0.0, -0.54),
        ("tangan_kanan", -0.25, -0.44), ("tangan_kiri", 0.25, -0.44),
        ("kaki_kanan", -0.11, -0.15), ("kaki_kiri", 0.11, -0.15)]
LIMBS22 = {
 "sipir_sumur": BASE + [("ember_sumur", 0.30, -0.30), ("rantai_basah", -0.32, -0.68)],
 "penakar": BASE + [("rahang_ukur", 0.34, -0.28), ("gulungan_rantai", 0.34, -0.68)],
}
SPECIAL = {"ember_sumur", "rantai_basah", "rahang_ukur", "gulungan_rantai"}
def id_color(i):
    return ((i + 1) * 24, (i * 67 + 40) % 256, (i * 131 + 90) % 256, 255)

def make_mask(kind):
    sheet = Image.open(os.path.join(ART, kind + "_battle_sheet.png")).convert("RGBA")
    cw, ch = sheet.width // 6, sheet.height // 5
    limbs = LIMBS22[kind]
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
    checks = [("tangan_kanan kiri layar", cent["tangan_kanan"][0] < cent["tangan_kiri"][0]),
              ("kaki_kanan kiri layar", cent["kaki_kanan"][0] < cent["kaki_kiri"][0])]
    checks += [(lid + " punya piksel", counts[lid] > 30) for lid, _, _ in limbs]
    print(kind, "mask", "OK" if all(c for _, c in checks) else "GAGAL " + str([n for n, c in checks if not c]), counts)
    assert all(c for _, c in checks), kind + " mask QC gagal"
    return counts

def main():
    os.makedirs(QC, exist_ok=True); os.makedirs(MASK, exist_ok=True)
    v14.humanoid = humanoid22
    manifest = {"version": "v22", "actors": {}}
    for name in ("sipir_sumur", "penakar"):
        im, frames = v14.sheet(name, 72, 96, v14.EXPLORE_ROWS)
        im.save(os.path.join(ART, name + "_explore_sheet.png"), optimize=True)
        v14.save_piskel(name + "_explore", frames, 10)
        im2, frames2 = v14.sheet(name, 120, 160, v14.BATTLE_ROWS)
        im2.save(os.path.join(ART, name + "_battle_sheet.png"), optimize=True)
        v14.save_piskel(name + "_battle", frames2, 10)
        po = game_portrait22(name)
        po.save(os.path.join(ART, name + "_portrait.png"), optimize=True)
        v14.save_piskel(name + "_portrait", [po], 1)
        counts = make_mask(name)
        manifest["actors"][name] = {
            "explore_sheet": name + "_explore_sheet.png", "cell": [72, 96],
            "battle_sheet": name + "_battle_sheet.png", "battle_cell": [120, 160],
            "portrait": name + "_portrait.png", "body": v16.BODY[name],
            "mask_idle_px": counts,
            "limbs": [{"id": lid, "index": i, "anchor": [ax, ay]}
                      for i, (lid, ax, ay) in enumerate(LIMBS22[name])]}
        print(name, "explore", im.size, len(frames), "battle", im2.size, len(frames2))
    # QC: strip siluet hitam (miniboss vs sipir/guard/boss, tanpa gear),
    # 3 alternatif per miniboss (tengah dipilih), contact sheet + portrait
    strip_names = ["sipir", "sipir_sumur", "guard", "penakar", "boss"]
    strip = Image.new("RGBA", (len(strip_names) * 3 * 40 + 16, 64), (216, 201, 165, 255)); x = 8
    for name in strip_names:
        for dirn in ("down", "right", "up"):
            sp = humanoid22(name, 72, 96, dict(no_gear=True), dirn).resize((36, 48), Image.NEAREST) \
                if name in ("sipir_sumur", "penakar") else \
                v17.humanoid(name, 72, 96, dict(no_gear=True), dirn).resize((36, 48), Image.NEAREST)
            strip.alpha_composite(v16.silhouette(sp), (x, 8)); x += 40
    strip.save(os.path.join(QC, "siluet-miniboss-v22.png"), optimize=True)
    strip.resize((strip.width * 2, strip.height * 3), Image.NEAREST).save(
        os.path.join(QC, "siluet-miniboss-v22-besar.png"), optimize=True)
    alts = {"sipir_sumur": [dict(sho=1.05, leg=44), dict(), dict(sho=1.5, stance=1.0)],
            "penakar": [dict(sho=1.25, arm=1.3), dict(), dict(sho=1.8, belly=3.4)]}
    alt_im = Image.new("RGBA", (3 * 44 + 16, 2 * 58 + 12), (216, 201, 165, 255))
    for r, name in enumerate(alts):
        for c, ov in enumerate(alts[name]):
            sp = humanoid22(name, 72, 96, dict(no_gear=True), "down",
                            body_override=ov or None).resize((36, 48), Image.NEAREST)
            alt_im.alpha_composite(v16.silhouette(sp), (8 + c * 44, 6 + r * 58))
            if c == 1:
                ImageDraw.Draw(alt_im).rectangle([6 + c * 44, 4 + r * 58, 46 + c * 44, 56 + r * 58],
                                                 outline=(140, 44, 46, 255), width=2)
    alt_im.save(os.path.join(QC, "siluet-alternatif-v22.png"), optimize=True)
    contact = Image.new("RGBA", (72 * 3 + 120 + 192, 160 * 2), (24, 22, 26, 255))
    for r, name in enumerate(("sipir_sumur", "penakar")):
        for i, dirn in enumerate(("down", "right", "up")):
            contact.alpha_composite(humanoid22(name, 72, 96, dict(weapon=0.3), dirn), (i * 72, r * 160 + 64))
        contact.alpha_composite(humanoid22(name, 120, 160, dict(weapon=-0.6, lean=0.7, crouch=0.3), "right"),
                                (216, r * 160))
        contact.alpha_composite(ink_portrait22(name).resize((137, 160), Image.NEAREST), (336, r * 160))
    contact.save(os.path.join(QC, "contact-miniboss-v22.png"), optimize=True)
    contact.resize((contact.width * 2, contact.height * 2), Image.NEAREST).save(
        os.path.join(QC, "contact-miniboss-v22-2x.png"), optimize=True)
    json.dump(manifest, open(os.path.join(QC, "manifest-v22.json"), "w"), indent=1)
    print("draw_v22 selesai: sheet+portrait+mask+QC miniboss")

if __name__ == "__main__":
    main()
