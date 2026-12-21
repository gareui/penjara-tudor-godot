#!/usr/bin/env python3
"""v38 visual (siklus 5): Sipir Isolasi pose DARI NOL, portrait ekspresi
miniboss/elite/boss, poles hero/Sela/boss.

Audit v37: sheet Sipir Isolasi masih turunan pose sipir (tegak simetris,
perisai heater, rantai menjuntai) — hanya warna/kerak yang khas. V38
menggambar ulang dari skeleton sendiri: badan miring mendengar (kepala
menempel corong dengar di helm), bahu kiri anatomis turun, kuda-kuda lebar
satu kaki menyeret, perisai-pintu jeruji tertancap di lantai (bukan heater),
rantai melilit lengan bawah + kunci jeruji besar sebagai pemberat. Siluet
tidak tertukar dengan sipir biasa pada strip hitam.
Hero/Sela/boss digambar ulang dengan detail wajah/pakaian + pose idle/
serangan khas masing-masing, lalu poles kontras v37 diterapkan lagi agar
tidak mundur. Portrait waspada/lelah NYATA (alis/kelopak/grade, bukan tint
runtime saja) untuk miniboss (Sipir Sumur, Penakar), elite (penjaga,
anjing, pemuja), boss, Sipir Isolasi, hero, Sela.
Dimensi sheet/portrait/mask tidak berubah; save lama aman. Deterministik,
tanpa aset luar."""
import hashlib, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import draw_v34 as d34
from draw_v34 import C, mat, shade, Canvas
import draw_v37

ROOT = os.path.join(os.path.dirname(__file__), "..")
ART = os.path.join(ROOT, "assets/art")
MASK = os.path.join(ROOT, "assets/mask")
QC = os.path.join(ROOT, "qc/v38-after")
os.makedirs(QC, exist_ok=True)

def h2(x, y, s=0):
    return int(hashlib.md5(f"{x},{y},{s}".encode()).hexdigest()[:6], 16)

# ---------------- Sipir Isolasi: aktor baru dari nol ----------------
d34.ACTORS["sipir_isolasi"] = dict(
    sh=23, hip=16, hs=1.03, head=(12.5, 17), hunch=7, coat=34,
    coat_c="#54655c", accent="#7a2e26", skin="#b98a62", hair="#3a3f47",
    pants="#3d4742", gear="helm_isolasi", weapon="perisai_jeruji",
    armor=True, v38="isolasi")
d34.LIMBS["sipir_isolasi"] = d34.LIMBS["sipir"]
if "sipir_isolasi" not in d34.MASK_KINDS:
    d34.MASK_KINDS.append("sipir_isolasi")
for _n in ("hero", "sela", "boss"):
    d34.ACTORS[_n]["v38"] = _n

PATINA = mat("#7d968a")      # baja pucat berpatina garam
PATINA_D = mat("#54655c")
SALT = C("#eceade")
SALT_D = C("#c9c6b4")
BRASS = mat("#b08d3e")

_orig_head = d34.draw_head
_orig_weapon = d34.draw_weapon

