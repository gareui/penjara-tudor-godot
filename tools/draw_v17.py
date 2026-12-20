#!/usr/bin/env python3
"""Penjara Tudor v17 siklus 2: massa tubuh sisa roster (Sela/tahanan/pemuja/
boss/gema/wraith Sela/anjing), portrait tinta per tokoh, props ruang sita
(meja timbang/lemari arsip/jendela jeruji) + props lama diperbagus, lantai/
tembok, strip siluet hitam + contact sheet seluruh roster.

Basis tools/draw_v16.py (hero/penjaga/sipir tidak digambar ulang sheet-nya;
portrait mereka ikut jadi tinta agar satu keluarga). Dimensi/pivot sheet sama
persis v16 -> target limb, animasi, save tidak berubah. Api tetap Seq.7:
tidak ada nyala di sprite/portrait pemain.
"""
import importlib.util, json, math, os, random
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("v16", os.path.join(ROOT, "tools", "draw_v16.py"))
v16 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v16)
v14 = v16.v14
Pen, C, shade = v14.Pen, v14.C, v14.shade
INK, BONE, BONE_D, AMBER, AMBER_L = v14.INK, v14.BONE, v14.BONE_D, v14.AMBER, v14.AMBER_L
BLOOD, BLOOD_L, MOSS, IRON, IRON_D = v14.BLOOD, v14.BLOOD_L, v14.MOSS, v14.IRON, v14.IRON_D
GHOST, GHOST_D = v14.GHOST, v14.GHOST_D
ART, PISKEL = v14.ART, v14.PISKEL

# ---- rangka tubuh sisa roster: beda massa/postur, bukan aksesori ----
# sho/waist/hem faktor lebar, leg/torso panjang unit, stance jarak kaki,
# arm tebal lengan, hunch kepala maju+turun, belly perut, neck leher tenggelam.
v16.BODY.update({
 # Sela: mungil, bahu sangat sempit, kelim mengembang, tumpuan rapat,
 # bahu kanan turun (rantai), kepala sedikit menunduk waspada.
 "sela": dict(sho=0.68, waist=0.62, hem=1.02, leg=38, torso=30, head_w=0.92,
              head_h=0.98, stance=0.62, arm=0.68, hunch=1.2, belly=0.0, neck=0.4, sho_drop=2.2),
 # Tahanan (Bram/tahanan lain): bungkuk berat, bahu lebar tapi pinggang
 # menyempit lapar, kaki pendek tumpuan lebar, kepala jauh maju.
 "prisoner": dict(sho=1.04, waist=0.82, hem=0.78, leg=33, torso=29, head_w=1.0,
                  head_h=0.90, stance=1.18, arm=1.12, hunch=4.2, belly=1.6, neck=2.0, sho_drop=0.8),
 # Pemuja: kurus jangkung, pinggang sangat sempit, jubah mengembang ke
 # bawah, kepala sempit-tinggi menunduk ke lilin.
 "cultist": dict(sho=0.76, waist=0.58, hem=1.12, leg=41, torso=38, head_w=0.82,
                 head_h=1.14, stance=0.70, arm=0.92, hunch=2.6, belly=0.0, neck=0.6, sho_drop=0.0),
 # Kepala Penjara: massa terbesar roster, bahu raksasa, torso panjang,
 # leher tenggelam di topeng tulang, tumpuan lebar mengancam.
 "boss": dict(sho=1.46, waist=1.02, hem=1.24, leg=35, torso=37, head_w=1.08,
              head_h=0.96, stance=1.30, arm=1.48, hunch=1.0, belly=2.4, neck=1.6, sho_drop=0.0),
 # Gema Alista (wraith): bahu sayap lebar, pinggang hilang, kelim kain
 # melayang lebar, torso panjang, kepala kecil tinggi di tudung hampa.
 "wraith": dict(sho=1.22, waist=0.55, hem=1.34, leg=30, torso=40, head_w=0.80,
                head_h=1.18, stance=0.50, arm=1.22, hunch=3.0, belly=0.0, neck=0.0, sho_drop=0.0),
 # Sela wraith: versi Sela yang runtuh — lebih sempit, lebih bungkuk,
 # kelim lebih lebar melayang, lengan kurus menggantung.
 "sela_wraith": dict(sho=0.60, waist=0.50, hem=1.18, leg=32, torso=36, head_w=0.88,
                     head_h=1.10, stance=0.50, arm=0.60, hunch=3.2, belly=0.0, neck=0.8, sho_drop=2.8),
})
humanoid = v16.humanoid