def _helm_isolasi(cv, cfg, j, view, hurt=False):
    """Helm tinggi sempit miring mendengar: corong dengar kuningan di sisi
    kiri layar, satu mata pucat (kanan anatomis) menyala lelah, celah mata
    satunya gelap, kerak garam di mahkota, lelehan patina."""
    hx, hy = j["head"]
    hw, hh = cfg["head"]
    tilt = -3.0  # puncak helm miring ke corong dengar
    if view == "side":
        cv.poly([(hx - hw + tilt, hy - hh - 4), (hx + hw * 0.8 + tilt, hy - hh - 4),
                 (hx + hw, hy + hh * 0.7), (hx + hw * 0.4, hy + hh + 6),
                 (hx - hw * 0.8, hy + hh + 6), (hx - hw, hy + hh * 0.3)],
                PATINA[1], "kepala")
        cv.poly([(hx - hw + tilt, hy - hh - 4), (hx + tilt, hy - hh - 4),
                 (hx, hy + hh + 6), (hx - hw * 0.8, hy + hh + 6),
                 (hx - hw, hy + hh * 0.3)], PATINA[2], "kepala")
        cv.rect(hx + 2, hy - 4, hw * 0.72, 4.5, C("#0d0a10"), "kepala")
        cv.ellipse(hx + hw * 0.42, hy - 1.8, 2.1, 1.6, C("#e8e4c4"), "kepala")
        for i in range(3):
            cv.rect(hx + 4 + i * 5, hy + 7, 2.4, 10, PATINA[0], "kepala")
        # corong dengar profil
        cv.ellipse(hx - hw * 0.55, hy + 1, 6.5, 7.5, BRASS[1], "kepala")
        cv.ellipse(hx - hw * 0.55, hy + 1, 3.6, 4.4, C("#241a10"), "kepala")
        for dx in (-8, -2, 5):
            cv.poly([(hx + dx + tilt, hy - hh - 4), (hx + dx + 3 + tilt, hy - hh - 9),
                     (hx + dx + 6 + tilt, hy - hh - 4)], SALT, "kepala")
        return
    w = hw + 2.0
    # badan helm miring: tepi atas bergeser tilt, dasar tetap di leher
    cv.poly([(hx - w + tilt, hy - hh - 4), (hx + w + tilt, hy - hh - 4),
             (hx + w - 1, hy + hh + 6), (hx - w + 1, hy + hh + 6)],
            PATINA[1], "kepala")
    cv.poly([(hx - w + tilt, hy - hh - 4), (hx - 1 + tilt, hy - hh - 4),
             (hx - 1, hy + hh + 6), (hx - w + 1, hy + hh + 6)],
            PATINA[2], "kepala")
    cv.poly([(hx + w * 0.45 + tilt, hy - hh - 4), (hx + w + tilt, hy - hh - 4),
             (hx + w - 1, hy + hh + 6), (hx + w * 0.45, hy + hh + 6)],
            PATINA[0], "kepala")
    # kerak garam mahkota: gumpalan tak rata, bukan garis lurus
    for dx, dh in ((-w + 1, 5), (-w * 0.45, 8), (-2, 6), (w * 0.4, 9), (w - 4, 5)):
        cv.poly([(hx + dx + tilt, hy - hh - 3), (hx + dx + 3 + tilt, hy - hh - 3 - dh),
                 (hx + dx + 6.5 + tilt, hy - hh - 3)], SALT, "kepala")
        cv.poly([(hx + dx + 3 + tilt, hy - hh - 3 - dh),
                 (hx + dx + 6.5 + tilt, hy - hh - 3),
                 (hx + dx + 3 + tilt, hy - hh - 3)], SALT_D, "kepala")
    if view == "back":
        cv.line((hx + tilt * 0.5, hy - hh), (hx, hy + hh + 6), 2.2,
                PATINA[0], "kepala")
        for dx, dy in ((-8, -6), (6, 2), (-4, 10)):
            cv.ellipse(hx + dx, hy + dy, 3.2, 2.4, SALT_D, "kepala")
        return
    # celah mata asimetris: kiri layar bermata pucat, kanan gelap kosong
    cv.rect(hx - w + 2.5, hy - 4.5, w * 0.92, 5, C("#0d0a10"), "kepala")
    cv.rect(hx + 2.5, hy - 4.5, w * 0.78, 5, C("#0d0a10"), "kepala")
    cv.ellipse(hx - w * 0.48, hy - 2, 2.6, 1.9, C("#e8e4c4"), "kepala")
    cv.ellipse(hx - w * 0.48, hy - 2, 1.1, 1.1, C("#3a3428"), "kepala")
    # lubang napas kolom kanan + garis tengah miring
    for i in range(4):
        cv.rect(hx + 4.5, hy + 6 + i * 4.6, 2.6, 3.2, PATINA[0], "kepala")
    cv.line((hx + tilt, hy - hh - 4), (hx, hy + hh + 6), 2.2, PATINA[0], "kepala")
    # corong dengar: cincin kuningan besar sisi kiri layar
    ex, ey = hx - w - 2.5, hy + 2
    cv.ellipse(ex, ey, 7.5, 9, BRASS[1], "kepala")
    cv.ellipse(ex, ey, 5.2, 6.6, BRASS[2], "kepala")
    cv.ellipse(ex, ey, 3.2, 4.4, C("#241a10"), "kepala")
    cv.line((ex + 5, ey - 6), (hx - w + 3, hy - 8), 3, BRASS[0], "kepala")
    # lelehan patina + bintik garam
    for dx, ln in ((-w + 5, 14), (w - 6, 10)):
        cv.line((hx + dx, hy + 2), (hx + dx, hy + 2 + ln), 2.4,
                mat("#6e8a72")[1], "kepala")
    for dx, dy in ((-9, -12), (8, -14), (-11, 12), (10, 14)):
        cv.ellipse(hx + dx, hy + dy, 2.6, 2, SALT, "kepala")

def _detail_head(cv, cfg, j, view, hurt=False):
    """Detail wajah v38 hero/Sela/boss di atas gambar v34 (skala relatif
    hw/hh agar portrait besar ikut terbaca)."""
    hx, hy = j["head"]
    hw, hh = cfg["head"]
    who = cfg.get("v38")
    if view != "front":
        if who == "sela" and view == "side":
            hair = mat(cfg["hair"])
            for i in range(3):
                cv.line((hx - hw * 0.7 + i * 3, hy - hh * 0.4),
                        (hx - hw * 0.9 + i * 3, hy + hh + 16), 1.8,
                        hair[2], "kepala")
        return
    if who == "hero":
        # alis tegas + bekas luka pipi kiri layar + bayang rahang
        for sgn in (-1, 1):
            ex = hx + sgn * hw * 0.40
            cv.line((ex - hw * 0.34, hy - hh * 0.36),
                    (ex + hw * 0.34, hy - hh * 0.30), max(2.2, hw * 0.16),
                    mat(cfg["hair"])[0], "kepala")
        cv.line((hx - hw * 0.62, hy + hh * 0.08), (hx - hw * 0.40, hy + hh * 0.42),
                max(1.8, hw * 0.13), mat("#b98a7a")[2], "kepala")
        cv.line((hx - hw * 0.30, hy + hh * 0.78), (hx + hw * 0.30, hy + hh * 0.84),
                max(1.6, hw * 0.11), shade(mat(cfg["skin"])[1], 0.62), "kepala")
    elif who == "sela":
        # kilau rambut + jepit bulan kecil + bibir tegas
        hair = mat(cfg["hair"])
        for sgn in (-1, 1):
            for i in range(2):
                x = hx + sgn * (hw * 0.86 + i * hw * 0.16)
                cv.line((x, hy - hh * 0.55), (x + sgn * 1.5, hy + hh + 14),
                        max(1.6, hw * 0.12), hair[2], "kepala")
        cv.ellipse(hx + hw * 0.52, hy - hh * 0.78, hw * 0.20, hw * 0.20,
                   BRASS[2], "kepala")
        cv.ellipse(hx + hw * 0.60, hy - hh * 0.84, hw * 0.16, hw * 0.16,
                   hair[1], "kepala")
        cv.line((hx - hw * 0.26, hy + hh * 0.62), (hx + hw * 0.26, hy + hh * 0.62),
                max(1.8, hw * 0.13), mat("#8a4a52")[1], "kepala")
    elif who == "boss":
        # retak topeng dari mata ke rahang + mata merah lebih dalam
        cv.line((hx + hw * 0.40, hy + hh * 0.08), (hx + hw * 0.55, hy + hh * 0.45),
                max(1.8, hw * 0.13), mat("#77694f")[0], "topeng")
        cv.line((hx + hw * 0.55, hy + hh * 0.45), (hx + hw * 0.38, hy + hh * 0.72),
                max(1.6, hw * 0.11), mat("#77694f")[0], "topeng")
        cv.ellipse(hx + hw * 0.40, hy - hh * 0.02, hw * 0.13, hh * 0.13,
                   C("#ff5040"), "topeng")
        # garis perbatasan topeng dipertegas
        cv.line((hx, hy - hh), (hx, hy + hh), max(2.0, hw * 0.15),
                mat("#631c28")[1], "topeng")

def draw_head38(cv, cfg, j, view, hurt=False):
    if cfg.get("gear") == "helm_isolasi":
        _helm_isolasi(cv, cfg, j, view, hurt)
        return
    _orig_head(cv, cfg, j, view, hurt)
    _detail_head(cv, cfg, j, view, hurt)