def dog17(w, h, pose, dirn="side"):
    """Anjing penjara v17: kurus kering — rusuk menonjol, perut cekung,
    kaki panjang kurus, kepala rendah menjulur, ekor sengat tulang.
    Siluet beda total dari manusia: massa horizontal rendah."""
    p = Pen(w, h); s = h / 86.0
    ground = h - 2.5 * s; crouch = pose.get("crouch", 0) * 6 * s
    body_y = ground - 37 * s + crouch; cx = w / 2 + 5 * s
    fur, fur_d, fur_l = (66, 56, 50, 255), (38, 32, 29, 255), (96, 84, 72, 255)
    swing = pose.get("leg", 0); wag = pose.get("arm", 0) * 4 * s
    # ekor sengat: segmen tulang melengkung ke atas-belakang
    tx, ty = cx + 30 * s, body_y - 6 * s
    pts = [(tx, ty)]
    for i in range(5):
        a = -0.45 - i * 0.40
        pts.append((tx + math.cos(a) * 8.2 * s * (i + 1) * 0.60,
                    ty + math.sin(a) * 10.2 * s * (i + 1) * 0.60 + wag * i * 0.25))
    for i in range(len(pts) - 1):
        p.limb(*pts[i], *pts[i + 1], max(2, int((4.6 - i * 0.7) * s)), fur_d if i % 2 else fur)
        p.ell(pts[i + 1][0] - 2.3 * s, pts[i + 1][1] - 2.3 * s, 4.6 * s, 4.6 * s, BONE_D if i % 2 else fur)
    sx, sy = pts[-1]
    p.poly([(sx - 2.6 * s, sy), (sx + 2.6 * s, sy), (sx - 6.2 * s, sy - 11 * s)], BONE)
    p.poly([(sx - 6.2 * s, sy - 11 * s), (sx - 1 * s, sy - 2 * s), (sx - 4 * s, sy - 1 * s)], MOSS)
    # kaki panjang kurus, sendi jelas
    for i, (lx, ph) in enumerate(((-24, 1), (-15, -1), (19, -1), (27, 1))):
        sw = swing * ph
        foot = (cx + lx * s + sw * 7.6 * s, ground - abs(sw) * 3 * s)
        knee = (cx + lx * s + sw * 3.6 * s + (2.2 * s if lx > 0 else -1.4 * s), (body_y + ground) / 2 + 3 * s)
        p.limb(cx + lx * s, body_y + 4 * s, *knee, max(2, int(3.8 * s)), fur_d)
        p.limb(*knee, *foot, max(2, int(3.0 * s)), fur)
        p.poly([(foot[0] - 2.6 * s, foot[1] - 2.2 * s), (foot[0] + 3.8 * s, foot[1] - 1 * s),
                (foot[0] + 4.6 * s, foot[1]), (foot[0] - 2.6 * s, foot[1])], INK)
    # badan kurus: dada dalam, perut cekung naik, pinggul tulang
    p.poly([(cx - 34 * s, body_y - 9 * s), (cx - 10 * s, body_y - 13 * s), (cx + 24 * s, body_y - 11 * s),
            (cx + 34 * s, body_y - 4 * s), (cx + 30 * s, body_y + 7 * s), (cx + 8 * s, body_y + 4 * s),
            (cx - 14 * s, body_y + 10 * s), (cx - 30 * s, body_y + 9 * s)], fur)
    p.poly([(cx - 34 * s, body_y - 9 * s), (cx - 10 * s, body_y - 13 * s), (cx - 6 * s, body_y + 6 * s),
            (cx - 30 * s, body_y + 9 * s)], fur_l)  # dada kena lentera
    p.poly([(cx + 8 * s, body_y + 4 * s), (cx + 30 * s, body_y + 7 * s), (cx + 24 * s, body_y + 11 * s),
            (cx + 2 * s, body_y + 8 * s)], fur_d)  # bayang perut cekung
    for i in range(6):  # rusuk menonjol
        rx = cx + (-16 + i * 7.2) * s
        p.line([(rx, body_y - 10 * s), (rx + 3.2 * s, body_y + 6 * s)], (122, 106, 86, 255), max(1, int(1.5 * s)))
    for i in range(6):  # duri punggung tidak rata
        rx = cx + (-24 + i * 9.4) * s
        p.poly([(rx - 2.4 * s, body_y - 11 * s), (rx + 2.4 * s, body_y - 11 * s),
                (rx + (1.4 if i % 2 else -1.0) * s, body_y - (16.5 + (i % 3) * 1.8) * s)], fur_d)
    # kepala rendah menjulur, rahang membuka
    open_j = pose.get("jaw", 0.25)
    hx, hy = cx - 40 * s, body_y - 10 * s + pose.get("lean", 0) * 4 * s
    p.poly([(hx + 14 * s, hy - 6 * s), (hx - 5 * s, hy - 8.6 * s), (hx - 16 * s, hy - 2.4 * s),
            (hx - 13 * s, hy + 2.6 * s), (hx + 12 * s, hy + 5 * s)], fur)
    p.poly([(hx + 14 * s, hy - 6 * s), (hx - 5 * s, hy - 8.6 * s), (hx - 9 * s, hy - 3.4 * s),
            (hx + 10 * s, hy - 0.6 * s)], fur_l)
    jy = hy + 3.6 * s + open_j * 7.6 * s
    p.poly([(hx + 10 * s, jy - 1.8 * s), (hx - 14 * s, jy + 1 * s), (hx - 11 * s, jy + 4.4 * s),
            (hx + 8 * s, jy + 4.4 * s)], fur_d)
    for i in range(5):
        tx2 = hx - (12 - i * 4.8) * s
        p.poly([(tx2, hy + 1.8 * s), (tx2 + 2.4 * s, hy + 1.8 * s), (tx2 + 1.1 * s, hy + 5.2 * s)], BONE)
        p.poly([(tx2, jy + 1 * s), (tx2 + 2.2 * s, jy + 1 * s), (tx2 + 1.1 * s, jy - 3.4 * s)], BONE)
    p.ell(hx - 2 * s, hy - 6.2 * s, 4.6 * s, 5.2 * s, AMBER_L)
    p.rect(hx - 0.6 * s, hy - 5.4 * s, 1.5 * s, 3.4 * s, INK)
    p.poly([(hx + 8 * s, hy - 6.6 * s), (hx + 15 * s, hy - 17 * s), (hx + 16 * s, hy - 4.8 * s)], fur_d)  # telinga robek tegak
    p.poly([(hx + 11 * s, hy - 8 * s), (hx + 14.4 * s, hy - 14.6 * s), (hx + 14.8 * s, hy - 7 * s)], (96, 52, 48, 255))
    p.ell(hx - 17 * s, hy - 4.4 * s, 4.8 * s, 4.2 * s, INK)  # hidung
    p.line([(hx + 12 * s, hy + 1.8 * s), (hx + 16 * s, body_y + 7 * s)], BLOOD, max(2, int(2.8 * s)))  # kalung rantai darah
    for i in range(4):
        p.rect(hx + (12 + i * 1.2) * s, hy + (3.8 + i * 2.1) * s, 1.9 * s, 1.9 * s, IRON)
    if pose.get("hurt"):
        p.line([(cx - 6 * s, body_y - 11 * s), (cx + 2 * s, body_y + 7 * s)], BLOOD, 3)
    p.outline()
    if pose.get("dead", 0) > 0:
        small = p.im.resize((int(w * 0.86), int(h * 0.86)), Image.NEAREST)
        canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        canvas.alpha_composite(small, (int(w * 0.07), int(h * 0.14)))
        p.im = canvas.rotate(pose["dead"] * 76, resample=Image.NEAREST, center=(w / 2, h - 4 * s))
    return p.im

# ================= portrait tinta per tokoh (192x224) =================
# Bidang tinta kontras, bayang sepia keunguan, arsiran tangan 1px mengikuti
# pipi/kain, satu sisi menyatu gelap latar, rim amber lentera kiri.
INK_CFG = {
 "hero":    dict(skin=(204,160,120), coat=(74,50,34), panel=(120,40,42), gear="hat",
                 brow=2, mouth=0, gaze=-2, jaw=0.92),
 "sela":    dict(skin=(218,198,172), coat=(58,44,72), panel=(84,62,104), gear="hood_hair",
                 brow=-1, mouth=-1, gaze=-3, jaw=0.80, accent="crescent"),
 "prisoner":dict(skin=(186,142,104), coat=(96,84,64), panel=(70,60,44), gear="beard",
                 brow=3, mouth=1, gaze=2, jaw=1.02),
 "cultist": dict(skin=(218,198,172), coat=(84,30,34), panel=(56,20,24), gear="hood",
                 brow=1, mouth=-2, gaze=0, jaw=0.78, accent="sun"),
 "boss":    dict(skin=(216,201,165), coat=(40,34,50), panel=(96,28,32), gear="mask",
                 brow=4, mouth=2, gaze=-1, jaw=1.06, accent="medallion"),
 "sipir":   dict(skin=(172,126,92), coat=(66,70,80), panel=(120,40,42), gear="greathelm",
                 brow=2, mouth=0, gaze=-2, jaw=0.94),
 "wraith":  dict(skin=(178,186,214), coat=(52,60,88), panel=(38,44,68), gear="hollow",
                 brow=0, mouth=-1, gaze=0, jaw=0.76, accent="banner_dot"),
 "sela_wraith": dict(skin=(196,204,224), coat=(76,84,112), panel=(54,60,90), gear="veil",
                 brow=-2, mouth=-2, gaze=-2, jaw=0.78, accent="chain"),
}
def _sh(c, f): return tuple(max(0, min(255, int(v * f))) for v in c[:3]) + (255,)