def _perisai_jeruji(cv, cfg, j, ang, view):
    """Perisai-pintu jeruji tertancap lantai di tangan kanan anatomis
    (kiri layar) + rantai melilit lengan kiri anatomis berakhir kunci
    jeruji besar. Tag mask: perisai / rantai_borgol."""
    hr, hl, el = j["ha_r"], j["ha_l"], j["el_l"]
    # --- perisai pintu ---
    sx = hr[0] - 9
    top, bot = hr[1] - 38, min(154.0, hr[1] + 46)
    if view == "side":
        sx = hr[0] - 2
    cv.poly([(sx - 15, top), (sx + 15, top + 3), (sx + 14, bot),
             (sx - 14, bot)], PATINA_D[1], "perisai")
    cv.poly([(sx - 15, top), (sx - 3, top + 1), (sx - 3, bot),
             (sx - 14, bot)], PATINA[1], "perisai")
    # jeruji vertikal + palang horizontal (pintu sel, bukan heater)
    for i in range(4):
        x = sx - 10.5 + i * 7
        cv.line((x, top + 6), (x, bot - 6), 3.2, PATINA[0], "perisai")
        cv.line((x - 1, top + 6), (x - 1, bot - 6), 1.4, PATINA[2], "perisai")
    for fy in (0.30, 0.62):
        y = top + (bot - top) * fy
        cv.line((sx - 14, y), (sx + 14, y + 2), 4.4, PATINA_D[0], "perisai")
    # kerak garam tepi atas + cap segel + lubang kunci
    for dx, dh in ((-13, 5), (-6, 8), (2, 6), (9, 7)):
        cv.poly([(sx + dx, top + 2), (sx + dx + 3, top + 2 - dh),
                 (sx + dx + 6, top + 2)], SALT, "perisai")
    cy = top + (bot - top) * 0.46
    cv.ellipse(sx, cy, 8, 8, mat("#7a2e26")[1], "perisai")
    for a, b in [((sx, cy - 5), (sx + 5, cy)), ((sx + 5, cy), (sx, cy + 5)),
                 ((sx, cy + 5), (sx - 5, cy)), ((sx - 5, cy), (sx, cy - 5))]:
        cv.line(a, b, 2, C("#e8d7aa"), "perisai")
    cv.ellipse(sx, bot - 14, 3.4, 4.4, C("#14100e"), "perisai")
    # --- rantai lilit lengan + kunci pemberat ---
    for t in (0.25, 0.55, 0.85):
        x = el[0] + (hl[0] - el[0]) * t
        y = el[1] + (hl[1] - el[1]) * t
        cv.ellipse(x, y, 6.4, 5.2, mat("#8a8f99")[1], "rantai_borgol")
        cv.ellipse(x, y, 4.2, 3.2, mat(cfg["coat_c"])[0], "rantai_borgol")
    d = d34._dir(ang)
    swing = abs(ang) > 40  # serangan/jurus: rantai terayun penuh
    end = (hl[0] + d[0] * 36, hl[1] + d[1] * 36) if swing else \
        (hl[0] + 9, hl[1] + 27)
    d34.draw_chain(cv, hl, end, "rantai_borgol", sag=3 if swing else 7)
    # kunci jeruji besar di ujung rantai
    kx, ky = end
    cv.ellipse(kx, ky, 7, 7, BRASS[1], "rantai_borgol")
    cv.ellipse(kx, ky, 4, 4, C("#241a10"), "rantai_borgol")
    tip = (kx + d[0] * 17, ky + d[1] * 17) if swing else (kx + 3, ky + 18)
    cv.line((kx, ky), tip, 5, BRASS[2], "rantai_borgol")
    px, py = -d[1], d[0]
    cv.line((tip[0] - px * 1, tip[1] - py * 1),
            (tip[0] + px * 7, tip[1] + py * 7), 4.4, BRASS[1], "rantai_borgol")
    mid = (kx + (tip[0] - kx) * 0.68, ky + (tip[1] - ky) * 0.68)
    cv.line(mid, (mid[0] + px * 6, mid[1] + py * 6), 4, BRASS[1],
            "rantai_borgol")
    # bintik garam di rantai
    cv.ellipse(hl[0] + 4, hl[1] + 12, 2.2, 1.8, SALT, "rantai_borgol")

def draw_weapon38(cv, cfg, j, ang, view, dropped=False):
    if cfg.get("weapon") == "perisai_jeruji":
        _perisai_jeruji(cv, cfg, j, ang, view)
        return
    _orig_weapon(cv, cfg, j, ang, view, dropped)
    who = cfg.get("v38")
    hl, hr = j["ha_l"], j["ha_r"]
    if who == "hero":
        # kaca lentera lebih terang agar terbaca di gelap (tanpa halo)
        cv.ellipse(hr[0], hr[1] + 19, 6.5, 8.5, C("#ffe9b0"), "tangan_kanan")
    elif who == "sela":
        # untaian rantai kedua + pemberat bulan sabit
        d34.draw_chain(cv, hr, (hr[0] - 13, hr[1] + 22), "tangan_kanan", sag=6)
        cv.ellipse(hr[0] - 14, hr[1] + 27, 5.5, 5.5, BRASS[2], "tangan_kanan")
        cv.ellipse(hr[0] - 11.5, hr[1] + 25, 4.4, 4.4, mat(cfg["coat_c"])[1],
                    "tangan_kanan")
    elif who == "boss":
        # permata darah di gagang belati
        cv.ellipse(hl[0], hl[1], 3.6, 3.6, mat("#b02a30")[2], "tangan_kiri")
        cv.ellipse(hl[0] - 1, hl[1] - 1, 1.6, 1.6, C("#ff8a7a"), "tangan_kiri")

d34.draw_head = draw_head38
d34.draw_weapon = draw_weapon38

# ---------------- pose khas per aktor ----------------
def _add(pose, **kw):
    p = dict(pose)
    for k, v in kw.items():
        p[k] = p.get(k, 0) + v
    return p

def pose_mod(name, row, i, pose):
    if name == "sipir_isolasi":
        base = dict(lean=3, head_dx=-3, sh_l_dy=6, el_l_dy=3,
                    ha_r_dy=9, ank_r_dx=-6, ank_l_dx=7, knee_l_dx=3)
        if row == "idle":
            base["head_dx"] += [0, -1, 0, 1][i]
            base["ha_l_dy"] = [-7, -9, -10, -8][i]   # rantai diangkat pelan
            base["lean"] += [0, 0.6, 1.0, 0.4][i]    # mendengar makin miring
        elif row.startswith("walk"):
            base["ha_l_dy"] = -6
            base["ank_l_dy"] = 4                     # kaki kiri menyeret
            base["knee_l_dy"] = 2
        elif row == "attack":
            base["lean"] += 4
            base["ank_l_dx"] += 5                    # menerjang di balik pintu
            base["crouch"] = 2
        elif row == "skill":
            base["ha_l_dy"] = -10
            base["head_dy"] = -2
        return _add(pose, **base)
    if name == "hero":
        if row == "idle":
            return _add(pose, ha_r_dx=[0, 2, 3, 1][i], lean=[0, 0.4, 0, -0.4][i])
        if row == "attack":
            return _add(pose, crouch=1, lean=1)
    if name == "sela":
        if row == "idle":
            return _add(pose, head_dy=[0, -1, -2, -1][i],
                        ha_r_dy=[0, 2, 3, 1][i])
        if row == "skill":
            return _add(pose, head_dy=-2, lean=1)
    if name == "boss":
        if row == "idle":
            return _add(pose, crouch=[0, 1, 2, 1][i], lean=[0, 0.8, 1.4, 0.6][i],
                        head_dx=[0, 1, 2, 1][i])
        if row == "attack":
            return _add(pose, crouch=2, lean=2)
    return pose

def frame38(name, row, i, s):
    cfg = d34.ACTORS[name]
    if row == "idle":
        return d34.draw_humanoid(name, cfg, pose_mod(name, row, i, d34.pose_idle(i)),
                                 "front", s, ang=d34.WEAPON_ANG["idle"][i])
    if row == "walk_down":
        p = pose_mod(name, row, i, d34.pose_walk(i))
        p["hem_sway"] = [-3, 0, 3, 3, 0, -3][i]
        return d34.draw_humanoid(name, cfg, p, "front", s, ang=-8 + [-6, 0, 6][i % 3])
    if row == "walk_up":
        p = pose_mod(name, row, i, d34.pose_walk(i))
        p["hem_sway"] = [3, 0, -3, -3, 0, 3][i]
        return d34.draw_humanoid(name, cfg, p, "back", s, ang=-8)
    if row == "walk_side":
        return d34.draw_humanoid(name, cfg, pose_mod(name, row, i, d34.pose_walk(i, True)),
                                 "side", s, ang=-14 + [-8, 0, 8][i % 3])
    if row == "attack":
        return d34.draw_humanoid(name, cfg, pose_mod(name, row, i, d34.pose_attack(i)),
                                 "front", s, ang=d34.WEAPON_ANG["attack"][i])
    if row == "skill":
        return d34.draw_humanoid(name, cfg, pose_mod(name, row, i, d34.pose_skill(i)),
                                 "front", s, ang=d34.WEAPON_ANG["skill"][i],
                                 skill_fx=(i in (2, 3, 4)))
    if row == "hurt":
        return d34.draw_humanoid(name, cfg, pose_mod(name, row, i, d34.pose_hurt(i)),
                                 "front", s, ang=-20, hurt=True)
    if row == "death":
        if i >= 4:
            return d34.draw_lying(name, cfg, s, still=(i == 5))
        return d34.draw_humanoid(name, cfg, pose_mod(name, row, i, d34.pose_death(i)),
                                 "front", s, ang=[-40, -10, 10, 30][i], hurt=True)
    raise ValueError(row)

def build_sheet38(name, kind):
    rows = d34.EXPLORE_ROWS if kind == "explore" else d34.BATTLE_ROWS
    cw, ch = (144, 192) if kind == "explore" else (240, 320)
    s = cw / 120.0
    sheet = Image.new("RGBA", (cw * 6, ch * len(rows)), (0, 0, 0, 0))
    mask = Image.new("RGBA", sheet.size, (0, 0, 0, 0)) \
        if kind == "battle" and name in d34.MASK_KINDS else None
    for r, (row, count) in enumerate(rows):
        for i in range(count):
            img, m = frame38(name, row, i, s)
            sheet.paste(img, (i * cw, r * ch))
            if mask is not None and m is not None:
                mask.paste(m, (i * cw, r * ch))
    return sheet, mask