def ink_portrait(name):
    if name == "guard":
        return v16.ink_portrait_guard()
    if name == "dog":
        im = Image.new("RGBA", (192, 224), (24, 20, 26, 255)); d = ImageDraw.Draw(im)
        d.polygon([(0, 0), (124, 0), (98, 224), (0, 224)], fill=(80, 72, 62, 255))
        for i in range(44):
            x = i * 5 - 40; d.line([(x, 224), (x + 66, 70)], fill=(56, 50, 44, 255), width=1)
        fr = dog17(192, 144, dict(jaw=0.6, arm=0.4))
        im.alpha_composite(fr.resize((240, 180), Image.NEAREST), (-26, 34))
        d = ImageDraw.Draw(im)
        for i in range(24):  # arsir bayang bawah rahang/badan
            y = 150 + i * 3; d.line([(96 + i, y), (104 + i, y + 4)], fill=(10, 9, 10, 255), width=1)
        d.line([(30, 96), (22, 150)], fill=(255, 211, 138, 255), width=2)
        return im
    cfg = INK_CFG[name]
    skin, coat, panel = cfg["skin"], cfg["coat"], cfg["panel"]
    im = Image.new("RGBA", (192, 224), (24, 20, 26, 255)); d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (118, 0), (94, 224), (0, 224)], fill=(86, 78, 68, 255))
    for i in range(46):
        x = i * 5 - 40; d.line([(x, 224), (x + 68, 62)], fill=(58, 52, 46, 255), width=1)
    # bahu/mantel: massa hitam kanan menyatu latar, sisi terang kiri, panel kain
    d.polygon([(14, 224), (32, 148), (78, 126), (130, 128), (170, 152), (186, 224)], fill=(17, 15, 19, 255))
    d.polygon([(78, 126), (106, 130), (98, 224), (50, 224), (38, 158)], fill=panel + (255,))
    d.polygon([(32, 148), (78, 126), (68, 224), (14, 224)], fill=_sh(coat, 1.15))
    d.polygon([(62, 124), (108, 122), (100, 152), (72, 154)], fill=_sh(coat, 0.62))  # kerah
    # leher + wajah dewasa: dahi/pipi terang, bayang sepia keunguan kanan
    jw = cfg["jaw"]
    d.polygon([(80, 102), (106, 102), (104, 132), (82, 132)], fill=_sh(skin, 0.62))
    fx0, fx1 = 96 - 34 * jw, 96 + 34 * jw
    face = [(fx0 + 4, 40), (92, 24), (fx1 - 6, 34), (fx1, 68), (fx1 - 10, 102), (96, 118), (fx0 + 12, 108), (fx0, 76)]
    d.polygon(face, fill=skin + (255,))
    d.polygon([(96, 26), (fx1 - 6, 34), (fx1, 68), (fx1 - 10, 102), (96, 118), (94, 70)],
              fill=(int(skin[0] * 0.60), int(skin[1] * 0.54), int(skin[2] * 0.56), 255))
    d.polygon([(fx0 + 4, 40), (92, 24), (94, 52), (fx0 + 10, 62), (fx0, 76)], fill=_sh(skin, 1.14))
    d.polygon([(fx0 + 6, 68), (88, 60), (90, 80), (fx0 + 10, 88)], fill=_sh(skin, 1.08))
    gear = cfg["gear"]
    if gear == "hat":  # topi sempit + syal merah kusam (hero, tanpa api)
        d.ellipse([fx0 - 18, 30, fx1 + 18, 48], fill=(44, 34, 26, 255))
        d.polygon([(fx0 + 6, 38), (fx0 + 12, 8), (fx1 - 12, 8), (fx1 - 6, 38)], fill=(58, 44, 32, 255))
        d.rectangle([fx0 + 8, 30, fx1 - 8, 40], fill=(120, 40, 42, 255))
        d.rectangle([fx1 - 16, 30, fx1 - 10, 40], fill=(206, 129, 54, 255))
        d.polygon([(70, 122), (122, 122), (110, 152), (80, 150)], fill=(120, 40, 42, 255))
        d.polygon([(70, 122), (96, 122), (90, 150), (80, 150)], fill=(150, 56, 54, 255))
    elif gear in ("hood_hair", "hood", "hollow", "veil"):
        hood = {"hood_hair": (44, 34, 56), "hood": (56, 22, 26),
                "hollow": (38, 44, 68), "veil": (92, 100, 130)}[gear]
        d.polygon([(fx0 - 12, 128), (fx0 - 8, 34), (98, 4), (fx1 + 8, 34), (fx1 + 12, 128),
                   (fx1 - 8, 58), (fx0 + 8, 58)], fill=hood + (255,))
        d.polygon([(fx0 - 12, 128), (fx0 - 8, 34), (84, 16), (fx0 + 8, 58)], fill=_sh(hood, 1.45))
        if gear == "hood":
            d.line([(fx0 - 6, 30), (fx1 + 6, 30)], fill=(206, 129, 54, 255), width=3)
        if gear == "hood_hair":
            for sg in (-1, 1):  # rambut panjang jatuh ke dada
                x = 96 + sg * 30
                d.polygon([(x - 7, 52), (x + 7, 52), (x + sg * 4, 150), (x - sg * 6, 142)], fill=(40, 30, 48, 255))
            d.ellipse([90, 2, 102, 14], fill=(206, 129, 54, 255))  # permata tudung
    elif gear == "beard":  # rambut liar + janggut panjang tahanan
        for i in range(9):
            x = fx0 + i * (fx1 - fx0) / 8
            d.polygon([(x - 6, 44), (x + 6, 44), (x + (7 if i % 2 else -7), 20 - (i % 3) * 4)], fill=(42, 34, 26, 255))
        d.ellipse([fx0, 22, fx1, 52], fill=(42, 34, 26, 255))
        d.polygon([(fx0 + 4, 80), (fx1 - 4, 80), (108, 168), (84, 168)], fill=(56, 46, 36, 255))
        for i in range(16):
            x = 78 + i * 2.4; d.line([(x, 96 + (i % 4) * 8), (x + 3, 118 + (i % 4) * 8)], fill=(30, 24, 18, 255), width=1)
    elif gear == "mask":  # topeng tulang + mahkota duri + surai gelap
        for sg in (-1, 1):
            x = 96 + sg * 34
            d.polygon([(x - sg * 8, 30), (x + sg * 16, 52), (x + sg * 10, 150), (x - sg * 12, 130)], fill=(26, 22, 30, 255))
        d.polygon(face, fill=(216, 201, 165, 255))
        d.polygon([(96, 26), (fx1 - 6, 34), (fx1, 68), (fx1 - 10, 102), (96, 118), (94, 70)], fill=(150, 136, 108, 255))
        for i, dx in enumerate((-26, -9, 9, 26)):
            d.polygon([(96 + dx - 5, 30), (96 + dx + 5, 30), (96 + dx, 30 - (30 if i in (1, 2) else 21))], fill=(52, 54, 62, 255))
        d.line([(fx1 - 8, 40), (fx1 - 20, 92)], fill=(120, 40, 42, 255), width=3)  # retak darah topeng
    elif gear == "greathelm":  # helm penuh sipir: celah mata + lubang napas
        d.polygon([(fx0 - 4, 14), (fx1 + 4, 14), (fx1, 126), (fx0, 126)], fill=(96, 100, 110, 255))
        d.polygon([(fx0 - 4, 14), (92, 14), (90, 126), (fx0, 126)], fill=(128, 132, 140, 255))
        d.rectangle([fx0 - 4, 14, fx1 + 4, 28], fill=(120, 40, 42, 255))
        d.rectangle([fx0 + 8, 58, fx1 - 8, 70], fill=(12, 11, 14, 255))
        for i in range(4):
            d.rectangle([80 + i * 11, 88, 85 + i * 11, 112], fill=(52, 54, 62, 255))
        d.polygon([(40, 150), (76, 132), (84, 224), (30, 224)], fill=(110, 114, 124, 255))  # pelat dada
    # mata/alas/mulut (selain helm penuh & hampa)
    brow, gaze = cfg["brow"], cfg["gaze"]
    if gear not in ("greathelm",):
        d.polygon([(fx0 + 8, 58 - brow), (90, 54 - brow), (90, 60 - brow), (fx0 + 9, 64 - brow)], fill=(20, 16, 14, 255))
        d.polygon([(102, 54 - brow), (fx1 - 8, 58 - brow), (fx1 - 9, 64 - brow), (102, 60 - brow)], fill=(20, 16, 14, 255))
        d.polygon([(fx0 + 10, 66), (88, 64), (86, 72), (fx0 + 12, 73)], fill=_sh(skin, 0.48))
        d.polygon([(104, 64), (fx1 - 10, 66), (fx1 - 12, 73), (106, 72)], fill=_sh(skin, 0.38))
        eye = (255, 211, 138, 255) if gear == "hollow" else (16, 12, 10, 255)
        d.ellipse([74 + gaze, 65, 82 + gaze, 72], fill=eye)
        d.ellipse([108 + gaze, 65, 115 + gaze, 72], fill=eye)
        if gear != "hollow":
            d.rectangle([75 + gaze, 65, 77 + gaze, 67], fill=(240, 230, 205, 255))
        # hidung pangkal terang, mulut garis patah + bibir bawah terang
        d.polygon([(93, 64), (99, 64), (97, 88), (89, 90)], fill=_sh(skin, 1.16))
        d.polygon([(87, 90), (99, 88), (101, 94), (89, 96)], fill=_sh(skin, 0.58))
        my = 104 + cfg["mouth"] * 2
        if gear == "mask":
            for i in range(5):
                d.line([(82 + i * 7, my), (82 + i * 7, my + 12)], fill=(20, 16, 14, 255), width=2)
        elif gear != "beard":
            d.line([(80, my), (94, my - 2), (106, my)], fill=(52, 32, 30, 255), width=3)
            d.polygon([(86, my + 3), (102, my + 2), (98, my + 7), (90, my + 7)], fill=_sh(skin, 1.05))
        d.polygon([(fx0 + 14, 108), (96, 118), (fx1 - 12, 102), (fx1 - 20, 120), (84, 124)], fill=_sh(skin, 0.52))
    if gear == "veil":  # kerudung tembus di atas wajah
        d.polygon([(fx0 + 2, 44), (fx1 - 2, 44), (fx1 - 8, 126), (fx0 + 8, 126)], fill=(198, 204, 224, 72))
        d.rectangle([72, 64, 82, 73], fill=(28, 32, 50, 255))
        d.rectangle([107, 64, 116, 73], fill=(28, 32, 50, 255))
    if gear == "hollow":
        d.ellipse([fx0 + 6, 46, fx1 - 6, 116], fill=(14, 16, 26, 255))
        d.rectangle([72, 66, 82, 75], fill=(255, 211, 138, 255))
        d.rectangle([108, 66, 117, 75], fill=(255, 211, 138, 255))
    # aksen identitas dada
    acc = cfg.get("accent")
    if acc == "crescent":
        d.ellipse([84, 150, 108, 174], fill=(255, 211, 138, 255))
        d.ellipse([92, 146, 112, 170], fill=panel + (255,))
        d.rectangle([110, 148, 115, 153], fill=(255, 211, 138, 255))
    elif acc == "sun":
        d.ellipse([84, 150, 108, 174], fill=(206, 129, 54, 255))
        d.ellipse([90, 156, 102, 168], fill=(120, 40, 42, 255))
        for a in range(8):
            x, y = 96 + math.cos(a * math.pi / 4) * 17, 162 + math.sin(a * math.pi / 4) * 17
            d.rectangle([x - 2, y - 2, x + 2, y + 2], fill=(206, 129, 54, 255))
    elif acc == "medallion":
        d.line([(76, 130), (96, 152)], fill=(133, 130, 123, 255), width=2)
        d.line([(116, 130), (96, 152)], fill=(133, 130, 123, 255), width=2)
        d.ellipse([84, 150, 108, 178], fill=(174, 58, 56, 255))
        d.ellipse([90, 157, 102, 171], fill=(214, 92, 80, 255))
    elif acc == "chain":
        for i in range(7):
            x = 66 + i * 10
            d.ellipse([x - 4, 156, x + 4, 164], outline=(133, 130, 123, 255), width=2)
    elif acc == "banner_dot":
        d.ellipse([88, 152, 104, 168], fill=(178, 186, 214, 255))
        d.rectangle([93, 157, 99, 163], fill=(255, 211, 138, 255))
    # arsiran tangan pipi kanan + bahu gelap silang + kain kiri
    for i in range(24):
        y = 72 + i * 2; x = 106 + int((y - 72) * 0.26)
        if y < 114: d.line([(x, y), (x + 6, y + 3)], fill=(64, 44, 42, 255), width=1)
    for i in range(28):
        y = 152 + i * 2.4; x = 130 + int(i * 0.9)
        d.line([(x, y), (x + 7, y + 4)], fill=(8, 8, 10, 255), width=1)
        if i % 2 == 0: d.line([(x + 7, y), (x, y + 5)], fill=(8, 8, 10, 255), width=1)
    for i in range(16):
        y = 160 + i * 3.6; d.line([(42, y), (50, y + 5)], fill=(14, 13, 16, 255), width=1)
    d.line([(fx0, 78), (fx0 + 6, 106)], fill=(255, 211, 138, 255), width=2)  # rim lentera
    d.line([(32, 150), (22, 212)], fill=(206, 129, 54, 255), width=2)
    return im