def salt_finish(path):
    """Material akhir Sipir Isolasi: baja biru-abu (armor generik v34)
    -> patina garam; kerak di tepi atas; bintik garam deterministik.
    Pose/siluet sudah dari nol — ini hanya bahan."""
    im = Image.open(path).convert("RGBA")
    px = im.load(); W, H = im.size
    for y in range(H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            if b > r + 10 and b >= g and r > 60:  # baja biru-abu armor/lengan
                lum = (r + g + b) / 3.0
                px[x, y] = (int(lum * 0.88), int(lum * 1.04 + 4),
                            int(lum * 0.92), a)
    src = im.copy(); sp = src.load()
    for y in range(H):
        for x in range(W):
            r, g, b, a = sp[x, y]
            if a == 0:
                continue
            lum = (r + g + b) / 3.0
            above = sp[x, y - 3][3] if y >= 3 else 0
            if above == 0 and lum > 70 and y % 320 < 270:
                px[x, y] = (236, 234, 220, a)
            elif lum > 100 and h2(x // 3, y // 3, 38) % 29 == 0:
                px[x, y] = (228, 226, 210, a)
    im.save(path)

# ---------------- portrait Sipir Isolasi dari nol ----------------
def portrait_isolasi():
    cv = Canvas(144, 180, 2)
    cv.rect(0, 0, 144, 180, C("#241e2a"))
    cv.poly([(0, 0), (62, 0), (34, 180), (0, 180)], C("#3a3230"))
    cv.poly([(8, 0), (44, 0), (24, 130), (4, 130)], C("#54483c"))
    for i in range(16):
        x = 96 + (i % 5) * 9
        cv.line((x, 58 + i * 7), (x + 16, 49 + i * 7), 1.6, C("#17131e"))
    cv.rect(0, 158, 144, 22, C("#17131e"))
    # bahu miring: kanan layar turun (beban rantai), armor patina
    cv.poly([(4, 180), (16, 138), (42, 120), (100, 128), (128, 146), (142, 180)],
            PATINA_D[1])
    cv.poly([(4, 180), (16, 138), (42, 120), (68, 124), (68, 180)], PATINA[1])
    cv.poly([(100, 128), (128, 146), (142, 180), (100, 180)], PATINA_D[0])
    for i in range(5):
        cv.line((30 + i * 9, 142 + i * 3), (22 + i * 9, 178), 2.2, PATINA_D[0])
    # pelat dada + cap segel + kerak bahu
    cv.poly([(44, 126), (98, 132), (94, 180), (48, 180)], PATINA[1])
    cv.poly([(44, 126), (68, 128), (68, 180), (48, 180)], PATINA[2])
    cv.line((71, 130), (71, 180), 3, PATINA[0])
    cv.ellipse(56, 152, 11, 11, mat("#7a2e26")[1])
    for a, b in [((56, 145), (62, 152)), ((62, 152), (56, 159)),
                 ((56, 159), (50, 152)), ((50, 152), (56, 145))]:
        cv.line(a, b, 2.4, C("#e8d7aa"))
    for dx, dy in ((24, 132), (38, 124), (112, 140), (124, 150)):
        cv.poly([(dx, dy), (dx + 4, dy - 6), (dx + 8, dy)], SALT)
    # cincin kunci jeruji besar kanan bawah
    kx, ky = 112, 152
    cv.ellipse(kx, ky, 13, 13, BRASS[1])
    cv.ellipse(kx, ky, 8, 8, PATINA_D[0])
    cv.line((kx + 8, ky + 10), (kx + 16, ky + 26), 5.5, BRASS[2])
    cv.line((kx + 16, ky + 26), (kx + 8, ky + 27), 5, BRASS[1])
    cv.line((kx + 13, ky + 20), (kx + 6, ky + 21), 4.6, BRASS[1])
    # helm besar miring mendengar
    cfg = dict(d34.ACTORS["sipir_isolasi"])
    cfg["head"] = (30, 38)
    _helm_isolasi(cv, cfg, {"head": (68, 66)}, "front")
    # portrait: corong dengar + mata pucat diperbesar agar terbaca HP
    cv.ellipse(30, 70, 11, 13, BRASS[1])
    cv.ellipse(30, 70, 7.5, 9.5, BRASS[2])
    cv.ellipse(30, 70, 4.4, 6.2, C("#241a10"))
    cv.ellipse(52, 64, 4.6, 3.2, C("#e8e4c4"))
    cv.ellipse(52, 64, 1.9, 1.9, C("#3a3428"))
    for dx, dh in ((40, 7), (56, 10), (74, 8), (90, 6)):
        cv.poly([(dx, 26), (dx + 5, 26 - dh), (dx + 10, 26)], SALT)
    cv.line((36, 40), (30, 96), 3, d34.RIM)
    return cv.finish(outline_w=0, rim=False)[0]

# ---------------- portrait ekspresi waspada/lelah ----------------
# posisi mata di berkas portrait 288x360 (kepala cx70 hy70 skala 2)
EYES = {
    "hero": [(114, 138), (166, 138)], "sela": [(114, 138), (166, 138)],
    "boss": [(114, 138), (166, 138)],
    "guard_elite": [(114, 138), (166, 138)],
    "cultist_elite": [(114, 138), (166, 138)],
    "penakar": [(114, 138), (166, 138)],
    "sipir_sumur": [(114, 136)], "sipir_isolasi": [(104, 128)],
    "dog_elite": [(108, 156), (184, 156)],
}
HELM = {"sipir_sumur", "sipir_isolasi"}

def expression(name, kind):
    """kind waspada/lelah: gambar ekspresi nyata di atas portrait dasar —
    alis V + kilau mata (waspada) / kelopak turun + kantung mata + grade
    dingin (lelah). Bentuk tengkorak/sisi luka tidak berubah."""
    im = Image.open(os.path.join(ART, f"{name}_portrait.png")).convert("RGBA")
    W, H = im.size
    px = im.load()
    for y in range(H):
        for x in range(W):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            if kind == "waspada":  # kontras naik, hangat tipis
                def st(v): return max(0, min(255, int(128 + (v - 128) * 1.12)))
                px[x, y] = (min(255, int(st(r) * 1.05)), st(g),
                            int(st(b) * 0.94), a)
            else:  # lelah: desaturasi + dingin + gelap
                lum = (r + g + b) / 3.0
                r = lum + (r - lum) * 0.72
                g = lum + (g - lum) * 0.78
                b = lum + (b - lum) * 0.9
                px[x, y] = (int(r * 0.86), int(g * 0.88), int(b * 0.98), a)
    d = ImageDraw.Draw(im)
    for (ex, ey) in EYES[name]:
        sgn = -1 if ex < 144 else 1
        if kind == "waspada":
            if name in HELM:
                d.ellipse([ex - 7, ey - 5, ex + 7, ey + 5], fill=(255, 211, 138, 255))
                d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(58, 40, 20, 255))
            else:
                # alis V turun ke tengah + kilau mata
                d.line([(ex - sgn * 16, ey - 20), (ex + sgn * 14, ey - 9)],
                       fill=(24, 16, 12, 255), width=7)
                d.ellipse([ex - 3, ey - 4, ex + 3, ey + 2],
                          fill=(255, 240, 200, 255))
        else:
            if name in HELM:
                d.rectangle([ex - 16, ey - 9, ex + 16, ey - 2],
                            fill=(40, 44, 40, 255))  # kelopak helm turun
                d.ellipse([ex - 4, ey + 1, ex + 4, ey + 5],
                          fill=(150, 148, 128, 255))
            else:
                # kelopak berat menutup separuh mata + kantung bawah mata
                d.polygon([(ex - 14, ey - 9), (ex + 14, ey - 9),
                           (ex + 12, ey - 2), (ex - 12, ey - 2)],
                          fill=(88, 66, 50, 255))
                d.arc([ex - 14, ey + 2, ex + 14, ey + 16], 15, 165,
                      fill=(52, 40, 44, 255), width=5)
    if kind == "lelah" and name not in HELM and name != "dog_elite":
        d.line([(126, 196), (154, 199)], fill=(52, 36, 32, 255), width=5)
    im.save(os.path.join(ART, f"{name}_portrait_{kind}.png"))
    return im

def main():
    report = {}
    # 1) Sipir Isolasi dari nol + hero/Sela/boss poles
    for name in ("sipir_isolasi", "hero", "sela", "boss"):
        for kind in ("explore", "battle"):
            sheet, mask = build_sheet38(name, kind)
            sp = os.path.join(ART, f"{name}_{kind}_sheet.png")
            sheet.save(sp)
            if mask is not None:
                mask.save(os.path.join(MASK, f"{name}_battle_mask.png"))
                sa = np.asarray(sheet)[:, :, 3] > 128
                ma = np.asarray(mask)[:, :, 3] > 128
                report[f"{name}_mask_alpha_eq"] = bool((sa == ma).all())
            if name == "sipir_isolasi":
                salt_finish(sp)
            draw_v37.polish(sp)
        print("sheet38", name)
    # 2) portrait dasar: isolasi dari nol, hero/Sela/boss gambar ulang
    portrait_isolasi().save(os.path.join(ART, "sipir_isolasi_portrait.png"))
    for name in ("hero", "sela", "boss"):
        d34.draw_portrait(name).save(os.path.join(ART, f"{name}_portrait.png"))
    print("portrait38 dasar")
    # 3) ekspresi waspada/lelah miniboss/elite/boss/isolasi/hero/Sela
    for name in ("sipir_sumur", "penakar", "guard_elite", "dog_elite",
                 "cultist_elite", "boss", "sipir_isolasi", "hero", "sela"):
        for kind in ("waspada", "lelah"):
            expression(name, kind)
        print("ekspresi38", name)
    # 4) contact sheet QC + strip siluet sipir vs isolasi
    cell = (250, 330)
    names = ["sipir_isolasi", "hero", "sela", "boss"]
    out = Image.new("RGB", (cell[0] * 4, cell[1] + 300), (26, 23, 33))
    d = ImageDraw.Draw(out)
    for idx, name in enumerate(names):
        im = Image.open(os.path.join(ART, f"{name}_battle_sheet.png"))
        idle = im.crop((0, 0, 240, 320))
        atk = im.crop((240 * 3, 320, 240 * 4, 640))
        x = idx * cell[0]
        out.paste(idle, (x + 5, 24), idle)
        d.text((x + 8, 6), f"{name} idle", fill=(240, 220, 170))
        atk.thumbnail((120, 160))
        out.paste(atk, (x + 125, 170), atk)
        pr = Image.open(os.path.join(ART, f"{name}_portrait.png"))
        pr.thumbnail((110, 138))
        out.paste(pr, (x + 8, 356), pr)
        for k_i, kind in enumerate(("waspada", "lelah")):
            e = Image.open(os.path.join(ART, f"{name}_portrait_{kind}.png"))
            e.thumbnail((82, 102))
            out.paste(e, (x + 124 + k_i * 86, 356), e)
            d.text((x + 124 + k_i * 86, 462), kind, fill=(240, 220, 170))
    out.save(os.path.join(QC, "aset-v38.png"))
    # siluet hitam: sipir lama vs isolasi baru (idle + attack)
    sil = Image.new("RGB", (520, 340), (216, 201, 165))
    d = ImageDraw.Draw(sil)
    for idx, (name, row, col) in enumerate(
            [("sipir", 0, 0), ("sipir_isolasi", 0, 0),
             ("sipir", 1, 3), ("sipir_isolasi", 1, 3)]):
        im = Image.open(os.path.join(ART, f"{name}_battle_sheet.png"))
        fr = im.crop((240 * col, 320 * row, 240 * col + 240, 320 * row + 320))
        a = np.asarray(fr)[:, :, 3] > 128
        s = Image.fromarray(np.where(
            a[:, :, None], np.array([0, 0, 0, 255], np.uint8),
            np.array([216, 201, 165, 255], np.uint8)).astype(np.uint8), "RGBA")
        s.thumbnail((120, 160))
        x, y = (idx % 2) * 260 + 60, (idx // 2) * 170 + 8
        sil.paste(s, (x, y))
        d.text((x, y + 162), name + (" attack" if row else " idle"),
               fill=(20, 16, 12))
    sil.save(os.path.join(QC, "siluet-v38.png"))
    # grid ekspresi miniboss/elite
    grid_names = ["sipir_sumur", "penakar", "guard_elite", "dog_elite",
                  "cultist_elite", "boss"]
    grid = Image.new("RGB", (3 * 300, 2 * 210), (26, 23, 33))
    d = ImageDraw.Draw(grid)
    for idx, name in enumerate(grid_names):
        x, y = (idx % 3) * 300, (idx // 3) * 210
        for k_i, suf in enumerate(("", "_waspada", "_lelah")):
            e = Image.open(os.path.join(ART, f"{name}_portrait{suf}.png"))
            e.thumbnail((92, 115))
            grid.paste(e, (x + 6 + k_i * 98, y + 24), e)
        d.text((x + 8, y + 6), name + " netral/waspada/lelah",
               fill=(240, 220, 170))
    grid.save(os.path.join(QC, "ekspresi-v38.png"))
    print("v38 art ok", report)

if __name__ == "__main__":
    main()