def game_portrait(name):
    """File game 288x360: bust tinta 192x224 diskala utuh (tanpa stretch)."""
    ink = ink_portrait(name)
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
        d.polygon([(cx, cy - 6), (cx + 6, cy), (cx, cy + 6), (cx - 6, cy)], fill=(206, 129, 54, 255))
    return im

# ================= props ruang sita + props lama diperbagus =================
def prop17(name):
    if name in ("meja_sita", "lemari_arsip", "jendela_jeruji"):
        p = Pen(96, 96)
        if name == "meja_sita":  # meja timbang bersegel: alas iso, kaki, timbangan
            p.poly([(6, 52), (48, 34), (90, 52), (48, 70)], (116, 90, 58, 255))
            p.poly([(6, 52), (48, 70), (48, 86), (6, 68)], (74, 56, 38, 255))
            p.poly([(90, 52), (48, 70), (48, 86), (90, 68)], (56, 42, 30, 255))
            p.poly([(14, 50), (48, 38), (48, 64), (14, 58)], (140, 110, 72, 255))
            for dx, dy in [(14, 66), (78, 66), (44, 82)]:
                p.rect(dx, dy, 6, 12, (44, 34, 24, 255))
            p.line([(48, 14), (48, 46)], IRON_D, 4)
            p.line([(22, 20), (74, 15)], IRON_D, 3)
            for dx, dy in [(22, 20), (74, 15)]:
                p.line([(dx, dy), (dx - 10, dy + 14)], IRON, 2)
                p.line([(dx, dy), (dx + 10, dy + 14)], IRON, 2)
                p.poly([(dx - 12, dy + 14), (dx + 12, dy + 14), (dx + 7, dy + 20), (dx - 7, dy + 20)], AMBER)
            p.ell(44, 8, 8, 8, AMBER_L)
            p.ell(62, 46, 14, 11, BLOOD_L)  # segel lilin
            p.ell(66, 49, 6, 5, BLOOD)
            p.rect(18, 46, 22, 9, BONE)     # berkas sitaan
            p.line([(20, 50), (38, 50)], BONE_D, 2)
            p.line([(12, 62), (30, 70)], (30, 24, 18, 255), 2)  # bekas seretan
        elif name == "lemari_arsip":  # lemari miring, laci, label, berkas miring
            p.poly([(22, 92), (30, 14), (74, 22), (70, 92)], (84, 64, 44, 255))
            p.poly([(30, 14), (74, 22), (80, 12), (38, 5)], (112, 86, 56, 255))
            p.poly([(22, 92), (30, 14), (44, 17), (40, 92)], (104, 80, 54, 255))
            for i in range(4):
                y = 28 + i * 16
                p.line([(29 - i, y), (72, y + 7)], (44, 32, 20, 255), 3)
                p.rect(46, y + 4, 16, 6, BONE_D)
                p.line([(49, y + 7), (59, y + 7)], (70, 60, 44, 255), 2)
                p.ell(64, y + 4, 5, 5, AMBER)
            p.poly([(70, 30), (84, 26), (86, 40), (72, 44)], BONE)  # berkas menyembul
            p.line([(74, 32), (83, 30)], BONE_D, 2)
        else:  # jendela tinggi berjeruji, cahaya pucat terpotong bayang
            p.rect(18, 4, 60, 88, (52, 50, 48, 255))
            p.rect(24, 10, 48, 76, (196, 186, 158, 255))
            p.poly([(24, 10), (48, 10), (34, 86), (24, 86)], (226, 214, 182, 255))
            for i in range(4):
                p.rect(30 + i * 12, 8, 5, 80, (26, 26, 30, 255))
            p.rect(22, 42, 52, 6, (26, 26, 30, 255))
            p.rect(14, 88, 68, 6, (86, 82, 74, 255))
            for i in range(5):  # retak bawah jendela
                p.line([(26 + i * 10, 92), (30 + i * 10, 95)], (30, 28, 26, 255), 2)
        p.outline()
        return p.im
    # props lama: volume + jahitan/plank/seam lebih jelas, palet sama
    base = v14.prop(name)  # 96x96
    d = ImageDraw.Draw(base)
    if name == "barrel":
        for x in (30, 48, 66): d.line([(x, 14), (x - 2, 84)], (62, 44, 28, 255), width=3)
        d.ellipse([24, 6, 72, 20], outline=(170, 128, 80, 255), width=3)
    elif name == "crate":
        d.rectangle([14, 20, 82, 84], outline=(60, 44, 26, 255), width=4)
        d.line([(14, 52), (82, 52)], (74, 54, 32, 255), width=4)
        d.rectangle([40, 44, 56, 60], fill=(150, 104, 44, 255))  # segel peti
    elif name == "bed":
        for i in range(4): d.line([(20 + i * 16, 48), (20 + i * 16, 66)], (120, 100, 76, 255), width=3)
        d.rectangle([12, 28, 34, 46], fill=(216, 201, 165, 255))
    elif name == "altar":
        d.rectangle([16, 58, 80, 66], fill=(120, 40, 42, 255))
        d.polygon([(48, 34), (56, 46), (48, 58), (40, 46)], fill=(206, 129, 54, 255))
    elif name == "torch":
        d.ellipse([34, 8, 62, 44], outline=(255, 170, 70, 160), width=3)
    elif name == "chains":
        d.ellipse([34, 78, 62, 94], outline=(133, 130, 123, 255), width=4)
    elif name == "bones":
        d.line([(18, 84), (78, 78)], (161, 140, 107, 255), width=4)
    return base

def floor_wall(name):
    im = Image.new("RGBA", (256, 256), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    rng = random.Random(17 if name == "floor_stone" else 23)
    if name == "floor_stone":
        for ry in range(4):
            for rx in range(4):
                x, y = rx * 64 + (16 if ry % 2 else 0) - 16, ry * 64
                tone = rng.choice([(48, 45, 40), (42, 40, 36), (54, 50, 44), (38, 36, 33)])
                d.rectangle([x + 2, y + 2, x + 62, y + 62], fill=tone + (255,))
                d.rectangle([x + 2, y + 2, x + 62, y + 8], fill=_sh(tone, 1.18))
                d.rectangle([x + 2, y + 54, x + 62, y + 62], fill=_sh(tone, 0.72))
        for _ in range(26):  # retak/noda jarang, bukan noise merata
            x, y = rng.randrange(256), rng.randrange(256)
            d.line([(x, y), (x + rng.randrange(-18, 18), y + rng.randrange(6, 20))], fill=(38, 36, 32, 255), width=2)
        for _ in range(14):
            x, y = rng.randrange(256), rng.randrange(256)
            d.ellipse([x, y, x + rng.randrange(10, 30), y + rng.randrange(5, 12)], fill=(52, 58, 42, 120))
    else:
        for ry in range(6):
            for rx in range(3):
                x, y = rx * 96 + (48 if ry % 2 else 0) - 48, ry * 44
                tone = rng.choice([(104, 100, 92), (94, 91, 84), (112, 107, 97), (86, 84, 78)])
                d.rectangle([x + 2, y + 2, x + 94, y + 42], fill=tone + (255,))
                d.rectangle([x + 2, y + 2, x + 94, y + 8], fill=_sh(tone, 1.16))
                d.rectangle([x + 2, y + 34, x + 94, y + 42], fill=_sh(tone, 0.68))
        for _ in range(18):
            x, y = rng.randrange(256), rng.randrange(200)
            d.line([(x, y), (x + rng.randrange(-10, 10), y + rng.randrange(14, 34))], fill=(48, 46, 42, 255), width=2)
        for _ in range(12):
            x, y = rng.randrange(256), rng.randrange(190, 250)
            d.ellipse([x, y, x + rng.randrange(12, 34), y + rng.randrange(6, 14)], fill=(58, 68, 44, 130))
    return im

ROSTER = ["hero", "sela", "guard", "prisoner", "cultist", "boss", "sipir",
          "wraith", "sela_wraith", "dog"]
REDRAW = ["sela", "prisoner", "cultist", "boss", "wraith", "sela_wraith", "dog"]

def main():
    v14.humanoid = humanoid; v14.dog = dog17
    qc = os.path.join(ROOT, "qc"); os.makedirs(qc, exist_ok=True)
    for name in REDRAW:
        fw, fh = (96, 72) if name == "dog" else (72, 96)
        im, frames = v14.sheet(name, fw, fh, v14.EXPLORE_ROWS)
        im.save(os.path.join(ART, name + "_explore_sheet.png"), optimize=True)
        v14.save_piskel(name + "_explore", frames, 10)
        bw, bh = (160, 120) if name == "dog" else (120, 160)
        im2, frames2 = v14.sheet(name, bw, bh, v14.BATTLE_ROWS)
        im2.save(os.path.join(ART, name + "_battle_sheet.png"), optimize=True)
        v14.save_piskel(name + "_battle", frames2, 10)
        print(name, "explore", im.size, len(frames), "battle", im2.size, len(frames2))
    # portrait tinta semua tokoh (file game + bust QC 192x224)
    busts = {}
    for name in ROSTER:
        po = game_portrait(name)
        po.save(os.path.join(ART, name + "_portrait.png"), optimize=True)
        v14.save_piskel(name + "_portrait", [po], 1)
        busts[name] = ink_portrait(name)
    strip_p = Image.new("RGBA", (192 * 5, 224 * 2), (24, 20, 26, 255))
    for i, name in enumerate(ROSTER):
        strip_p.alpha_composite(busts[name], ((i % 5) * 192, (i // 5) * 224))
    strip_p.save(os.path.join(qc, "portrait-tinta-roster.png"), optimize=True)
    # props + lantai/tembok + item segel identitas
    for n in ["altar", "barrel", "crate", "bed", "bones", "chains", "torch",
              "meja_sita", "lemari_arsip", "jendela_jeruji"]:
        im = prop17(n); im.save(os.path.join(ART, n + ".png"), optimize=True)
        v14.save_piskel(n, [im], 1)
    for n in ["floor_stone", "wall_stone"]:
        im = floor_wall(n); im.save(os.path.join(ART, n + ".png"), optimize=True)
        v14.save_piskel(n, [im], 1)
    for n in v14.ITEMS:
        im = v14.item(n); d = ImageDraw.Draw(im)
        d.polygon([(108, 96), (118, 106), (108, 116), (98, 106)], fill=AMBER)  # segel Tudor
        d.polygon([(108, 101), (113, 106), (108, 111), (103, 106)], fill=BLOOD)
        im.save(os.path.join(ART, "item_" + n + ".png"), optimize=True)
        v14.save_piskel("item_" + n, [im], 1)
    # strip siluet hitam seluruh roster: depan/samping/belakang tanpa senjata
    strip = Image.new("RGBA", (10 * 3 * 40 + 16, 64), (216, 201, 165, 255)); x = 8
    for name in ROSTER:
        for dirn in ("down", "right", "up"):
            if name == "dog":
                sp = dog17(96, 72, dict(jaw=0.25)).resize((64, 48), Image.NEAREST)
                cell = Image.new("RGBA", (36, 48), (0, 0, 0, 0)); cell.alpha_composite(sp, (-14, 0)); sp = cell
            else:
                sp = humanoid(name, 72, 96, dict(no_gear=True), dirn).resize((36, 48), Image.NEAREST)
            strip.alpha_composite(v16.silhouette(sp), (x, 8)); x += 40
    strip.save(os.path.join(qc, "siluet-roster-v17.png"), optimize=True)
    strip.resize((strip.width * 2, strip.height * 3), Image.NEAREST).save(
        os.path.join(qc, "siluet-roster-v17-besar.png"), optimize=True)
    # tiga alternatif siluet per tokoh sisa (dipilih = tengah)
    alts = {"sela": [dict(sho=0.85, stance=0.9), dict(), dict(sho=0.52, hem=1.25)],
            "prisoner": [dict(hunch=1.5, sho=0.9), dict(), dict(hunch=6.0, belly=3.0)],
            "cultist": [dict(sho=0.95, waist=0.8), dict(), dict(hem=1.35, torso=42)],
            "boss": [dict(sho=1.2, arm=1.2), dict(), dict(sho=1.7, belly=4.0)],
            "wraith": [dict(sho=1.0, hem=1.1), dict(), dict(sho=1.45, torso=44)],
            "sela_wraith": [dict(sho=0.8, hunch=1.5), dict(), dict(hem=1.4, hunch=4.5)]}
    alt_im = Image.new("RGBA", (3 * 44 + 16, 6 * 58 + 12), (216, 201, 165, 255))
    for r, name in enumerate(alts):
        for c, ov in enumerate(alts[name]):
            sp = humanoid(name, 72, 96, dict(no_gear=True), "down",
                          body_override=ov or None).resize((36, 48), Image.NEAREST)
            alt_im.alpha_composite(v16.silhouette(sp), (8 + c * 44, 6 + r * 58))
            if c == 1:
                ImageDraw.Draw(alt_im).rectangle([6 + c * 44, 4 + r * 58, 46 + c * 44, 56 + r * 58],
                                                 outline=(140, 44, 46, 255), width=2)
    alt_im.save(os.path.join(qc, "siluet-alternatif-v17.png"), optimize=True)
    # contact sheet roster: idle depan/samping/belakang + battle
    rows = []
    for name in ROSTER:
        row = Image.new("RGBA", (72 * 3 + 120, 160), (24, 22, 26, 255))
        if name == "dog":
            row.alpha_composite(dog17(192, 144, dict(jaw=0.4)), (0, 16))
            row.alpha_composite(dog17(160, 120, dict(jaw=0.9, lean=0.7, crouch=0.3)), (174, 40))
        else:
            for i, dirn in enumerate(("down", "right", "up")):
                row.alpha_composite(humanoid(name, 72, 96, dict(weapon=0.3), dirn), (i * 72, 64))
            row.alpha_composite(humanoid(name, 120, 160, dict(weapon=-0.6, lean=0.7, crouch=0.3), "right"), (216, 0))
        rows.append(row)
    contact = Image.new("RGBA", (336, 160 * len(rows)), (24, 22, 26, 255))
    for i, r in enumerate(rows):
        contact.alpha_composite(r, (0, i * 160))
    contact.save(os.path.join(qc, "contact-roster-v17.png"), optimize=True)
    contact.resize((336 * 2, 160 * len(rows) * 2), Image.NEAREST).save(
        os.path.join(qc, "contact-roster-v17-2x.png"), optimize=True)
    manifest = {"version": "v17", "actors": {}}
    for n in ROSTER:
        manifest["actors"][n] = {
            "explore_sheet": n + "_explore_sheet.png",
            "cell": [96, 72] if n == "dog" else [72, 96],
            "battle_sheet": n + "_battle_sheet.png",
            "battle_cell": [160, 120] if n == "dog" else [120, 160],
            "portrait": n + "_portrait.png", "portrait_ink": [192, 224],
            "body": v16.BODY.get(n, "anjing: badan horizontal kurus, rusuk, ekor sengat")}
    manifest["props_baru"] = ["meja_sita", "lemari_arsip", "jendela_jeruji"]
    json.dump(manifest, open(os.path.join(qc, "manifest-v17.json"), "w"), indent=1)
    print("portrait tinta + props + siluet + contact + manifest v17 selesai")

if __name__ == "__main__":
    main()
