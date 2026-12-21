#!/usr/bin/env python3
"""Penjara Tudor v34: OVERHAUL visual karakter (gambar ulang total).

Audit v33 (screenshot + contact sheet):
- Semua aktor template mantel persegi yang sama: kepala kecil tanpa wajah
  terbaca, lengan menyatu ke torso (tanpa ruang negatif), kaki blok hitam
  pendek, senjata mungil, anjing persegi panjang, wraith kupu-kupu.
- Portrait vektor datar: separuh torso hitam polos, wajah polygon kaku,
  bingkai ganda (bingkai di gambar + bingkai UI).
- Outline runtime 4 salinan offset 3px membuat blob hitam memakan detail
  (diperbaiki di main.gd v34: offset 2px alpha rendah, outline dibakar
  1px di sprite + rim amber sisi lentera).

Metode v34 (bukan warp v31): tiap aktor digambar ulang dari skeleton pose
dengan proporsi sendiri (lebar bahu/pinggul, tinggi, bungkuk, ukuran
kepala, panjang mantel) + kostum/aksesori/senjata besar khas peran.
Kepala ~20% tinggi badan, wajah bidang terang di bawah alis gelap, lengan
menekuk menjauhi torso (ruang negatif), mantel terbuka memperlihatkan
kaki melangkah + sepatu bot, shading 3-4 nilai per bahan, cahaya kiri.
Animasi frame-by-frame: idle 4, jalan bawah/atas/samping 6, serangan 6
(antisipasi-ayun-kontak-ikut-recover), jurus 6, kena 3, mati 6
(tersentak-lutut ambruk-berlutut-jatuh-rebah-diam, senjata terlepas).
Mask battle digambar dari tag bagian yang sama dengan sprite (alpha mask
== alpha sprite persis, R=(indeks limb+1)*24 urutan _limb_defs main.gd).
Portrait bust tinta digambar ulang: kepala besar 3/4, bidang wajah,
arsiran terbatas, bahu berkostum, tanpa bingkai gambar (UI yang membingkai).
Dimensi sheet/portrait/mask TIDAK berubah; save lama aman.
"""
import base64, io, json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, "assets", "art")
MASK = os.path.join(ROOT, "assets", "mask")
PISKEL = os.path.join(ROOT, "assets", "piskel")
QC = os.path.join(ROOT, "qc")

def C(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (255,)

def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c[:3]) + (255,)

def mat(mid, dark_f=0.52, light_f=1.22):
    m = C(mid)
    return (shade(m, dark_f), m, shade(m, light_f))

OUTLINE = C("#0d0a10")
RIM = C("#e8a34e")

# urutan limb = _limb_defs() di scripts/main.gd (kind dasar)
LIMBS = {
    "guard": ["kepala", "torso", "tangan_kanan", "tangan_kiri", "kaki_kanan",
              "kaki_kiri", "gelang_kunci"],
    "cultist": ["kepala", "torso", "tangan_kanan", "tangan_kiri", "kaki_kanan",
                "kaki_kiri", "lentera_lilin"],
    "boss": ["kepala", "torso", "tangan_kanan", "tangan_kiri", "kaki_kanan",
             "kaki_kiri", "topeng"],
    "sipir": ["kepala", "torso", "tangan_kanan", "tangan_kiri", "kaki_kanan",
              "kaki_kiri", "perisai", "rantai_borgol"],
    "wraith": ["kepala", "torso", "tangan_kanan", "tangan_kiri", "kaki_kanan",
               "kaki_kiri", "sayap_kabut", "panji"],
    "sela_wraith": ["kepala", "torso", "tangan_kanan", "tangan_kiri",
                    "kaki_kanan", "kaki_kiri", "rantai", "kerudung"],
    "sipir_sumur": ["kepala", "torso", "tangan_kanan", "tangan_kiri",
                    "kaki_kanan", "kaki_kiri", "ember_sumur", "rantai_basah"],
    "penakar": ["kepala", "torso", "tangan_kanan", "tangan_kiri", "kaki_kanan",
                "kaki_kiri", "rahang_ukur", "gulungan_rantai"],
    "dog": ["kepala", "rahang", "torso", "kaki_depan_kanan", "kaki_depan_kiri",
            "kaki_belakang_kanan", "kaki_belakang_kiri", "ekor_sengat"],
}
BASE = {"guard_elite": "guard", "cultist_elite": "cultist", "dog_elite": "dog"}
MASK_KINDS = ["guard", "cultist", "boss", "sipir", "wraith", "sela_wraith",
              "dog", "sipir_sumur", "penakar", "guard_elite",
              "cultist_elite", "dog_elite"]

class Canvas:
    """Kanvas desain (koordinat logis) -> file px via skala s. Tiap primitif
    membawa tag bagian tubuh untuk mask."""
    def __init__(self, w, h, s, parts=None):
        self.w, self.h, self.s = w, h, s
        self.img = Image.new("RGBA", (round(w * s), round(h * s)), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)
        self.parts = parts or []
        self.mask = Image.new("L", self.img.size, 0) if parts else None
        self.md = ImageDraw.Draw(self.mask) if parts else None

    def _p(self, pts):
        return [(x * self.s, y * self.s) for x, y in pts]

    def _tag(self, pts, part):
        if self.md is not None and part in self.parts:
            self.md.polygon(self._p(pts), fill=self.parts.index(part) + 1)

    def poly(self, pts, color, part="torso"):
        self.d.polygon(self._p(pts), fill=color)
        self._tag(pts, part)

    def rect(self, x, y, w, h, color, part="torso"):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color, part)

    def ellipse(self, cx, cy, rx, ry, color, part="torso"):
        self.d.ellipse([(cx - rx) * self.s, (cy - ry) * self.s,
                        (cx + rx) * self.s, (cy + ry) * self.s], fill=color)
        if self.md is not None and part in self.parts:
            self.md.ellipse([(cx - rx) * self.s, (cy - ry) * self.s,
                             (cx + rx) * self.s, (cy + ry) * self.s],
                            fill=self.parts.index(part) + 1)

    def line(self, p1, p2, w, color, part="torso"):
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        ln = max(0.001, math.hypot(dx, dy))
        nx, ny = -dy / ln * w / 2, dx / ln * w / 2
        self.poly([(p1[0] + nx, p1[1] + ny), (p2[0] + nx, p2[1] + ny),
                   (p2[0] - nx, p2[1] - ny), (p1[0] - nx, p1[1] - ny)],
                  color, part)
        self.ellipse(p1[0], p1[1], w / 2, w / 2, color, part)
        self.ellipse(p2[0], p2[1], w / 2, w / 2, color, part)

    def seg(self, p1, p2, w1, w2, material, part="torso", dark_side=1):
        """Segmen anggota bervolume: bidang terang kiri, tengah, gelap kanan."""
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        ln = max(0.001, math.hypot(dx, dy))
        nx, ny = -dy / ln, dx / ln
        if nx * dark_side < 0:
            nx, ny = -nx, -ny  # normal menunjuk sisi gelap (kanan layar)
        def quad(a, b):
            return [(p1[0] + nx * w1 * a, p1[1] + ny * w1 * a),
                    (p2[0] + nx * w2 * a, p2[1] + ny * w2 * a),
                    (p2[0] + nx * w2 * b, p2[1] + ny * w2 * b),
                    (p1[0] + nx * w1 * b, p1[1] + ny * w1 * b)]
        self.poly(quad(-0.5, 0.5), material[1], part)
        self.poly(quad(-0.5, -0.08), material[2], part)   # terang sisi lentera
        self.poly(quad(0.22, 0.5), material[0], part)     # gelap sisi jauh
        self.ellipse(p1[0], p1[1], w1 * 0.48, w1 * 0.48, material[1], part)
        self.ellipse(p2[0], p2[1], w2 * 0.48, w2 * 0.48, material[1], part)

    def finish(self, outline_w=1.5, rim=True):
        """Outline bakar 1px logis + rim amber sisi kiri-atas. Mask ikut
        melebar ke piksel outline dengan bagian terdekat (urutan prioritas
        kepala/anggota sebelum torso) agar alpha mask == alpha sprite."""
        a = np.asarray(self.img)[:, :, 3] > 128
        r = max(1, round(outline_w * self.s / 2))
        dil = a.copy()
        for _ in range(r):
            d = dil.copy()
            d[1:, :] |= dil[:-1, :]; d[:-1, :] |= dil[1:, :]
            d[:, 1:] |= dil[:, :-1]; d[:, :-1] |= dil[:, 1:]
            dil = d
        out = np.zeros((*a.shape, 4), np.uint8)
        out[dil] = OUTLINE
        src = np.asarray(self.img)
        out[a] = src[a]
        if rim:
            left = np.zeros_like(a); left[:, 1:] = a[:, :-1]
            up = np.zeros_like(a); up[1:, :] = a[:-1, :]
            edge = a & (~left | ~up)
            ys = np.arange(a.shape[0])[:, None]
            edge &= ys < a.shape[0] * 0.72
            warm = np.array([232, 163, 78], np.float32)
            px = out[:, :, :3].astype(np.float32)
            px[edge] = px[edge] * 0.45 + warm * 0.55
            out[:, :, :3] = np.clip(px, 0, 255).astype(np.uint8)
        img = Image.fromarray(out, "RGBA")
        mask = None
        if self.mask is not None:
            m = np.asarray(self.mask).copy()
            # lebarkan tag ke outline: prioritas bagian kecil dulu
            order = sorted(range(1, len(self.parts) + 1),
                           key=lambda i: 1 if self.parts[i - 1] == "torso" else 0)
            for _ in range(r + 1):
                for idx in order:
                    cur = m == idx
                    d = cur.copy()
                    d[1:, :] |= cur[:-1, :]; d[:-1, :] |= cur[1:, :]
                    d[:, 1:] |= cur[:, :-1]; d[:, :-1] |= cur[:, 1:]
                    m[d & (m == 0) & dil] = idx
            m[~dil] = 0
            m[dil & (m == 0)] = self.parts.index("torso") + 1 \
                if "torso" in self.parts else 1
            rgb = np.zeros((*a.shape, 4), np.uint8)
            for i in range(1, len(self.parts) + 1):
                sel = m == i
                rgb[sel] = (i * 24, (i * 67) % 256, (i * 131) % 256, 255)
            mask = Image.fromarray(rgb, "RGBA")
        return img, mask

# ---------------- konfigurasi aktor ----------------
# sh/hip = setengah lebar bahu/pinggul (logis, sel battle 120x160),
# hs = skala tinggi, hunch = bungkuk (kepala/bahu turun+maju)
ACTORS = {
    "hero": dict(sh=21, hip=13, hs=1.0, head=(13, 15), hunch=2, coat=30,
                 coat_c="#5a3f27", accent="#8f2f24", skin="#c9976b",
                 hair="#3a2a1c", pants="#3c3630", gear="hat_brim",
                 weapon="lantern_knife", scarf=True, satchel=True),
    "sela": dict(sh=17, hip=13, hs=0.94, head=(12, 14), hunch=1, coat=38,
                 coat_c="#40305c", accent="#b08d3e", skin="#d8b28c",
                 hair="#3a2c50", pants="#33284a", gear="long_hair",
                 weapon="chain_knife", pendant="crescent"),
    "guard": dict(sh=24, hip=14, hs=1.0, head=(13, 15), hunch=0, coat=24,
                  coat_c="#3a4459", accent="#b08d3e", skin="#c9976b",
                  hair="#2c2c34", pants="#333a4a", gear="cap",
                  weapon="baton_key", epaulette=True),
    "guard_elite": dict(sh=27, hip=15, hs=1.04, head=(13, 15), hunch=0, coat=26,
                        coat_c="#333f55", accent="#8f2f24", skin="#bd8a5e",
                        hair="#23232c", pants="#2e3648", gear="crest",
                        weapon="sword_key", pauldron=True, sash=True),
    "sipir": dict(sh=28, hip=15, hs=1.05, head=(14, 16), hunch=0, coat=20,
                  coat_c="#7d8593", accent="#8f2f24", skin="#c9976b",
                  hair="#3a3f47", pants="#454b57", gear="great_helm",
                  weapon="shield_chain", armor=True),
    "sipir_sumur": dict(sh=26, hip=16, hs=1.03, head=(14, 17), hunch=3, coat=28,
                        coat_c="#44584c", accent="#7a9a5a", skin="#b98a62",
                        hair="#2e3a33", pants="#37423a", gear="bucket_helm",
                        weapon="bucket_chain", coil="rantai_basah"),
    "penakar": dict(sh=31, hip=15, hs=0.98, head=(13, 14), hunch=4, coat=22,
                    coat_c="#7a5c38", accent="#8f2f24", skin="#c9976b",
                    hair="#5a4630", pants="#4a3a28", gear="bald",
                    weapon="caliper", apron=True, coil="gulungan_rantai",
                    beard=True, monocle=True),
    "prisoner": dict(sh=19, hip=12, hs=0.92, head=(12, 14), hunch=9, coat=26,
                     coat_c="#77694f", accent="#5c4f38", skin="#b98a62",
                     hair="#33291d", pants="#6b5f47", gear="messy",
                     weapon="shackles", beard=True, ragged=True),
    "cultist": dict(sh=19, hip=13, hs=0.98, head=(12, 15), hunch=5, coat=44,
                    coat_c="#5a1f2a", accent="#b08d3e", skin="#e3d3b8",
                    hair="#4a1822", pants="#4a1c26", gear="hood",
                    weapon="lantern", mask_face=True, pendant="sun"),
    "cultist_elite": dict(sh=20, hip=13, hs=1.06, head=(12, 15), hunch=2, coat=46,
                          coat_c="#631c28", accent="#c49a42", skin="#e3d3b8",
                          hair="#571624", pants="#521a26", gear="hood_point",
                          weapon="cage_lantern", mask_face=True, pendant="sun_big"),
    "boss": dict(sh=25, hip=14, hs=1.10, head=(13, 16), hunch=1, coat=40,
                 coat_c="#2e2542", accent="#b02a30", skin="#e3d3b8",
                 hair="#1d1830", pants="#2a2338", gear="crown",
                 weapon="dagger", mask_split=True, cape=True, pendant="medal"),
    "wraith": dict(sh=20, hip=12, hs=1.08, head=(12, 15), hunch=6, coat=52,
                   coat_c="#3e4c6b", accent="#8fb0d8", skin="#141824",
                   hair="#2c3a57", pants="#3a4a68", gear="hood_dark",
                   weapon="red_lantern", wings=True, ghost=True),
    "sela_wraith": dict(sh=16, hip=12, hs=0.98, head=(12, 14), hunch=3, coat=48,
                        coat_c="#8b96b5", accent="#c9d4ea", skin="#dfe6f2",
                        hair="#aeb9d4", pants="#77839f", gear="veil",
                        weapon="chains", ghost=True),
}
DOGS = {
    "dog": dict(coat_c="#5c4a38", accent="#8f2f24", elite=False),
    "dog_elite": dict(coat_c="#4c3e30", accent="#b08d3e", elite=True),
}

# ---------------- skeleton & pose ----------------
def skeleton(cfg, pose):
    """Sendi pose depan/belakang. pose: dict penyesuai dari generator frame."""
    cx, ground = 60.0, 156.0
    hs = cfg["hs"]
    def Y(y):
        return ground - (ground - y) * hs + pose.get("dy", 0)
    lean = pose.get("lean", 0) + cfg["hunch"] * 0.4
    crouch = pose.get("crouch", 0)
    sh, hip = cfg["sh"], cfg["hip"]
    j = {}
    j["hip_c"] = (cx + pose.get("hip_dx", 0), Y(102) + crouch * 0.6)
    j["waist"] = (cx + lean * 0.4, Y(90) + crouch * 0.8)
    j["chest"] = (cx + lean * 0.8, Y(64) + crouch)
    j["neck"] = (cx + lean, Y(50) + crouch + cfg["hunch"] * 0.5)
    j["head"] = (cx + lean + pose.get("head_dx", 0),
                 Y(33) + crouch + cfg["hunch"] * 0.7 + pose.get("head_dy", 0))
    for side, sgn in (("r", -1), ("l", 1)):  # r = kanan anatomis = kiri layar
        j[f"sh_{side}"] = (cx + lean * 0.8 + sgn * sh, Y(56) + crouch +
                           pose.get(f"sh_{side}_dy", 0))
        j[f"el_{side}"] = (cx + sgn * (sh + 13) + pose.get(f"el_{side}_dx", 0),
                           Y(84) + crouch * 0.7 + pose.get(f"el_{side}_dy", 0))
        j[f"ha_{side}"] = (cx + sgn * (sh + 3) + pose.get(f"ha_{side}_dx", 0),
                           Y(110) + crouch * 0.5 + pose.get(f"ha_{side}_dy", 0))
        j[f"hip_{side}"] = (cx + sgn * hip * 0.72, Y(104) + crouch * 0.6)
        j[f"knee_{side}"] = (cx + sgn * hip * 0.8 + pose.get(f"knee_{side}_dx", 0),
                             Y(130) + pose.get(f"knee_{side}_dy", 0))
        j[f"ank_{side}"] = (cx + sgn * hip * 0.95 + pose.get(f"ank_{side}_dx", 0),
                            Y(151) + pose.get(f"ank_{side}_dy", 0))
    j["ground"] = ground
    return j

def pose_idle(i):
    dy = [0, -1, -2, -1][i]
    return dict(dy=dy, ha_r_dy=[0, -1, -2, -1][i], ha_l_dy=[0, 1, 0, -1][i],
                head_dy=[0, 0, -1, 0][i], lean=[0, 0.5, 1, 0.5][i])

def pose_walk(i, side_view=False):
    # 6 frame: kontak-r, terima, lintasan, kontak-l, terima, lintasan
    ph = i / 6.0 * math.tau
    s, c = math.sin(ph), math.cos(ph)
    if side_view:
        return dict(dy=-abs(c) * 2, lean=3,
                    ank_r_dx=-20 * s, ank_r_dy=-max(0, c) * 7,
                    knee_r_dx=-13 * s + 3, knee_r_dy=-max(0, c) * 4,
                    ank_l_dx=20 * s, ank_l_dy=-max(0, -c) * 7,
                    knee_l_dx=13 * s + 3, knee_l_dy=-max(0, -c) * 4,
                    ha_r_dx=12 * s, ha_l_dx=-12 * s,
                    el_r_dx=8 * s, el_l_dx=-8 * s)
    return dict(dy=-abs(c) * 2,
                ank_r_dy=-max(0, s) * 9, knee_r_dy=-max(0, s) * 5,
                knee_r_dx=-max(0, s) * 3,
                ank_l_dy=-max(0, -s) * 9, knee_l_dy=-max(0, -s) * 5,
                knee_l_dx=max(0, -s) * 3,
                ha_r_dy=4 * s, ha_l_dy=-4 * s, hip_dx=2 * c, lean=1.5 * c)

def pose_attack(i):
    # senjata di tangan kiri layar (ha_l): antisipasi naik -> tebas turun
    seq = [
        dict(lean=-3, crouch=2, el_l_dx=6, el_l_dy=-16, ha_l_dx=10, ha_l_dy=-38,
             ha_r_dx=-6, ha_r_dy=4, ank_l_dx=4, head_dx=2),
        dict(lean=-2, crouch=1, el_l_dx=10, el_l_dy=-26, ha_l_dx=16, ha_l_dy=-52,
             ha_r_dx=-8, ha_r_dy=2, ank_l_dx=6, head_dx=2),
        dict(lean=2, crouch=3, el_l_dx=16, el_l_dy=-14, ha_l_dx=24, ha_l_dy=-30,
             ha_r_dx=-10, ha_r_dy=-2, ank_l_dx=10, knee_l_dx=4, head_dx=3),
        dict(lean=5, crouch=5, el_l_dx=18, el_l_dy=2, ha_l_dx=26, ha_l_dy=8,
             ha_r_dx=-12, ha_r_dy=-6, ank_l_dx=13, knee_l_dx=6, head_dx=4,
             head_dy=2),
        dict(lean=4, crouch=6, el_l_dx=14, el_l_dy=10, ha_l_dx=20, ha_l_dy=20,
             ha_r_dx=-10, ha_r_dy=-4, ank_l_dx=12, head_dx=3, head_dy=3),
        dict(lean=1, crouch=2, el_l_dx=6, el_l_dy=2, ha_l_dx=8, ha_l_dy=4,
             ha_r_dx=-4, ha_r_dy=0, ank_l_dx=6, head_dx=1),
    ]
    return seq[i]

WEAPON_ANG = {  # derajat dari vertikal bawah, + = miring kanan layar
    "attack": [-150, -175, -95, -25, 15, -10],
    "skill": [-20, -60, -120, -160, -150, -40],
    "idle": [-8, -8, -8, -8],
}

def pose_skill(i):
    seq = [
        dict(crouch=3, lean=-1, el_l_dy=-8, ha_l_dy=-18, el_r_dy=-6, ha_r_dy=-14),
        dict(crouch=1, lean=0, el_l_dy=-20, ha_l_dy=-40, el_r_dy=-16, ha_r_dy=-34,
             head_dy=-2),
        dict(crouch=0, lean=1, el_l_dy=-28, ha_l_dy=-54, el_r_dy=-24, ha_r_dy=-46,
             head_dy=-3, dy=-1),
        dict(crouch=2, lean=3, el_l_dx=14, el_l_dy=-20, ha_l_dx=24, ha_l_dy=-38,
             el_r_dy=-18, ha_r_dy=-30, head_dy=-2),
        dict(crouch=4, lean=4, el_l_dx=16, el_l_dy=-8, ha_l_dx=26, ha_l_dy=-16,
             el_r_dy=-10, ha_r_dy=-18, head_dy=0),
        dict(crouch=2, lean=1, el_l_dy=-4, ha_l_dy=-8, el_r_dy=-4, ha_r_dy=-8),
    ]
    return seq[i]

def pose_hurt(i):
    seq = [
        dict(lean=-6, crouch=3, head_dx=-4, head_dy=3, ha_r_dy=-16, ha_l_dy=-10,
             el_r_dy=-10, ank_r_dx=-5),
        dict(lean=-4, crouch=6, head_dx=-3, head_dy=5, ha_r_dx=-6, ha_r_dy=-6,
             ha_l_dx=6, ha_l_dy=-4, knee_r_dx=-4, knee_l_dx=4),
        dict(lean=-1, crouch=3, head_dy=3, ha_r_dy=2, ha_l_dy=2),
    ]
    return seq[i]

def pose_death(i):
    seq = [
        dict(lean=-4, crouch=4, head_dy=4, ha_r_dy=-12, ha_l_dy=-18, el_l_dy=-12),
        dict(lean=2, crouch=14, head_dy=8, ha_r_dy=6, ha_l_dy=2,
             knee_r_dx=-6, knee_l_dx=6, ank_r_dx=-8, ank_l_dx=8),
        dict(lean=6, crouch=26, head_dy=12, head_dx=4, ha_r_dy=16, ha_l_dy=12,
             knee_r_dy=8, knee_l_dy=8, ank_r_dx=-12, ank_l_dx=4),
        dict(lean=14, crouch=38, head_dy=18, head_dx=10, ha_r_dy=24, ha_l_dy=20,
             knee_r_dy=12, knee_l_dy=12, ank_r_dx=-14, ank_l_dx=-2),
    ]
    return seq[i] if i < 4 else None  # 4,5 = rebah penuh (gambar khusus)

# ---------------- bagian tubuh ----------------
def draw_leg(cv, cfg, j, side, view):
    part = "kaki_kanan" if side == "r" else "kaki_kiri"
    pants = mat(cfg["pants"])
    if view == "side" and side == "r":
        pants = tuple(shade(c, 0.62) for c in pants)
    w = 11 if cfg["sh"] > 24 else 9.5
    cv.seg(j[f"hip_{side}"], j[f"knee_{side}"], w, w * 0.72, pants, part)
    cv.seg(j[f"knee_{side}"], j[f"ank_{side}"], w * 0.72, w * 0.52, pants, part)
    # bot: tumit + ujung kaki menghadap arah pandang
    ax, ay = j[f"ank_{side}"]
    boot = mat("#2e2620")
    if view == "side":
        toe = 11
        cv.poly([(ax - 4, ay - 5), (ax + 4, ay - 5), (ax + 5, ay + 2),
                 (ax + toe, ay + 4), (ax + toe, ay + 6), (ax - 5, ay + 6)],
                boot[1], part)
        cv.poly([(ax - 4, ay - 5), (ax + 1, ay - 5), (ax + 1, ay + 6),
                 (ax - 5, ay + 6)], boot[2], part)
    elif view == "back":
        cv.poly([(ax - 5, ay - 5), (ax + 5, ay - 5), (ax + 6, ay + 6),
                 (ax - 6, ay + 6)], boot[1], part)
        cv.rect(ax - 6, ay + 3, 12, 3, boot[0], part)
    else:
        sgn = -1 if side == "r" else 1
        cv.poly([(ax - 5, ay - 5), (ax + 5, ay - 5), (ax + 6 + sgn * 2, ay + 4),
                 (ax + 6 + sgn * 3, ay + 6), (ax - 6, ay + 6)], boot[1], part)
        cv.poly([(ax - 5, ay - 5), (ax, ay - 5), (ax, ay + 6), (ax - 6, ay + 6)],
                boot[2], part)
        cv.rect(ax - 6, ay + 4, 13, 2.5, boot[0], part)

def draw_arm(cv, cfg, j, side, view):
    part = "tangan_kanan" if side == "r" else "tangan_kiri"
    sleeve = mat(cfg["coat_c"])
    if view == "side" and side == "r":
        sleeve = tuple(shade(c, 0.6) for c in sleeve)
    if cfg.get("armor"):
        sleeve = mat("#7d8593")
    w = 11.5 if cfg["sh"] > 25 else 10
    cv.seg(j[f"sh_{side}"], j[f"el_{side}"], w, w * 0.78, sleeve, part)
    cv.seg(j[f"el_{side}"], j[f"ha_{side}"], w * 0.78, w * 0.6, sleeve, part)
    # manset + tangan kulit
    hx, hy = j[f"ha_{side}"]
    cv.ellipse(hx, hy - 3, 4.6, 4.6, mat(cfg["accent"])[1], part)
    skin = mat(cfg["skin"]) if not cfg.get("ghost") else mat("#cdd8ea")
    if cfg.get("mask_face") or cfg["gear"] in ("great_helm", "bucket_helm",
                                               "hood_dark"):
        skin = mat("#8a7a68")
    cv.ellipse(hx, hy + 2, 4.2, 5.2, skin[1], part)
    cv.ellipse(hx - 1.5, hy + 1, 2.2, 3.4, skin[2], part)

def draw_torso(cv, cfg, j, view, hem_sway=0):
    coat = mat(cfg["coat_c"])
    accent = mat(cfg["accent"])
    sh_l, sh_r = j["sh_l"], j["sh_r"]
    waist, hip_c = j["waist"], j["hip_c"]
    hipw = cfg["hip"] + 3
    # mantel belakang / ekor mantel (di belakang kaki digambar terpisah)
    # badan utama: bahu -> pinggang -> pinggul, bidang terang kiri
    top_y = min(sh_l[1], sh_r[1]) - 4
    body = [(sh_r[0] - 3, top_y + 3), (waist[0] - hipw + 6, waist[1]),
            (hip_c[0] - hipw, hip_c[1] + 4), (hip_c[0] + hipw, hip_c[1] + 4),
            (waist[0] + hipw - 6, waist[1]), (sh_l[0] + 3, top_y + 3),
            (j["neck"][0] + 8, top_y - 2), (j["neck"][0] - 8, top_y - 2)]
    cv.poly(body, coat[1], "torso")
    # bidang terang dada kiri + gelap kanan
    cv.poly([(sh_r[0] - 3, top_y + 3), (waist[0] - hipw + 6, waist[1]),
             (hip_c[0] - hipw, hip_c[1] + 4), (hip_c[0] - 2, hip_c[1] + 4),
             (waist[0] - 3, waist[1]), (j["neck"][0] - 8, top_y - 2)],
            coat[2], "torso")
    cv.poly([(sh_l[0] + 3, top_y + 3), (waist[0] + hipw - 6, waist[1]),
             (hip_c[0] + hipw, hip_c[1] + 4), (hip_c[0] + hipw * 0.35, hip_c[1] + 4),
             (waist[0] + hipw * 0.4, waist[1]), (j["neck"][0] + 8, top_y - 2)],
            coat[0], "torso")
    if view == "front":
        # bukaan dada: kemeja/rompi segitiga + kancing
        inner = mat("#66573f", 0.6, 1.08)
        if cfg.get("armor"):
            steel = mat("#98a2b0")
            cv.poly([(j["neck"][0] - 13, top_y + 2), (j["neck"][0] + 13, top_y + 2),
                     (waist[0] + 10, waist[1] + 2), (waist[0] - 10, waist[1] + 2)],
                    steel[1], "torso")
            cv.poly([(j["neck"][0] - 13, top_y + 2), (j["neck"][0] - 2, top_y + 2),
                     (waist[0] - 3, waist[1] + 2), (waist[0] - 10, waist[1] + 2)],
                    steel[2], "torso")
            cv.line((j["neck"][0], top_y + 6), (waist[0], waist[1]), 2,
                    steel[0], "torso")
            for yy in (0.3, 0.55, 0.8):
                y = top_y + (waist[1] - top_y) * yy
                cv.line((waist[0] - 11 + yy * 2, y), (waist[0] + 11 - yy * 2, y),
                        1.8, steel[0], "torso")
        elif cfg.get("apron"):
            apron = mat("#5c4630")
            cv.poly([(j["neck"][0] - 12, top_y + 8), (j["neck"][0] + 12, top_y + 8),
                     (hip_c[0] + hipw - 2, hip_c[1] + 10),
                     (hip_c[0] - hipw + 2, hip_c[1] + 10)], apron[1], "torso")
            cv.poly([(j["neck"][0] - 12, top_y + 8), (j["neck"][0] - 3, top_y + 8),
                     (hip_c[0] - 4, hip_c[1] + 10), (hip_c[0] - hipw + 2, hip_c[1] + 10)],
                    apron[2], "torso")
            cv.rect(hip_c[0] - 8, hip_c[1] - 2, 16, 9, apron[0], "torso")
            cv.line((j["neck"][0] - 12, top_y + 8), (j["neck"][0] - 16, top_y - 2),
                    3, apron[0], "torso")
            cv.line((j["neck"][0] + 12, top_y + 8), (j["neck"][0] + 16, top_y - 2),
                    3, apron[0], "torso")
        else:
            cv.poly([(j["neck"][0] - 5, top_y), (j["neck"][0] + 5, top_y),
                     (waist[0] + 3, waist[1] + 4), (waist[0] - 3, waist[1] + 4)],
                    inner[1], "torso")
            cv.poly([(j["neck"][0] - 7, top_y), (j["neck"][0], top_y),
                     (waist[0], waist[1] + 4), (waist[0] - 3, waist[1] + 4)],
                    inner[2], "torso")
            for i in range(3):
                y = top_y + 12 + i * 11
                cv.ellipse(waist[0] + 6.5, y, 1.7, 1.7, mat("#b08d3e")[2], "torso")
                cv.ellipse(waist[0] - 6.5, y, 1.7, 1.7, mat("#b08d3e")[1], "torso")
        if cfg.get("sash"):
            cv.line((sh_r[0] + 2, top_y + 8), (hip_c[0] + hipw - 3, hip_c[1] + 2),
                    9, accent[1], "torso")
            cv.line((sh_r[0] + 2, top_y + 5), (hip_c[0] + hipw - 3, hip_c[1] - 1),
                    3, accent[2], "torso")
        if cfg.get("satchel"):
            cv.line((sh_r[0] + 4, top_y + 6), (hip_c[0] + hipw + 2, hip_c[1] + 6),
                    4, mat("#4a3520")[1], "torso")
            cv.rect(hip_c[0] + hipw - 4, hip_c[1] + 2, 15, 13,
                    mat("#5c4630")[1], "torso")
            cv.rect(hip_c[0] + hipw - 4, hip_c[1] + 2, 15, 5,
                    mat("#7a5c38")[1], "torso")
        if cfg.get("pendant"):
            px, py = j["neck"][0], top_y + 16
            cv.line((px - 7, top_y + 2), (px, py - 3), 1.8, mat("#8a8f99")[1], "torso")
            cv.line((px + 7, top_y + 2), (px, py - 3), 1.8, mat("#8a8f99")[1], "torso")
            if cfg["pendant"] == "crescent":
                cv.ellipse(px, py + 3, 6, 6, mat("#c49a42")[2], "torso")
                cv.ellipse(px + 3, py + 1, 5, 5, coat[1], "torso")
            elif cfg["pendant"] in ("sun", "sun_big"):
                r = 7 if cfg["pendant"] == "sun_big" else 5.5
                for k in range(8):
                    a = k * math.tau / 8
                    cv.line((px + math.cos(a) * r, py + 3 + math.sin(a) * r),
                            (px + math.cos(a) * (r + 4), py + 3 + math.sin(a) * (r + 4)),
                            2.4, mat("#c49a42")[2], "torso")
                cv.ellipse(px, py + 3, r, r, mat("#c49a42")[1], "torso")
                cv.ellipse(px, py + 3, r * 0.45, r * 0.45, mat("#631c28")[1], "torso")
            else:
                cv.ellipse(px, py + 4, 6.5, 7.5, mat("#b02a30")[1], "torso")
                cv.ellipse(px - 2, py + 1, 2.4, 3, mat("#e06a5a")[2], "torso")
    elif view == "back":
        cv.line((j["neck"][0], top_y + 4), (hip_c[0], hip_c[1] + 2), 2.4,
                coat[0], "torso")
        if cfg.get("satchel"):
            cv.rect(hip_c[0] - 12, waist[1] - 16, 24, 22, mat("#5c4630")[1], "torso")
            cv.rect(hip_c[0] - 12, waist[1] - 16, 24, 7, mat("#7a5c38")[1], "torso")
            cv.line((hip_c[0] - 10, waist[1] - 20), (sh_l[0] - 4, top_y + 8), 5,
                    mat("#3a2c1c")[1], "torso")  # senapan tersandang diagonal
            cv.rect(sh_l[0] - 8, top_y - 4, 5, 14, mat("#2c2c34")[1], "torso")
    if view == "front":
        for fx in (-0.62, -0.3, 0.34, 0.66):
            cv.line((waist[0] + fx * hipw, waist[1] - 16),
                    (hip_c[0] + fx * (hipw + 3), hip_c[1] + cfg["coat"] * 0.55),
                    2, coat[0], "torso")
        cv.rect(hip_c[0] - hipw + 3, hip_c[1] + cfg["coat"] * 0.42, 9, 8,
                mat("#8a7a5c")[1], "torso")
        cv.line((hip_c[0] - hipw + 3, hip_c[1] + cfg["coat"] * 0.42 + 4),
                (hip_c[0] - hipw + 12, hip_c[1] + cfg["coat"] * 0.42 + 4),
                1.6, mat("#d8c9a5")[1], "torso")
    # sabuk + gesper
    cv.poly([(waist[0] - hipw + 1, waist[1] + 6), (waist[0] + hipw - 1, waist[1] + 6),
             (hip_c[0] + hipw - 1, hip_c[1] + 1), (hip_c[0] - hipw + 1, hip_c[1] + 1)],
            mat("#33261a")[1], "torso")
    cv.rect(waist[0] - 4.5, waist[1] + 6.5, 9, 6, mat("#b08d3e")[1], "torso")
    cv.rect(waist[0] - 2, waist[1] + 8, 4, 3, mat("#33261a")[1], "torso")
    # rok mantel terbuka: dua panel menyapu, kaki terlihat di tengah
    hem_y = hip_c[1] + cfg["coat"]
    for sgn in (-1, 1):
        panel = [(hip_c[0] + sgn * (hipw - 1), hip_c[1] + 2),
                 (hip_c[0] + sgn * (hipw + 5) + hem_sway, hem_y),
                 (hip_c[0] + sgn * 5 + hem_sway * 0.6, hem_y - 3),
                 (hip_c[0] + sgn * 4, hip_c[1] + 6)]
        cv.poly(panel, coat[2] if sgn < 0 else coat[0], "torso")
        cv.line((hip_c[0] + sgn * (hipw + 5) + hem_sway, hem_y),
                (hip_c[0] + sgn * 5 + hem_sway * 0.6, hem_y - 3), 2.2,
                accent[1] if not cfg.get("ragged") else coat[0], "torso")
        if cfg.get("ragged"):
            for t in range(3):
                x = hip_c[0] + sgn * (6 + t * 6) + hem_sway * 0.7
                cv.poly([(x, hem_y - 3), (x + 4, hem_y - 3), (x + 2, hem_y + 5)],
                        coat[0], "torso")
    if cfg.get("ghost"):
        for t in range(5):
            x = hip_c[0] - hipw + t * (hipw * 2 / 4)
            cv.poly([(x - 5, hem_y - 4), (x + 5, hem_y - 4),
                     (x + (3 if t % 2 else -3), hem_y + 12)], coat[0], "torso")

def draw_head(cv, cfg, j, view, hurt=False):
    hx, hy = j["head"]
    hw, hh = cfg["head"]
    skin = mat(cfg["skin"])
    hair = mat(cfg["hair"])
    gear = cfg["gear"]
    if view == "side":
        # profil menghadap kanan: dahi-hidung-bibir-dagu
        if gear in ("great_helm", "bucket_helm"):
            steel = mat("#98a2b0") if gear == "great_helm" else mat("#5c6e60")
            cv.poly([(hx - hw, hy - hh), (hx + hw * 0.8, hy - hh),
                     (hx + hw, hy + hh * 0.7), (hx + hw * 0.4, hy + hh + 4),
                     (hx - hw * 0.8, hy + hh + 4), (hx - hw, hy + hh * 0.4)],
                    steel[1], "kepala")
            cv.poly([(hx - hw, hy - hh), (hx, hy - hh), (hx, hy + hh + 4),
                     (hx - hw * 0.8, hy + hh + 4), (hx - hw, hy + hh * 0.4)],
                    steel[2], "kepala")
            cv.rect(hx + 2, hy - 3, hw * 0.75, 4, C("#0d0a10"), "kepala")
            for i in range(3):
                cv.rect(hx + 4 + i * 5, hy + 6, 2.4, 9, steel[0], "kepala")
            return
        face = [(hx - hw * 0.75, hy - hh), (hx + hw * 0.55, hy - hh * 0.92),
                (hx + hw * 0.72, hy - hh * 0.3), (hx + hw * 1.02, hy + hh * 0.08),
                (hx + hw * 0.7, hy + hh * 0.28), (hx + hw * 0.78, hy + hh * 0.52),
                (hx + hw * 0.45, hy + hh * 0.95), (hx - hw * 0.2, hy + hh),
                (hx - hw * 0.7, hy + hh * 0.6)]
        cv.poly(face, skin[1], "kepala")
        cv.poly([(hx - hw * 0.75, hy - hh), (hx + hw * 0.1, hy - hh),
                 (hx + hw * 0.1, hy + hh), (hx - hw * 0.2, hy + hh),
                 (hx - hw * 0.7, hy + hh * 0.6)], skin[2], "kepala")
        if gear == "hood_dark":
            cv.poly([(hx - hw - 3, hy + hh + 6), (hx - hw - 2, hy - hh - 4),
                     (hx + hw * 0.4, hy - hh - 7), (hx + hw + 3, hy - hh * 0.2),
                     (hx + hw * 0.5, hy - hh * 0.35), (hx - hw * 0.3, hy - hh * 0.5),
                     (hx - hw * 0.4, hy + hh + 6)], hair[1], "kepala")
            cv.ellipse(hx + hw * 0.45, hy - 1, 2.6, 2, C("#ffd38a"), "kepala")
            return
        # mata + alis profil
        cv.line((hx + hw * 0.18, hy - hh * 0.34), (hx + hw * 0.62, hy - hh * 0.26),
                2.6, hair[0], "kepala")
        cv.ellipse(hx + hw * 0.45, hy - hh * 0.08, 2.2, 2.6, C("#181008"), "kepala")
        cv.line((hx + hw * 0.55, hy + hh * 0.55), (hx + hw * 0.78, hy + hh * 0.55),
                2, shade(skin[1], 0.55), "kepala")
        _hair_side(cv, cfg, hx, hy, hw, hh)
        if cfg.get("beard"):
            cv.poly([(hx + hw * 0.2, hy + hh * 0.35), (hx + hw * 0.85, hy + hh * 0.4),
                     (hx + hw * 0.7, hy + hh + 9), (hx + hw * 0.25, hy + hh + 12),
                     (hx, hy + hh * 0.7)], hair[1], "kepala")
        if cfg.get("mask_face") or cfg.get("mask_split"):
            cv.poly([(hx - hw * 0.2, hy - hh * 0.85), (hx + hw * 0.62, hy - hh * 0.8),
                     (hx + hw * 0.75, hy - hh * 0.25), (hx + hw * 1.0, hy + hh * 0.1),
                     (hx + hw * 0.68, hy + hh * 0.3), (hx + hw * 0.6, hy + hh * 0.8),
                     (hx - hw * 0.1, hy + hh * 0.85)], mat("#e3d3b8")[1], "kepala")
            cv.ellipse(hx + hw * 0.45, hy - hh * 0.08, 2.6, 3,
                       C("#631c28") if cfg.get("mask_split") else C("#181008"),
                       "kepala")
        return
    # ---- depan / belakang ----
    if gear in ("great_helm", "bucket_helm"):
        steel = mat("#98a2b0") if gear == "great_helm" else mat("#5c6e60")
        w = hw + 2.5
        cv.poly([(hx - w, hy - hh - 2), (hx + w, hy - hh - 2),
                 (hx + w - 1, hy + hh + 5), (hx - w + 1, hy + hh + 5)],
                steel[1], "kepala")
        cv.poly([(hx - w, hy - hh - 2), (hx - 1, hy - hh - 2),
                 (hx - 1, hy + hh + 5), (hx - w + 1, hy + hh + 5)],
                steel[2], "kepala")
        cv.poly([(hx + w * 0.45, hy - hh - 2), (hx + w, hy - hh - 2),
                 (hx + w - 1, hy + hh + 5), (hx + w * 0.45, hy + hh + 5)],
                steel[0], "kepala")
        if view == "front":
            cv.rect(hx - w + 3, hy - 4, w * 2 - 6, 4.5, C("#0d0a10"), "kepala")
            cv.ellipse(hx - w * 0.45, hy - 1.8, 2.2, 1.6, C("#ffd38a"), "kepala")
            for i in range(4):
                cv.rect(hx - 8 + i * 5.2, hy + 7, 2.6, 10, steel[0], "kepala")
            cv.line((hx, hy - hh - 2), (hx, hy + hh + 5), 2.2, steel[0], "kepala")
            if gear == "great_helm":
                cv.rect(hx - 2, hy - hh - 8, 4, 7, mat("#8f2f24")[1], "kepala")
            else:  # lumut + tetes basah ember sumur
                for dx, dy in ((-10, -8), (7, -11), (11, 2), (-12, 6)):
                    cv.ellipse(hx + dx, hy + dy, 3.4, 2.4, mat("#7a9a5a")[1], "kepala")
                cv.line((hx + w - 4, hy + 8), (hx + w - 4, hy + 20), 2.4,
                        mat("#8fb0d8")[2], "kepala")
        return
    # wajah: dahi lebar, pipi, rahang menyempit, dagu
    face = [(hx - hw * 0.82, hy - hh * 0.72), (hx - hw * 0.62, hy - hh),
            (hx + hw * 0.62, hy - hh), (hx + hw * 0.82, hy - hh * 0.72),
            (hx + hw * 0.78, hy + hh * 0.25), (hx + hw * 0.45, hy + hh * 0.88),
            (hx, hy + hh), (hx - hw * 0.45, hy + hh * 0.88),
            (hx - hw * 0.78, hy + hh * 0.25)]
    if view == "back":
        cv.poly(face, hair[1], "kepala")
        cv.poly([(hx - hw * 0.82, hy - hh * 0.72), (hx - hw * 0.62, hy - hh),
                 (hx, hy - hh), (hx, hy + hh), (hx - hw * 0.45, hy + hh * 0.88),
                 (hx - hw * 0.78, hy + hh * 0.25)], hair[2], "kepala")
        if gear in ("long_hair", "veil"):
            cv.poly([(hx - hw - 3, hy - hh * 0.4), (hx + hw + 3, hy - hh * 0.4),
                     (hx + hw + 1, hy + hh + 26), (hx - hw - 1, hy + hh + 26)],
                    hair[1], "kepala")
            for i in range(4):
                x = hx - hw + i * hw * 0.66
                cv.line((x, hy - hh * 0.2), (x + 2, hy + hh + 22), 2, hair[0], "kepala")
        _gear_front(cv, cfg, hx, hy, hw, hh, back=True)
        return
    cv.poly(face, skin[1], "kepala")
    cv.poly([(hx - hw * 0.82, hy - hh * 0.72), (hx - hw * 0.62, hy - hh),
             (hx + hw * 0.05, hy - hh), (hx + hw * 0.05, hy + hh),
             (hx, hy + hh), (hx - hw * 0.45, hy + hh * 0.88),
             (hx - hw * 0.78, hy + hh * 0.25)], skin[2], "kepala")
    cv.poly([(hx + hw * 0.45, hy - hh * 0.8), (hx + hw * 0.82, hy - hh * 0.72),
             (hx + hw * 0.78, hy + hh * 0.25), (hx + hw * 0.45, hy + hh * 0.88),
             (hx + hw * 0.3, hy + hh * 0.5), (hx + hw * 0.35, hy - hh * 0.3)],
            skin[0], "kepala")
    # telinga
    cv.ellipse(hx - hw * 0.85, hy + 1, 2.6, 4, skin[1], "kepala")
    cv.ellipse(hx + hw * 0.85, hy + 1, 2.6, 4, skin[0], "kepala")
    if gear == "hood_dark":
        cv.poly([(hx - hw - 4, hy + hh + 8), (hx - hw - 3, hy - hh - 5),
                 (hx, hy - hh - 10), (hx + hw + 3, hy - hh - 5),
                 (hx + hw + 4, hy + hh + 8), (hx + hw * 0.72, hy + hh * 0.5),
                 (hx + hw * 0.78, hy - hh * 0.55), (hx, hy - hh * 0.8),
                 (hx - hw * 0.78, hy - hh * 0.55), (hx - hw * 0.72, hy + hh * 0.5)],
                hair[1], "kepala")
        cv.poly(face, C("#10131f"), "kepala")
        cv.ellipse(hx - hw * 0.38, hy - 1, 3, 2.2, C("#ffd38a"), "kepala")
        cv.ellipse(hx + hw * 0.38, hy - 1, 3, 2.2, C("#ffd38a"), "kepala")
        return
    # alis, mata, hidung, mulut
    brow_y = hy - hh * 0.30 + (2 if hurt else 0)
    for sgn in (-1, 1):
        ex = hx + sgn * hw * 0.40
        cv.line((ex - 4.6, brow_y + (1.6 if sgn < 0 else 0.6)),
                (ex + 4.6, brow_y + (0.4 if sgn < 0 else 1.8)), 2.8, hair[0], "kepala")
        cv.poly([(ex - 4.2, hy - hh * 0.10), (ex + 4.2, hy - hh * 0.10),
                 (ex + 3, hy + hh * 0.06), (ex - 3, hy + hh * 0.06)],
                C("#e8ddc4"), "kepala")
        cv.ellipse(ex + (1 if sgn > 0 else -0.5), hy - hh * 0.02, max(2.1, hw * 0.15), max(2.6, hh * 0.13),
                   C("#181008"), "kepala")
        cv.line((ex - 4.4, hy - hh * 0.12), (ex + 4.4, hy - hh * 0.12), 1.8,
                shade(skin[1], 0.5), "kepala")
    cv.line((hx + 1.5, hy - hh * 0.05), (hx + 3, hy + hh * 0.34), 2.2,
            shade(skin[1], 0.62), "kepala")
    cv.line((hx - 2.5, hy + hh * 0.40), (hx + 3.5, hy + hh * 0.40), 2,
            shade(skin[1], 0.55), "kepala")
    my = hy + hh * 0.62
    if hurt:
        cv.line((hx - 4, my + 2), (hx + 4, my - 1), 2.4, shade(skin[1], 0.45), "kepala")
    else:
        cv.line((hx - 4.5, my), (hx + 4.5, my + 0.8), 2.4, shade(skin[1], 0.45), "kepala")
        cv.line((hx - 3, my + 2.6), (hx + 3, my + 3.2), 1.8, shade(skin[2], 0.8), "kepala")
    if cfg.get("beard"):
        cv.poly([(hx - hw * 0.78, hy + hh * 0.18), (hx - hw * 0.4, hy + hh * 0.52),
                 (hx, hy + hh * 0.52), (hx + hw * 0.4, hy + hh * 0.52),
                 (hx + hw * 0.78, hy + hh * 0.18), (hx + hw * 0.62, hy + hh + 10),
                 (hx + hw * 0.2, hy + hh + 15), (hx - hw * 0.25, hy + hh + 13),
                 (hx - hw * 0.62, hy + hh + 9)], hair[1], "kepala")
        cv.poly([(hx - hw * 0.78, hy + hh * 0.18), (hx - hw * 0.4, hy + hh * 0.52),
                 (hx - hw * 0.1, hy + hh * 0.52), (hx - hw * 0.2, hy + hh + 13),
                 (hx - hw * 0.62, hy + hh + 9)], hair[2], "kepala")
        cv.line((hx - 4, my + 1), (hx + 4, my + 1), 2.6, C("#0d0a10"), "kepala")
    if cfg.get("mask_face") or cfg.get("mask_split"):
        bone = mat("#e3d3b8")
        if cfg.get("mask_split"):
            # separuh kiri wajah asli (kepala), separuh kanan topeng (topeng)
            cv.poly([(hx, hy - hh * 0.95), (hx + hw * 0.62, hy - hh),
                     (hx + hw * 0.85, hy - hh * 0.6), (hx + hw * 0.8, hy + hh * 0.3),
                     (hx + hw * 0.45, hy + hh * 0.9), (hx, hy + hh)],
                    bone[1], "topeng")
            cv.ellipse(hx + hw * 0.40, hy - hh * 0.02, 3.2, 4.2, C("#14080c"), "topeng")
            cv.ellipse(hx + hw * 0.40, hy - hh * 0.02, 1.6, 2.2, C("#e03a30"), "topeng")
            for i in range(3):
                cv.line((hx + 4 + i * 4.5, hy + hh * 0.55),
                        (hx + 4 + i * 4.5, hy + hh * 0.78), 2, bone[0], "topeng")
            cv.line((hx, hy - hh), (hx, hy + hh), 2.4, C("#631c28"), "topeng")
        else:
            cv.poly(face, bone[1], "kepala")
            cv.poly([(hx - hw * 0.82, hy - hh * 0.72), (hx - hw * 0.62, hy - hh),
                     (hx, hy - hh), (hx, hy + hh), (hx - hw * 0.45, hy + hh * 0.88),
                     (hx - hw * 0.78, hy + hh * 0.25)], bone[2], "kepala")
            for sgn in (-1, 1):
                ex = hx + sgn * hw * 0.40
                cv.ellipse(ex, hy - hh * 0.02, 3.4, 4.4, C("#14080c"), "kepala")
                cv.line((ex - 4.6, brow_y - 1), (ex + 4.6, brow_y + 1), 2.4,
                        bone[0], "kepala")
            cv.line((hx, hy + hh * 0.1), (hx, hy + hh * 0.42), 2.2, bone[0], "kepala")
            for i in range(4):
                cv.line((hx - 6 + i * 4, hy + hh * 0.58),
                        (hx - 6 + i * 4, hy + hh * 0.8), 2, bone[0], "kepala")
            cv.line((hx - 7, hy + hh * 0.58), (hx + 7, hy + hh * 0.58), 2,
                    bone[0], "kepala")
    if cfg.get("monocle"):
        cv.ellipse(hx + hw * 0.42, hy - hh * 0.02, 6, 6, C("#c49a42"), "kepala")
        cv.ellipse(hx + hw * 0.42, hy - hh * 0.02, 4.2, 4.2, skin[2], "kepala")
        cv.ellipse(hx + hw * 0.42, hy - hh * 0.02, 2, 2.4, C("#181008"), "kepala")
        cv.line((hx + hw * 0.42 + 5, hy + 3), (hx + hw + 3, hy + hh + 8), 1.8,
                mat("#b08d3e")[1], "kepala")
    _gear_front(cv, cfg, hx, hy, hw, hh)

def _hair_side(cv, cfg, hx, hy, hw, hh):
    hair = mat(cfg["hair"])
    gear = cfg["gear"]
    if gear == "hat_brim":
        cv.poly([(hx - hw - 7, hy - hh * 0.72), (hx + hw + 8, hy - hh * 0.86),
                 (hx + hw + 8, hy - hh * 0.62), (hx - hw - 7, hy - hh * 0.48)],
                mat("#4a3520")[1], "kepala")
        cv.poly([(hx - hw * 0.8, hy - hh * 0.7), (hx - hw * 0.6, hy - hh - 7),
                 (hx + hw * 0.7, hy - hh - 7), (hx + hw * 0.85, hy - hh * 0.72)],
                mat("#5c4630")[1], "kepala")
        cv.rect(hx - hw * 0.72, hy - hh - 1, hw * 1.5, 4, mat("#8f2f24")[1], "kepala")
    elif gear in ("cap", "crest"):
        cv.poly([(hx - hw, hy - hh * 0.55), (hx - hw * 0.8, hy - hh - 3),
                 (hx + hw * 0.8, hy - hh - 3), (hx + hw, hy - hh * 0.55)],
                mat(cfg["coat_c"])[1], "kepala")
        cv.poly([(hx + hw * 0.3, hy - hh * 0.62), (hx + hw + 7, hy - hh * 0.5),
                 (hx + hw + 7, hy - hh * 0.34), (hx + hw * 0.3, hy - hh * 0.42)],
                mat("#2c2c34")[1], "kepala")
        if gear == "crest":
            cv.poly([(hx - 3, hy - hh - 3), (hx + 9, hy - hh - 12),
                     (hx + 12, hy - hh - 3)], mat("#8f2f24")[1], "kepala")
    elif gear in ("hood", "hood_point", "veil", "long_hair"):
        top = hy - hh - (13 if gear == "hood_point" else 6)
        cv.poly([(hx - hw - 4, hy + hh + 16), (hx - hw - 3, hy - hh * 0.4),
                 (hx - hw * 0.2, top), (hx + hw * 0.75, hy - hh * 0.75),
                 (hx + hw * 0.45, hy - hh * 0.4), (hx - hw * 0.25, hy - hh * 0.55),
                 (hx - hw * 0.35, hy + hh + 16)], hair[1], "kepala")
    elif gear == "crown":
        for i, dx in enumerate((-9, -3, 3, 9)):
            cv.poly([(hx + dx - 3, hy - hh * 0.8), (hx + dx, hy - hh - 10 - (4 if i in (1, 2) else 0)),
                     (hx + dx + 3, hy - hh * 0.8)], mat("#2c2c3c")[1], "kepala")
        cv.poly([(hx - hw, hy - hh * 0.5), (hx - hw - 3, hy + hh + 14),
                 (hx - hw * 0.4, hy + hh + 16), (hx - hw * 0.55, hy - hh * 0.4)],
                hair[1], "kepala")
    elif gear == "messy":
        for dx, dy in ((-9, -4), (-4, -8), (2, -9), (8, -6), (11, -1)):
            cv.poly([(hx + dx - 4, hy - hh * 0.7), (hx + dx, hy - hh + dy - 4),
                     (hx + dx + 4, hy - hh * 0.7)], hair[1], "kepala")
        cv.poly([(hx - hw, hy - hh * 0.75), (hx + hw, hy - hh * 0.75),
                 (hx + hw * 0.8, hy - hh * 0.42), (hx - hw * 0.8, hy - hh * 0.42)],
                hair[1], "kepala")
    elif gear == "bald":
        cv.poly([(hx - hw, hy - hh * 0.3), (hx - hw * 0.85, hy - hh * 0.75),
                 (hx - hw * 0.55, hy - hh * 0.55), (hx - hw * 0.6, hy + hh * 0.3),
                 (hx - hw * 0.9, hy + hh * 0.45)], hair[1], "kepala")
        cv.ellipse(hx - hw * 0.35, hy - hh * 0.78, 5, 3, mat(cfg["skin"])[2], "kepala")

def _gear_front(cv, cfg, hx, hy, hw, hh, back=False):
    hair = mat(cfg["hair"])
    gear = cfg["gear"]
    if gear == "hat_brim":
        cv.poly([(hx - hw - 8, hy - hh * 0.68), (hx + hw + 8, hy - hh * 0.68),
                 (hx + hw + 5, hy - hh * 0.44), (hx - hw - 5, hy - hh * 0.44)],
                mat("#4a3520")[1], "kepala")
        cv.poly([(hx - hw * 0.88, hy - hh * 0.62), (hx - hw * 0.68, hy - hh - 8),
                 (hx + hw * 0.68, hy - hh - 8), (hx + hw * 0.88, hy - hh * 0.62)],
                mat("#5c4630")[1], "kepala")
        cv.poly([(hx - hw * 0.88, hy - hh * 0.62), (hx - hw * 0.68, hy - hh - 8),
                 (hx, hy - hh - 8), (hx, hy - hh * 0.62)], mat("#7a5c38")[1], "kepala")
        cv.rect(hx - hw * 0.8, hy - hh - 1.5, hw * 1.6, 4.5, mat("#8f2f24")[1], "kepala")
        cv.rect(hx + hw * 0.45, hy - hh - 1.5, 4.5, 4.5, mat("#c49a42")[2], "kepala")
    elif gear in ("cap", "crest"):
        cv.poly([(hx - hw - 1, hy - hh * 0.5), (hx - hw * 0.85, hy - hh - 4),
                 (hx + hw * 0.85, hy - hh - 4), (hx + hw + 1, hy - hh * 0.5)],
                mat(cfg["coat_c"])[1], "kepala")
        cv.poly([(hx - hw - 1, hy - hh * 0.5), (hx - hw * 0.85, hy - hh - 4),
                 (hx, hy - hh - 4), (hx, hy - hh * 0.5)],
                mat(cfg["coat_c"])[2], "kepala")
        if not back:
            cv.poly([(hx - hw - 2, hy - hh * 0.52), (hx + hw + 2, hy - hh * 0.52),
                     (hx + hw - 1, hy - hh * 0.34), (hx - hw + 1, hy - hh * 0.34)],
                    mat("#23232c")[1], "kepala")
            cv.ellipse(hx, hy - hh * 0.72, 3.2, 3.2, mat("#c49a42")[2], "kepala")
        if gear == "crest":
            cv.poly([(hx - 3.5, hy - hh - 4), (hx, hy - hh - 15),
                     (hx + 3.5, hy - hh - 4)], mat("#8f2f24")[1], "kepala")
        else:
            cv.ellipse(hx, hy - hh - 5, 2.6, 3.4, mat("#8f2f24")[1], "kepala")
    elif gear in ("hood", "hood_point"):
        top = hy - hh - (16 if gear == "hood_point" else 8)
        cv.poly([(hx - hw - 5, hy + hh + 14), (hx - hw - 4, hy - hh * 0.5),
                 (hx, top), (hx + hw + 4, hy - hh * 0.5), (hx + hw + 5, hy + hh + 14),
                 (hx + hw * 0.8, hy + hh * 0.55), (hx + hw * 0.85, hy - hh * 0.55),
                 (hx, hy - hh * 0.92), (hx - hw * 0.85, hy - hh * 0.55),
                 (hx - hw * 0.8, hy + hh * 0.55)], hair[1], "kepala")
        cv.poly([(hx - hw - 5, hy + hh + 14), (hx - hw - 4, hy - hh * 0.5),
                 (hx - hw * 0.3, top + 4), (hx - hw * 0.3, hy - hh * 0.8),
                 (hx - hw * 0.85, hy - hh * 0.55), (hx - hw * 0.8, hy + hh * 0.55)],
                hair[2], "kepala")
        cv.line((hx - hw - 4, hy + hh + 12), (hx - hw * 0.8, hy + hh * 0.55), 2.4,
                mat("#b08d3e")[1], "kepala")
    elif gear in ("long_hair", "veil"):
        for sgn in (-1, 1):
            cv.poly([(hx + sgn * hw * 0.55, hy - hh - 2),
                     (hx + sgn * (hw + 4), hy - hh * 0.5),
                     (hx + sgn * (hw + 3), hy + hh + 24),
                     (hx + sgn * (hw - 2), hy + hh + 27),
                     (hx + sgn * hw * 0.72, hy + hh * 0.4),
                     (hx + sgn * hw * 0.8, hy - hh * 0.6)],
                    hair[2] if sgn < 0 else hair[1], "kepala")
            for i in range(3):
                x = hx + sgn * (hw - 1 + i * 2.6)
                cv.line((x, hy - hh * 0.3), (x + sgn * 1.5, hy + hh + 20), 1.8,
                        hair[0], "kepala")
        cv.poly([(hx - hw - 1, hy - hh * 0.62), (hx - hw * 0.6, hy - hh - 4),
                 (hx + hw * 0.6, hy - hh - 4), (hx + hw + 1, hy - hh * 0.62),
                 (hx + hw * 0.55, hy - hh * 0.78), (hx, hy - hh * 0.62),
                 (hx - hw * 0.55, hy - hh * 0.78)], hair[1], "kepala")
        if gear == "veil":
            cv.poly([(hx - hw * 0.7, hy - hh * 0.55), (hx + hw * 0.7, hy - hh * 0.55),
                     (hx + hw * 0.55, hy + hh * 0.75), (hx - hw * 0.55, hy + hh * 0.75)],
                    C("#b9c6de"), "kerudung")
            cv.ellipse(hx, hy - hh - 5, 3, 3, mat("#e8eef8")[2], "kerudung")
            for sgn in (-1, 1):
                cv.ellipse(hx + sgn * hw * 0.38, hy - hh * 0.02, 2.8, 3.6,
                           C("#2a3247"), "kerudung")
            cv.line((hx - 3.5, hy + hh * 0.58), (hx + 3.5, hy + hh * 0.58), 2.2,
                    mat("#8b96b5")[0], "kerudung")
        else:
            cv.ellipse(hx, hy - hh - 4, 3.4, 3.4, mat("#c49a42")[2], "kepala")
    elif gear == "crown":
        for i, dx in enumerate((-11, -5.5, 0, 5.5, 11)):
            hgt = 15 if i == 2 else (11 if i in (1, 3) else 8)
            cv.poly([(hx + dx - 3.2, hy - hh * 0.82), (hx + dx, hy - hh - hgt),
                     (hx + dx + 3.2, hy - hh * 0.82)], mat("#2c2c3c")[1], "kepala")
        cv.rect(hx - hw - 1, hy - hh * 0.92, hw * 2 + 2, 5, mat("#23232f")[1], "kepala")
        for sgn in (-1, 1):
            cv.poly([(hx + sgn * hw * 0.8, hy - hh * 0.7),
                     (hx + sgn * (hw + 4), hy + hh + 18),
                     (hx + sgn * (hw - 3), hy + hh + 20),
                     (hx + sgn * hw * 0.7, hy)], hair[1], "kepala")
    elif gear == "messy":
        for dx, dy in ((-11, -2), (-6, -7), (0, -9), (6, -7), (11, -2)):
            cv.poly([(hx + dx - 4.5, hy - hh * 0.68), (hx + dx, hy - hh + dy - 5),
                     (hx + dx + 4.5, hy - hh * 0.68)], hair[1], "kepala")
        cv.poly([(hx - hw - 1, hy - hh * 0.72), (hx + hw + 1, hy - hh * 0.72),
                 (hx + hw * 0.85, hy - hh * 0.4), (hx + hw * 0.4, hy - hh * 0.58),
                 (hx, hy - hh * 0.42), (hx - hw * 0.45, hy - hh * 0.6),
                 (hx - hw * 0.85, hy - hh * 0.4)], hair[1], "kepala")
    elif gear == "bald":
        for sgn in (-1, 1):
            cv.poly([(hx + sgn * hw * 0.62, hy - hh * 0.72),
                     (hx + sgn * (hw + 1), hy - hh * 0.25),
                     (hx + sgn * (hw - 1), hy + hh * 0.5),
                     (hx + sgn * hw * 0.7, hy + hh * 0.35)], hair[1], "kepala")
        cv.ellipse(hx - hw * 0.34, hy - hh * 0.8, 5.5, 3.2, mat(cfg["skin"])[2], "kepala")
        # ikat kepala pengukur
        cv.rect(hx - hw - 1, hy - hh * 0.52, hw * 2 + 2, 5, mat("#d8c9a5")[1], "kepala")
        for i in range(5):
            cv.rect(hx - hw + 2 + i * (hw * 2 - 4) / 4, hy - hh * 0.52, 1.8, 5,
                    mat("#77694f")[0], "kepala")

def _dir(ang_deg):
    a = math.radians(ang_deg)
    return (math.sin(a), math.cos(a))  # 0 = ke bawah, + = kanan layar

def draw_lantern(cv, hand, part, cage=False, red=False):
    hx, hy = hand
    iron = mat("#2c2c34")
    cv.line((hx, hy), (hx, hy + 7), 3, iron[1], part)
    w = 11 if cage else 9.5
    top, bot = hy + 7, hy + (30 if cage else 27)
    cv.poly([(hx - w, top + 4), (hx, top - 2), (hx + w, top + 4)], iron[1], part)
    glass = mat("#e03a30") if red else mat("#f0b34e")
    cv.rect(hx - w + 2, top + 4, (w - 2) * 2, bot - top - 8, glass[1], part)
    cv.rect(hx - w + 2, top + 4, w - 3, bot - top - 8, glass[2], part)
    cv.ellipse(hx, (top + bot) / 2 + 2, 4.4, 6.5, C("#ffe9b0"), part)
    for dx in (-w + 1, -w / 3, w / 3, w - 1):
        cv.line((hx + dx, top + 3), (hx + dx, bot - 3), 2.4, iron[1], part)
    cv.rect(hx - w, bot - 4, w * 2, 4.5, iron[1], part)
    if cage:
        for dy in (top + 9, top + 16):
            cv.line((hx - w, dy), (hx + w, dy), 2, iron[0], part)

def draw_chain(cv, p1, p2, part, sag=10):
    iron = mat("#8a8f99")
    n = 7
    for i in range(n + 1):
        t = i / n
        x = p1[0] + (p2[0] - p1[0]) * t
        y = p1[1] + (p2[1] - p1[1]) * t + math.sin(t * math.pi) * sag
        cv.ellipse(x, y, 3.4, 2.6, iron[1] if i % 2 else iron[2], part)
        cv.ellipse(x, y, 1.6, 1.1, C("#14121a"), part)

def draw_weapon(cv, cfg, j, ang, view, dropped=False):
    kind = cfg["weapon"]
    hl, hr = j["ha_l"], j["ha_r"]  # l = kiri anatomis = kanan layar (senjata)
    steel = mat("#b9c2cc")
    wood = mat("#5c4630")
    d = _dir(ang)
    def tip(hand, ln):
        return (hand[0] + d[0] * ln, hand[1] + d[1] * ln)
    if kind == "lantern_knife":
        draw_lantern(cv, (hr[0], hr[1] + 2), "tangan_kanan")
        t = tip(hl, 30)
        cv.line(hl, (hl[0] + d[0] * 8, hl[1] + d[1] * 8), 5, wood[0], "tangan_kiri")
        cv.poly([(hl[0] + d[0] * 7 - d[1] * 3.4, hl[1] + d[1] * 7 + d[0] * 3.4),
                 (t[0], t[1]),
                 (hl[0] + d[0] * 7 + d[1] * 3.4, hl[1] + d[1] * 7 - d[0] * 3.4)],
                steel[2], "tangan_kiri")
    elif kind == "chain_knife":
        draw_chain(cv, hr, (hr[0] - 6, hr[1] + 26), "tangan_kanan", sag=4)
        t = tip(hl, 27)
        cv.line(hl, (hl[0] + d[0] * 7, hl[1] + d[1] * 7), 4.6, wood[0], "tangan_kiri")
        cv.poly([(hl[0] + d[0] * 6 - d[1] * 3, hl[1] + d[1] * 6 + d[0] * 3),
                 (t[0], t[1]),
                 (hl[0] + d[0] * 6 + d[1] * 3, hl[1] + d[1] * 6 - d[0] * 3)],
                steel[2], "tangan_kiri")
    elif kind in ("baton_key", "sword_key"):
        if kind == "baton_key":
            t = tip(hl, 36)
            cv.line(hl, t, 7, wood[1], "tangan_kiri")
            cv.line((hl[0] - 2, hl[1]), (t[0] - 2, t[1]), 2.6, wood[2], "tangan_kiri")
            cv.ellipse(t[0], t[1], 4.6, 4.6, wood[2], "tangan_kiri")
        else:
            t = tip(hl, 46)
            cv.line((hl[0] - d[1] * 7, hl[1] + d[0] * 7),
                    (hl[0] + d[1] * 7, hl[1] - d[0] * 7), 4, mat("#b08d3e")[1],
                    "tangan_kiri")
            cv.poly([(hl[0] - d[1] * 3.6, hl[1] + d[0] * 3.6), (t[0], t[1]),
                     (hl[0] + d[1] * 3.6, hl[1] - d[0] * 3.6)], steel[1], "tangan_kiri")
            cv.line((hl[0] + d[0] * 6, hl[1] + d[1] * 6),
                    (hl[0] + d[0] * 38, hl[1] + d[1] * 38), 1.8, steel[2], "tangan_kiri")
        # gelang kunci besar di tangan kanan anatomis
        kx, ky = hr[0] - 2, hr[1] + 13
        for i in range(14):
            a = i / 14 * math.tau
            cv.ellipse(kx + math.cos(a) * 9, ky + math.sin(a) * 9, 2.6, 2.6,
                       mat("#b08d3e")[1], "gelang_kunci")
        cv.ellipse(kx, ky, 6.4, 6.4, (0, 0, 0, 0), "gelang_kunci")
        for dx, ln in ((-6, 15), (1, 19), (7, 13)):
            cv.line((kx + dx, ky + 8), (kx + dx, ky + 8 + ln), 3.4,
                    mat("#b08d3e")[2], "gelang_kunci")
            cv.rect(kx + dx, ky + 8 + ln - 5, 5, 3, mat("#b08d3e")[1], "gelang_kunci")
            cv.ellipse(kx + dx, ky + 7, 3, 3, mat("#b08d3e")[1], "gelang_kunci")
    elif kind == "shield_chain":
        sx, sy = hr[0] - 6, hr[1] + 8
        shield = [(sx - 17, sy - 26), (sx + 17, sy - 26), (sx + 15, sy + 12),
                  (sx, sy + 30), (sx - 15, sy + 12)]
        cv.poly(shield, mat("#98a2b0")[1], "perisai")
        cv.poly([(sx - 17, sy - 26), (sx - 2, sy - 26), (sx - 2, sy + 24),
                 (sx - 15, sy + 12)], mat("#b9c2cc")[1], "perisai")
        cv.poly([(sx - 13, sy - 22), (sx + 13, sy - 22), (sx + 11, sy + 10),
                 (sx, sy + 24), (sx - 11, sy + 10)], mat("#7d8593")[1], "perisai")
        cv.ellipse(sx, sy - 4, 7, 7, mat("#8f2f24")[1], "perisai")
        cv.ellipse(sx - 2, sy - 6, 2.6, 2.6, mat("#e06a5a")[2], "perisai")
        draw_chain(cv, hl, (hl[0] + 10, hl[1] + 30), "rantai_borgol", sag=6)
        cv.ellipse(hl[0] + 11, hl[1] + 33, 5.5, 4.5, mat("#8a8f99")[1], "rantai_borgol")
    elif kind == "bucket_chain":
        bx, by = hl[0] + 4, hl[1] + 12
        cv.line(hl, (bx - 12, by - 4), 3, mat("#8a8f99")[1], "ember_sumur")
        cv.line(hl, (bx + 12, by - 4), 3, mat("#8a8f99")[1], "ember_sumur")
        cv.poly([(bx - 14, by - 5), (bx + 14, by - 5), (bx + 11, by + 20),
                 (bx - 11, by + 20)], mat("#5c6e60")[1], "ember_sumur")
        cv.poly([(bx - 14, by - 5), (bx - 3, by - 5), (bx - 4, by + 20),
                 (bx - 11, by + 20)], mat("#7a8f7d")[1], "ember_sumur")
        cv.ellipse(bx, by - 5, 14, 4.5, mat("#3d5a6e")[1], "ember_sumur")
        cv.ellipse(bx - 4, by - 6, 6, 2.4, mat("#8fb0d8")[2], "ember_sumur")
        cv.line((bx - 13, by + 6), (bx + 13, by + 6), 3, mat("#8f2f24")[0], "ember_sumur")
        draw_chain(cv, hr, (hr[0] - 4, hr[1] + 24), "tangan_kanan", sag=5)
    elif kind == "caliper":
        # rahang ukur bercabang besar
        base = hl
        for sgn, ln in ((-1, 34), (1, 30)):
            a = math.radians(ang + sgn * 26)
            dd = (math.sin(a), math.cos(a))
            t = (base[0] + dd[0] * ln, base[1] + dd[1] * ln)
            cv.line(base, t, 5.5, steel[1], "rahang_ukur")
            cv.poly([(t[0] - 4, t[1] - 2), (t[0] + 4, t[1] - 2),
                     (t[0] + dd[0] * 8, t[1] + dd[1] * 8)], steel[2], "rahang_ukur")
        cv.ellipse(base[0], base[1], 6, 6, mat("#b08d3e")[1], "rahang_ukur")
        cv.ellipse(base[0], base[1], 2.6, 2.6, mat("#33261a")[1], "rahang_ukur")
    elif kind == "shackles":
        for hand, part in ((hr, "tangan_kanan"), (hl, "tangan_kiri")):
            cv.ellipse(hand[0], hand[1] - 4, 6, 5, mat("#6e7683")[1], part)
            cv.ellipse(hand[0], hand[1] - 4, 3.4, 2.6, mat(cfg["skin"])[1], part)
        draw_chain(cv, (hr[0], hr[1] + 2), (hl[0], hl[1] + 2), "tangan_kanan", sag=16)
    elif kind in ("lantern", "cage_lantern"):
        draw_lantern(cv, (hl[0], hl[1] + 2), "lentera_lilin",
                     cage=(kind == "cage_lantern"))
        cv.line(hr, (hr[0] - 3, hr[1] + 16), 4, mat("#d8c9a5")[1], "tangan_kanan")
        cv.ellipse(hr[0] - 3, hr[1] + 19, 4, 5, mat("#c49a42")[1], "tangan_kanan")
    elif kind == "dagger":
        t = tip(hl, 36)
        cv.line((hl[0] - d[1] * 6, hl[1] + d[0] * 6),
                (hl[0] + d[1] * 6, hl[1] - d[0] * 6), 3.6, mat("#b08d3e")[1],
                "tangan_kiri")
        cv.poly([(hl[0] - d[1] * 3.2, hl[1] + d[0] * 3.2), (t[0], t[1]),
                 (hl[0] + d[1] * 3.2, hl[1] - d[0] * 3.2)], steel[2], "tangan_kiri")
        cv.line((hl[0] + d[0] * 8, hl[1] + d[1] * 8),
                (hl[0] + d[0] * 30, hl[1] + d[1] * 30), 2.4, mat("#b02a30")[1],
                "tangan_kiri")
    elif kind == "red_lantern":
        draw_lantern(cv, (hl[0], hl[1] + 2), "tangan_kiri", red=True)
    elif kind == "chains":
        draw_chain(cv, hr, (hr[0] - 8, hr[1] + 30), "rantai", sag=5)
        draw_chain(cv, hl, (hl[0] + 8, hl[1] + 30), "rantai", sag=5)

def draw_accessories_back(cv, cfg, j, view):
    cx = j["chest"][0]
    if cfg.get("cape"):
        cape = mat("#571624")
        cv.poly([(j["sh_r"][0] - 4, j["sh_r"][1] - 6), (j["sh_l"][0] + 4, j["sh_l"][1] - 6),
                 (cx + cfg["sh"] + 12, j["hip_c"][1] + cfg["coat"] + 12),
                 (cx, j["hip_c"][1] + cfg["coat"] + 4),
                 (cx - cfg["sh"] - 12, j["hip_c"][1] + cfg["coat"] + 12)],
                cape[0], "torso")
        cv.poly([(j["sh_r"][0] - 4, j["sh_r"][1] - 6), (cx, j["sh_r"][1] - 6),
                 (cx, j["hip_c"][1] + cfg["coat"] + 4),
                 (cx - cfg["sh"] - 12, j["hip_c"][1] + cfg["coat"] + 12)],
                cape[1], "torso")
    if cfg.get("wings"):
        fog = mat("#5c6e94")
        for sgn in (-1, 1):
            base = (cx + sgn * 10, j["chest"][1] - 12)
            pts = [base,
                   (cx + sgn * 52, j["chest"][1] - 44),
                   (cx + sgn * 44, j["chest"][1] - 18),
                   (cx + sgn * 54, j["chest"][1] + 2),
                   (cx + sgn * 38, j["chest"][1] + 8),
                   (cx + sgn * 42, j["hip_c"][1] + 16),
                   (cx + sgn * 24, j["hip_c"][1] + 6),
                   (cx + sgn * 14, j["hip_c"][1] - 6)]
            cv.poly(pts, fog[0] if sgn > 0 else fog[1], "sayap_kabut")
            for i in range(3):
                cv.line((cx + sgn * 14, j["chest"][1] - 8 + i * 12),
                        (cx + sgn * (46 - i * 5), j["chest"][1] - 30 + i * 20),
                        2.4, fog[2], "sayap_kabut")
        # panji di punggung
        px = cx + cfg["sh"] + 8
        cv.line((px, j["hip_c"][1] + 22), (px + 4, j["chest"][1] - 52), 4,
                mat("#3a2c1c")[1], "panji")
        cv.poly([(px + 4, j["chest"][1] - 52), (px + 30, j["chest"][1] - 44),
                 (px + 26, j["chest"][1] - 14), (px + 3, j["chest"][1] - 20)],
                mat("#5a1f2a")[1], "panji")
        cv.ellipse(px + 15, j["chest"][1] - 33, 6, 6, mat("#c49a42")[1], "panji")
    if cfg.get("coil"):
        part = cfg["coil"]
        sx, sy = j["sh_r"][0] + 2, j["sh_r"][1] + 4
        for r in (13, 9.5, 6):
            for i in range(16):
                a = i / 16 * math.tau
                cv.ellipse(sx + math.cos(a) * r, sy + math.sin(a) * r * 0.92,
                           3, 2.6, mat("#8a8f99")[1 if i % 2 else 2], part)
        draw_chain(cv, (sx - 10, sy + 10), (sx - 14, sy + 34), part, sag=3)

def draw_shoulders(cv, cfg, j):
    coat = mat(cfg["coat_c"])
    for side in ("r", "l"):
        sx, sy = j[f"sh_{side}"]
        if cfg.get("pauldron"):
            steel = mat("#98a2b0")
            cv.poly([(sx - 13, sy + 6), (sx - 11, sy - 9), (sx + 11, sy - 9),
                     (sx + 13, sy + 6), (sx + 8, sy + 12), (sx - 8, sy + 12)],
                    steel[1], f"tangan_{'kanan' if side == 'r' else 'kiri'}")
            cv.poly([(sx - 13, sy + 6), (sx - 11, sy - 9), (sx, sy - 9),
                     (sx, sy + 12), (sx - 8, sy + 12)], steel[2],
                    f"tangan_{'kanan' if side == 'r' else 'kiri'}")
            cv.line((sx - 12, sy + 5), (sx + 12, sy + 5), 3, mat("#b08d3e")[1],
                    f"tangan_{'kanan' if side == 'r' else 'kiri'}")
        elif cfg.get("epaulette"):
            cv.poly([(sx - 10, sy + 2), (sx - 8, sy - 5), (sx + 8, sy - 5),
                     (sx + 10, sy + 2)], mat("#b08d3e")[1],
                    f"tangan_{'kanan' if side == 'r' else 'kiri'}")
            for i in range(4):
                cv.line((sx - 8 + i * 5.4, sy + 3), (sx - 8 + i * 5.4, sy + 9),
                        2.4, mat("#c49a42")[2],
                        f"tangan_{'kanan' if side == 'r' else 'kiri'}")
        else:
            cv.ellipse(sx, sy + 1, 10.5, 9, coat[2] if side == "r" else coat[0],
                       f"tangan_{'kanan' if side == 'r' else 'kiri'}")
    if cfg.get("scarf"):
        nx, ny = j["neck"]
        cv.poly([(nx - 11, ny + 2), (nx + 11, ny + 2), (nx + 8, ny + 13),
                 (nx - 9, ny + 15)], mat("#8f2f24")[1], "torso")
        cv.poly([(nx - 13, ny + 2), (nx, ny + 2), (nx, ny + 15), (nx - 9, ny + 15)],
                mat("#c44a38")[1], "torso")
        cv.poly([(nx + 5, ny + 13), (nx + 13, ny + 13), (nx + 15, ny + 34),
                 (nx + 7, ny + 36)], mat("#8a2a20")[1], "torso")

def draw_humanoid(name, cfg, pose, view, s, ang=-8, hurt=False, skill_fx=False):
    parts = LIMBS.get(BASE.get(name, name))
    cv = Canvas(120, 160, s, parts)
    j = skeleton(cfg, pose)
    if view == "side":
        cx = 60
        j["sh_r"] = (cx - 5, j["sh_r"][1]); j["sh_l"] = (cx + 6, j["sh_l"][1])
        j["el_r"] = (cx - 4 + pose.get("el_r_dx", 0), j["el_r"][1])
        j["el_l"] = (cx + 7 + pose.get("el_l_dx", 0), j["el_l"][1])
        j["ha_r"] = (cx - 2 + pose.get("ha_r_dx", 0), j["ha_r"][1])
        j["ha_l"] = (cx + 10 + pose.get("ha_l_dx", 0), j["ha_l"][1])
        j["hip_r"] = (cx - 4, j["hip_r"][1]); j["hip_l"] = (cx + 5, j["hip_l"][1])
        j["knee_r"] = (cx + pose.get("knee_r_dx", -4), j["knee_r"][1])
        j["knee_l"] = (cx + pose.get("knee_l_dx", 6), j["knee_l"][1])
        j["ank_r"] = (cx + pose.get("ank_r_dx", -9), j["ank_r"][1])
        j["ank_l"] = (cx + pose.get("ank_l_dx", 11), j["ank_l"][1])
        j["head"] = (cx + 5 + pose.get("head_dx", 0), j["head"][1])
        j["neck"] = (cx + 3, j["neck"][1])
        j["chest"] = (cx + 1, j["chest"][1]); j["waist"] = (cx, j["waist"][1])
        j["hip_c"] = (cx, j["hip_c"][1])
    hem_sway = pose.get("hem_sway", 0)
    draw_accessories_back(cv, cfg, j, view)
    # urutan: kaki jauh, rok mantel+badan, lengan jauh, kepala, lengan dekat
    if not cfg.get("ghost"):
        draw_leg(cv, cfg, j, "r", view)
        draw_leg(cv, cfg, j, "l", view)
    else:
        for side in ("r", "l"):
            part = "kaki_kanan" if side == "r" else "kaki_kiri"
            hx, hy = j[f"hip_{side}"]
            cv.poly([(hx - 7, hy), (hx + 7, hy), (hx + 3, hy + 34),
                     (hx - 2, hy + 42), (hx - 6, hy + 30)],
                    mat(cfg["coat_c"])[0], part)
    draw_torso(cv, cfg, j, view, hem_sway)
    draw_arm(cv, cfg, j, "r", view)
    draw_head(cv, cfg, j, view, hurt)
    draw_shoulders(cv, cfg, j)
    draw_arm(cv, cfg, j, "l", view)
    if view != "back":
        draw_weapon(cv, cfg, j, ang, view)
    else:
        # senjata tetap terlihat di sisi badan dari belakang
        draw_weapon(cv, cfg, j, ang, view)
    if skill_fx:
        hx, hy = j["ha_l"]
        for i in range(10):
            a = i / 10 * math.tau + 0.4
            r = 20 + (i % 3) * 7
            x, y = hx + math.cos(a) * r, hy - 14 + math.sin(a) * r * 0.8
            cv.poly([(x, y - 4), (x + 3, y), (x, y + 4), (x - 3, y)],
                    C("#ffd38a"), "tangan_kiri")
    return cv.finish()

def draw_lying(name, cfg, s, still=False):
    """Rebah penuh: kepala di kiri, badan memanjang, senjata terlepas."""
    parts = LIMBS.get(BASE.get(name, name))
    cv = Canvas(120, 160, s, parts)
    coat = mat(cfg["coat_c"]); pants = mat(cfg["pants"])
    gy = 150
    # mantel menyebar di lantai
    cv.poly([(26, gy - 6), (58, gy - 16), (96, gy - 8), (104, gy + 3),
             (60, gy + 6), (28, gy + 5)], coat[0], "torso")
    # kaki memanjang kanan
    for dy, part, m in ((-8, "kaki_kanan", pants), (-2, "kaki_kiri",
                        tuple(shade(c, 0.8) for c in pants))):
        cv.seg((62, gy + dy), (84, gy + dy + 1), 10, 8, m, part)
        cv.seg((84, gy + dy + 1), (100, gy + dy + 2), 8, 6, m, part)
        cv.poly([(98, gy + dy - 3), (104, gy + dy - 6), (108, gy + dy + 3),
                 (99, gy + dy + 5)], mat("#2e2620")[1], part)
    # torso miring
    cv.poly([(30, gy - 20), (58, gy - 24), (68, gy - 10), (64, gy + 2),
             (34, gy + 2), (26, gy - 8)], coat[1], "torso")
    cv.poly([(30, gy - 20), (46, gy - 22), (46, gy + 2), (34, gy + 2),
             (26, gy - 8)], coat[2], "torso")
    cv.line((34, gy - 14), (62, gy - 12), 4, mat(cfg["accent"])[1], "torso")
    # lengan sprawl
    cv.seg((38, gy - 16), (24, gy - 4), 10, 8, coat, "tangan_kanan")
    cv.ellipse(21, gy - 2, 4.4, 4, mat(cfg["skin"])[1], "tangan_kanan")
    cv.seg((44, gy - 20), (56, gy - 30), 10, 8, coat, "tangan_kiri")
    cv.ellipse(58, gy - 32, 4.4, 4, mat(cfg["skin"])[1], "tangan_kiri")
    # kepala miring di lantai (profil ke atas)
    j = {"head": (24, gy - 22)}
    draw_head(cv, cfg, j, "side", hurt=True)
    # senjata terlepas di lantai
    if not still:
        cv.line((66, gy + 4), (92, gy + 6), 4, mat("#8a8f99")[1], "tangan_kiri")
    else:
        cv.line((70, gy + 5), (94, gy + 4), 4, mat("#8a8f99")[0], "tangan_kiri")
    return cv.finish()

# ---------------- anjing ----------------
def draw_dog(name, cfg, pose_name, i, s):
    parts = LIMBS["dog"]
    cv = Canvas(160, 120, s, parts)
    fur = mat(cfg["coat_c"])
    dark = tuple(shade(c, 0.62) for c in fur)
    gy = 112
    bob = [0, -1, -2, -1][i % 4] if pose_name == "idle" else 0
    lunge = 0; crouch = 0; head_dy = bob; jaw = 0; tail_up = 0
    leg_ph = [0, 0, 0, 0]
    if pose_name == "walk":
        ph = i / 6 * math.tau
        leg_ph = [math.sin(ph), math.sin(ph + math.pi),
                  math.sin(ph + math.pi), math.sin(ph)]
        bob = -abs(math.cos(ph)) * 2
    elif pose_name == "attack":
        seq = [(0, 2, 0), (-4, 4, 2), (6, -2, 8), (14, 0, 12), (10, 2, 6), (2, 1, 2)]
        lunge, crouch, jaw = seq[i]
    elif pose_name == "skill":
        seq = [(0, 2, 0, 0), (0, 0, 4, 6), (-2, -2, 8, 12), (-2, -2, 10, 16),
               (0, 0, 6, 10), (0, 1, 2, 4)]
        lunge, crouch, jaw, tail_up = seq[i]
        head_dy = -jaw * 0.7
    elif pose_name == "hurt":
        lunge, crouch, jaw = [(-6, 4, 6), (-3, 7, 3), (0, 3, 1)][i]
        head_dy = 5
    if pose_name == "death" and i >= 3:
        # rebah menyamping
        cv.poly([(30, gy - 8), (70, gy - 20), (118, gy - 12), (126, gy + 2),
                 (70, gy + 5), (34, gy + 4)], fur[0], "torso")
        cv.poly([(34, gy - 14), (76, gy - 22), (112, gy - 14), (104, gy - 2),
                 (44, gy - 2)], fur[1], "torso")
        for x, part in ((52, "kaki_depan_kanan"), (66, "kaki_depan_kiri"),
                        (96, "kaki_belakang_kanan"), (108, "kaki_belakang_kiri")):
            cv.seg((x, gy - 8), (x - 12, gy + 2), 8, 6, fur, part)
        cv.ellipse(34, gy - 14, 17, 12, fur[1], "kepala")
        cv.poly([(20, gy - 18), (6, gy - 10), (20, gy - 4)], fur[1], "rahang")
        cv.ellipse(30, gy - 18, 3, 3, C("#181008"), "kepala")
        cv.poly([(40, gy - 24), (48, gy - 34), (52, gy - 22)], fur[0], "kepala")
        draw_chain(cv, (118, gy - 10), (140, gy - 2), "ekor_sengat", sag=2)
        return cv.finish()
    if pose_name == "death":
        crouch = [4, 10, 18][i]; head_dy = [4, 9, 14][i]; lunge = [0, -3, -5][i]
    body_y = 62 + bob + crouch
    # ekor sengat melengkung ke atas belakang
    tx, ty = 122 + lunge, body_y - 8
    pts = [(tx, ty), (tx + 14, ty - 14 - tail_up), (tx + 18, ty - 30 - tail_up),
           (tx + 10, ty - 42 - tail_up)]
    for a, b in zip(pts, pts[1:]):
        cv.line(a, b, 7, fur[1], "ekor_sengat")
    cv.poly([(pts[-1][0] - 6, pts[-1][1] + 2), (pts[-1][0] + 2, pts[-1][1] - 13),
             (pts[-1][0] + 7, pts[-1][1] + 4)], mat("#d8c9a5")[1], "ekor_sengat")
    # kaki jauh
    leg_defs = [(52, "kaki_depan_kanan", dark, 0), (108, "kaki_belakang_kanan", dark, 2)]
    for x, part, m, pi in leg_defs:
        sw = leg_ph[pi] * 13
        lift = max(0, math.cos(i / 6 * math.tau + pi * math.pi)) * 6 \
            if pose_name == "walk" else 0
        hip = (x + lunge, body_y + 12)
        knee = (x + lunge + sw * 0.5 + (5 if x < 80 else -6), 88 + crouch * 0.4 - lift * 0.4)
        ank = (x + lunge + sw, gy - 4 - lift)
        cv.seg(hip, knee, 10, 7.5, m, part)
        cv.seg(knee, ank, 7.5, 5.5, m, part)
        cv.poly([(ank[0] - 3, ank[1] - 2), (ank[0] + 4, ank[1] - 2),
                 (ank[0] - 8, ank[1] + 4), (ank[0] - 3, ank[1] + 5)], m[0], part)
    # badan: dada besar, perut menyempit, paha belakang
    cv.poly([(44 + lunge, body_y - 16), (78 + lunge, body_y - 20),
             (116 + lunge, body_y - 14), (126 + lunge, body_y + 2),
             (112 + lunge, body_y + 16), (72 + lunge, body_y + 18),
             (46 + lunge, body_y + 12), (38 + lunge, body_y - 2)], fur[1], "torso")
    cv.poly([(44 + lunge, body_y - 16), (78 + lunge, body_y - 20),
             (84 + lunge, body_y + 18), (46 + lunge, body_y + 12),
             (38 + lunge, body_y - 2)], fur[2], "torso")
    cv.poly([(100 + lunge, body_y - 17), (116 + lunge, body_y - 14),
             (126 + lunge, body_y + 2), (112 + lunge, body_y + 16),
             (100 + lunge, body_y + 17)], fur[0], "torso")
    # rusuk + bulu kasar punggung
    for k in range(4):
        x = 66 + lunge + k * 13
        cv.line((x, body_y - 12), (x - 4, body_y + 12), 2.4, fur[0], "torso")
    for k in range(7):
        x = 50 + lunge + k * 11
        cv.poly([(x, body_y - 18), (x + 5, body_y - 27 - (k % 2) * 4),
                 (x + 9, body_y - 17)], fur[0], "torso")
    if cfg["elite"]:
        steel = mat("#98a2b0")
        for k in range(3):
            x = 62 + lunge + k * 22
            cv.poly([(x, body_y - 19), (x + 19, body_y - 18), (x + 17, body_y + 4),
                     (x + 2, body_y + 5)], steel[1], "torso")
            cv.poly([(x, body_y - 19), (x + 8, body_y - 19), (x + 7, body_y + 5),
                     (x + 2, body_y + 5)], steel[2], "torso")
            cv.ellipse(x + 10, body_y - 6, 2.6, 2.6, mat("#b08d3e")[2], "torso")
    # kaki dekat
    for x, part, pi in ((60, "kaki_depan_kiri", 1), (116, "kaki_belakang_kiri", 3)):
        sw = leg_ph[pi] * 13
        lift = max(0, math.cos(i / 6 * math.tau + pi * math.pi)) * 6 \
            if pose_name == "walk" else 0
        hip = (x + lunge, body_y + 12)
        knee = (x + lunge + sw * 0.5 + (6 if x < 80 else -7), 88 + crouch * 0.4 - lift * 0.4)
        ank = (x + lunge + sw, gy - 4 - lift)
        cv.seg(hip, knee, 11, 8, fur, part)
        cv.seg(knee, ank, 8, 6, fur, part)
        cv.poly([(ank[0] - 3, ank[1] - 2), (ank[0] + 5, ank[1] - 2),
                 (ank[0] - 9, ank[1] + 4), (ank[0] - 3, ank[1] + 5)], fur[0], part)
        for t in range(3):
            cv.line((ank[0] - 8 + t * 3, ank[1] + 4), (ank[0] - 11 + t * 3, ank[1] + 6),
                    1.8, mat("#d8c9a5")[1], part)
    # kepala besar: tengkorak, moncong, rahang terbuka, telinga, mata
    hx, hy = 40 + lunge, body_y - 14 + head_dy
    cv.poly([(hx + 16, hy - 14), (hx + 24, hy + 6), (hx + 12, hy + 20),
             (hx - 8, hy + 16), (hx - 14, hy - 4), (hx - 2, hy - 16)],
            fur[1], "kepala")
    cv.poly([(hx - 2, hy - 16), (hx + 10, hy - 15), (hx + 8, hy + 18),
             (hx - 8, hy + 16), (hx - 14, hy - 4)], fur[2], "kepala")
    # telinga tegak robek
    cv.poly([(hx + 2, hy - 14), (hx + 10, hy - 30), (hx + 16, hy - 13)], fur[0], "kepala")
    cv.poly([(hx + 6, hy - 15), (hx + 10, hy - 25), (hx + 13, hy - 14)],
            mat("#8a5a4a")[1], "kepala")
    cv.poly([(hx - 10, hy - 12), (hx - 8, hy - 26), (hx + 1, hy - 14)], fur[1], "kepala")
    # moncong atas + hidung
    cv.poly([(hx - 12, hy - 6), (hx - 34, hy + 0), (hx - 36, hy + 7),
             (hx - 14, hy + 9)], fur[1], "kepala")
    cv.poly([(hx - 12, hy - 6), (hx - 34, hy + 0), (hx - 35, hy + 3),
             (hx - 14, hy + 3)], fur[2], "kepala")
    cv.ellipse(hx - 35, hy + 3, 5, 4.4, C("#14100e"), "kepala")
    # gigi atas
    for t in range(4):
        x = hx - 32 + t * 6
        cv.poly([(x, hy + 8), (x + 4.4, hy + 8), (x + 2, hy + 15)], C("#e8ddc4"), "rahang")
    cv.poly([(hx - 14, hy + 6), (hx - 22, hy + 8), (hx - 19, hy + 18)],
            C("#e8ddc4"), "rahang")  # taring besar
    # rahang bawah terbuka + lidah
    jy = hy + 12 + jaw
    cv.poly([(hx - 10, hy + 12), (hx - 32, jy), (hx - 34, jy + 6),
             (hx - 12, jy + 8), (hx + 2, hy + 18)], fur[0], "rahang")
    if jaw > 2:
        cv.poly([(hx - 28, jy - 1), (hx - 12, jy + 1), (hx - 16, jy + 7),
                 (hx - 27, jy + 5)], mat("#a84a52")[1], "rahang")
    for t in range(3):
        x = hx - 29 + t * 6
        cv.poly([(x, jy + 1), (x + 4, jy + 1), (x + 2, jy - 5)], C("#e8ddc4"), "rahang")
    # mata + alis + bekas luka
    cv.line((hx - 12, hy - 9), (hx + 2, hy - 6), 3.4, fur[0], "kepala")
    cv.ellipse(hx - 5, hy - 3, 3.6, 3.2, C("#e8a34e"), "kepala")
    cv.ellipse(hx - 6, hy - 3, 1.7, 2.2, C("#14100e"), "kepala")
    cv.line((hx + 8, hy - 12), (hx + 3, hy + 2), 2.2, mat("#b98a7a")[1], "kepala")
    # kalung duri / rantai putus
    for k in range(5):
        x = hx + 14 + k * 2
        y = hy + 8 + k * 4.4
        cv.poly([(x, y), (x + 8, y + 3), (x + 1, y + 6)],
                mat("#b08d3e" if cfg["elite"] else "#6e7683")[1], "torso")
    return cv.finish()

# ---------------- portrait bust tinta ----------------
PORTRAITS = {
    # gear/face mengikuti sprite; ekspresi: brow (marah+), mouth (-1..1)
    "hero": dict(cfg="hero", brow=1, mouth=-0.3, fw=25),
    "sela": dict(cfg="sela", brow=0.4, mouth=-0.1, fw=23),
    "guard": dict(cfg="guard", brow=1.4, mouth=-0.5, fw=26),
    "guard_elite": dict(cfg="guard_elite", brow=1.6, mouth=-0.6, fw=27),
    "sipir": dict(cfg="sipir", brow=0, mouth=0, fw=26),
    "sipir_sumur": dict(cfg="sipir_sumur", brow=0, mouth=0, fw=26),
    "penakar": dict(cfg="penakar", brow=0.8, mouth=-0.2, fw=27),
    "prisoner": dict(cfg="prisoner", brow=0.6, mouth=-0.4, fw=24),
    "cultist": dict(cfg="cultist", brow=0, mouth=0, fw=23),
    "cultist_elite": dict(cfg="cultist_elite", brow=0, mouth=0, fw=23),
    "boss": dict(cfg="boss", brow=1.2, mouth=-0.4, fw=24),
    "wraith": dict(cfg="wraith", brow=0, mouth=0, fw=23),
    "sela_wraith": dict(cfg="sela_wraith", brow=-0.4, mouth=-0.2, fw=22),
    "bram": dict(cfg="guard", gear="hat_brim", coat_c="#5c4a38", accent="#b08d3e",
                 beard=True, brow=0.8, mouth=-0.3, fw=27, accessory="key"),
    "petugas": dict(cfg="guard", gear="cap_tall", coat_c="#333f55",
                    accent="#b08d3e", brow=0.2, mouth=-0.1, fw=23,
                    glasses=True, accessory="clipboard", skin="#d8b28c"),
    "tahanan2": dict(cfg="prisoner", brow=1.0, mouth=-0.6, fw=25),
    "pemuja": dict(cfg="cultist", brow=0, mouth=0, fw=23),
    "garam": dict(cfg="prisoner", coat_c="#6b5f47", accent="#d8c9a5",
                  brow=0.5, mouth=-0.3, fw=25, accessory="salt"),
    "dog": dict(dog="dog"),
    "dog_elite": dict(dog="dog_elite"),
}

def draw_portrait(name, s=2):
    spec = PORTRAITS[name]
    cv = Canvas(144, 180, s)
    # latar: bidang gelap berlapis + cahaya jendela kiri + arsiran kanan
    cv.rect(0, 0, 144, 180, C("#241e2a"))
    cv.poly([(0, 0), (62, 0), (34, 180), (0, 180)], C("#3a3230"))
    cv.poly([(8, 0), (44, 0), (24, 130), (4, 130)], C("#54483c"))
    for i in range(16):
        x = 96 + (i % 5) * 9
        y = 58 + i * 7
        cv.line((x, y), (x + 16, y - 9), 1.6, C("#17131e"))
    cv.rect(0, 158, 144, 22, C("#17131e"))
    if "dog" in spec:
        cfg = DOGS[spec["dog"]]
        fur = mat(cfg["coat_c"])
        # bust anjing 3/4: kepala besar + dada
        cv.poly([(28, 180), (40, 128), (104, 128), (118, 180)], fur[0])
        cv.poly([(28, 180), (40, 128), (72, 128), (72, 180)], fur[1])
        cv.ellipse(72, 82, 42, 40, fur[1])
        cv.poly([(30, 82), (38, 48), (72, 42), (72, 122), (44, 118)], fur[2])
        cv.poly([(44, 52), (52, 14), (70, 44)], fur[0])   # telinga
        cv.poly([(52, 46), (56, 26), (64, 44)], mat("#8a5a4a")[1])
        cv.poly([(96, 50), (112, 20), (116, 56)], fur[0])
        cv.poly([(38, 92), (10, 104), (12, 118), (42, 116)], fur[1])  # moncong
        cv.ellipse(14, 108, 8, 7, C("#14100e"))
        for t in range(4):
            x = 18 + t * 8
            cv.poly([(x, 116), (x + 6, 116), (x + 3, 126)], C("#e8ddc4"))
        cv.poly([(34, 112), (44, 114), (38, 130)], C("#e8ddc4"))
        for sgn, ex in ((-1, 54), (1, 92)):
            cv.line((ex - 10, 66), (ex + 10, 70), 5, fur[0])
            cv.ellipse(ex, 78, 6, 5.5, C("#e8a34e"))
            cv.ellipse(ex - 1, 78, 3, 4, C("#14100e"))
        cv.line((96, 52), (86, 84), 3.4, mat("#b98a7a")[1])
        for k in range(6):
            x = 44 + k * 11
            cv.poly([(x, 132), (x + 10, 138), (x + 2, 144)],
                    mat("#b08d3e" if cfg["elite"] else "#6e7683")[1])
        return cv.finish(outline_w=0, rim=False)[0]
    cfg = dict(ACTORS[spec["cfg"]])
    for k in ("gear", "coat_c", "accent", "beard", "skin"):
        if k in spec:
            cfg[k] = spec[k]
    coat = mat(cfg["coat_c"]); accent = mat(cfg["accent"])
    skin = mat(cfg["skin"]); hair = mat(cfg["hair"])
    cx, hy = 70, 70
    fw = spec["fw"] + 8; fh = 38
    # bahu/dada berkostum memenuhi bingkai bawah
    cv.poly([(6, 180), (20, 132), (cx - 30, 116), (cx + 32, 116),
             (126, 134), (140, 180)], coat[1])
    cv.poly([(6, 180), (20, 132), (cx - 30, 116), (cx - 2, 116), (cx - 2, 180)],
            coat[2])
    cv.poly([(cx + 26, 118), (126, 134), (140, 180), (cx + 26, 180)], coat[0])
    # lipatan kain + arsiran bahu kanan
    for i in range(5):
        x = 30 + i * 8
        cv.line((x, 140 + i * 4), (x - 8, 176), 2.2, coat[0])
    for i in range(7):
        cv.line((104 + i * 4, 142 + i * 5), (118 + i * 3, 136 + i * 5), 1.8,
                shade(coat[0], 0.7))
    # leher + kerah
    cv.poly([(cx - 11, hy + fh - 8), (cx + 12, hy + fh - 8), (cx + 10, 124),
             (cx - 9, 124)], skin[0])
    cv.poly([(cx - 11, hy + fh - 8), (cx + 1, hy + fh - 8), (cx + 1, 124),
             (cx - 9, 124)], skin[1])
    if cfg.get("scarf"):
        cv.poly([(cx - 24, 116), (cx + 24, 116), (cx + 16, 140), (cx - 16, 140)],
                mat("#8f2f24")[1])
        cv.poly([(cx - 24, 116), (cx, 116), (cx, 140), (cx - 16, 140)],
                mat("#c44a38")[1])
        cv.poly([(cx + 8, 138), (cx + 22, 138), (cx + 26, 172), (cx + 12, 174)],
                mat("#8a2a20")[1])
    elif cfg.get("armor"):
        steel = mat("#98a2b0")
        cv.poly([(cx - 34, 122), (cx + 34, 122), (cx + 28, 180), (cx - 28, 180)],
                steel[1])
        cv.poly([(cx - 34, 122), (cx - 4, 122), (cx - 4, 180), (cx - 28, 180)],
                steel[2])
        cv.line((cx, 126), (cx, 180), 3, steel[0])
        cv.ellipse(cx, 148, 10, 10, mat("#8f2f24")[1])
    elif cfg.get("apron"):
        apron = mat("#5c4630")
        cv.poly([(cx - 28, 124), (cx + 28, 124), (cx + 32, 180), (cx - 32, 180)],
                apron[1])
        cv.poly([(cx - 28, 124), (cx - 4, 124), (cx - 4, 180), (cx - 32, 180)],
                apron[2])
        cv.rect(cx - 16, 152, 32, 20, apron[0])
    else:
        inner = mat("#d8c9a5", 0.6, 1.12)
        cv.poly([(cx - 16, 116), (cx + 16, 116), (cx + 6, 180), (cx - 6, 180)],
                inner[1])
        cv.poly([(cx - 16, 116), (cx, 116), (cx, 180), (cx - 6, 180)], inner[2])
        for i in range(3):
            cv.ellipse(cx + 13, 140 + i * 16, 3, 3, mat("#b08d3e")[1])
    if cfg.get("sash"):
        cv.line((cx - 44, 128), (cx + 40, 176), 17, accent[1])
        cv.line((cx - 44, 122), (cx + 40, 170), 5, accent[2])
    if cfg.get("pendant"):
        px, py = cx, 138
        cv.line((px - 14, 118), (px, py - 6), 3, mat("#8a8f99")[1])
        cv.line((px + 14, 118), (px, py - 6), 3, mat("#8a8f99")[1])
        if cfg["pendant"] == "crescent":
            cv.ellipse(px, py + 6, 13, 13, mat("#c49a42")[2])
            cv.ellipse(px + 6, py + 2, 11, 11, coat[1])
        elif cfg["pendant"] in ("sun", "sun_big"):
            r = 13 if cfg["pendant"] == "sun_big" else 11
            for k in range(8):
                a = k * math.tau / 8
                cv.line((px + math.cos(a) * r, py + 6 + math.sin(a) * r),
                        (px + math.cos(a) * (r + 8), py + 6 + math.sin(a) * (r + 8)),
                        4.4, mat("#c49a42")[2])
            cv.ellipse(px, py + 6, r, r, mat("#c49a42")[1])
            cv.ellipse(px, py + 6, r * 0.45, r * 0.45, mat("#631c28")[1])
        else:
            cv.ellipse(px, py + 8, 13, 15, mat("#b02a30")[1])
            cv.ellipse(px - 4, py + 2, 5, 6, mat("#e06a5a")[2])
    if spec.get("accessory") == "key":
        cv.ellipse(112, 146, 11, 11, mat("#b08d3e")[1])
        cv.ellipse(112, 146, 6.5, 6.5, coat[0])
        cv.line((112, 156), (112, 176), 5, mat("#b08d3e")[2])
        cv.rect(112, 166, 9, 5, mat("#b08d3e")[1])
    elif spec.get("accessory") == "clipboard":
        cv.rect(98, 134, 38, 46, mat("#5c4630")[1])
        cv.rect(102, 138, 30, 38, mat("#d8c9a5")[1])
        for i in range(4):
            cv.line((106, 146 + i * 8), (128, 146 + i * 8), 2.4, mat("#77694f")[0])
        cv.line((106, 170), (122, 170), 3, mat("#8f2f24")[1])
    elif spec.get("accessory") == "salt":
        cv.poly([(102, 180), (108, 146), (130, 146), (136, 180)], mat("#77694f")[1])
        cv.ellipse(119, 144, 13, 6, C("#e8e2d2"))
        for dx, dy in ((-6, 158), (4, 166), (-2, 172)):
            cv.poly([(119 + dx, dy - 4), (123 + dx, dy), (119 + dx, dy + 4),
                     (115 + dx, dy)], C("#e8e2d2"))
    # kepala besar 3/4
    j = {"head": (cx, hy)}
    big = dict(cfg)
    big["head"] = (fw, fh)
    draw_head(cv, big, j, "front")
    if spec.get("glasses"):
        for sgn in (-1, 1):
            ex = cx + sgn * fw * 0.40
            cv.ellipse(ex, hy - 1, 11, 11, mat("#b08d3e")[1])
            cv.ellipse(ex, hy - 1, 8.6, 8.6, skin[2])
            cv.ellipse(ex, hy - 1, 3.4, 4.2, C("#181008"))
        cv.line((cx - fw * 0.4 + 10, hy - 4), (cx + fw * 0.4 - 10, hy - 4), 3,
                mat("#b08d3e")[1])
    if cfg["gear"] == "cap_tall":
        cv.poly([(cx - fw - 3, hy - fh * 0.52), (cx - fw * 0.9, hy - fh - 16),
                 (cx + fw * 0.9, hy - fh - 16), (cx + fw + 3, hy - fh * 0.52)],
                mat(cfg["coat_c"])[1])
        cv.rect(cx - fw - 3, hy - fh * 0.66, fw * 2 + 6, 6, mat("#b08d3e")[1])
        cv.poly([(cx - fw - 5, hy - fh * 0.52), (cx + fw + 5, hy - fh * 0.52),
                 (cx + fw, hy - fh * 0.36), (cx - fw, hy - fh * 0.36)],
                mat("#23232c")[1])
    # rim amber sisi kiri wajah/bahu
    cv.line((cx - fw - 2, hy - fh * 0.4), (cx - fw + 2, hy + fh * 0.5), 3, RIM)
    cv.line((22, 134), (10, 176), 3.4, RIM)
    return cv.finish(outline_w=0, rim=False)[0]

# ---------------- perakitan sheet ----------------
EXPLORE_ROWS = [("idle", 4), ("walk_down", 6), ("walk_up", 6),
                ("walk_side", 6), ("attack", 6), ("hurt", 3), ("death", 6)]
BATTLE_ROWS = [("idle", 4), ("attack", 6), ("skill", 6), ("hurt", 3),
               ("death", 6)]

def humanoid_frame(name, cfg, row, i, s):
    if row == "idle":
        return draw_humanoid(name, cfg, pose_idle(i), "front", s,
                             ang=WEAPON_ANG["idle"][i])
    if row == "walk_down":
        p = pose_walk(i); p["hem_sway"] = [-3, 0, 3, 3, 0, -3][i]
        return draw_humanoid(name, cfg, p, "front", s, ang=-8 + [-6, 0, 6][i % 3])
    if row == "walk_up":
        p = pose_walk(i); p["hem_sway"] = [3, 0, -3, -3, 0, 3][i]
        return draw_humanoid(name, cfg, p, "back", s, ang=-8)
    if row == "walk_side":
        return draw_humanoid(name, cfg, pose_walk(i, True), "side", s,
                             ang=-14 + [-8, 0, 8][i % 3])
    if row == "attack":
        return draw_humanoid(name, cfg, pose_attack(i), "front", s,
                             ang=WEAPON_ANG["attack"][i])
    if row == "skill":
        return draw_humanoid(name, cfg, pose_skill(i), "front", s,
                             ang=WEAPON_ANG["skill"][i], skill_fx=(i in (2, 3, 4)))
    if row == "hurt":
        return draw_humanoid(name, cfg, pose_hurt(i), "front", s, ang=-20,
                             hurt=True)
    if row == "death":
        if i >= 4:
            return draw_lying(name, cfg, s, still=(i == 5))
        return draw_humanoid(name, cfg, pose_death(i), "front", s,
                             ang=[-40, -10, 10, 30][i], hurt=True)
    raise ValueError(row)

def build_sheet(name, kind):
    """kind explore: sel file 144x192 (skala 1.2), battle 240x320 (skala 2).
    Anjing sel 96x72 / 160x120 (skala 0.6 / 1 dari desain 160x120)."""
    is_dog = name in DOGS
    rows = EXPLORE_ROWS if kind == "explore" else BATTLE_ROWS
    if is_dog:
        cw, ch = (96, 72) if kind == "explore" else (160, 120)
        s = cw / 160.0
    else:
        cw, ch = (144, 192) if kind == "explore" else (240, 320)
        s = cw / 120.0
    sheet = Image.new("RGBA", (cw * 6, ch * len(rows)), (0, 0, 0, 0))
    mask = Image.new("RGBA", sheet.size, (0, 0, 0, 0)) \
        if kind == "battle" and name in MASK_KINDS else None
    frames = []
    for r, (row, count) in enumerate(rows):
        for i in range(6):
            if i >= count:
                frames.append(Image.new("RGBA", (cw, ch), (0, 0, 0, 0)))
                continue
            if is_dog:
                drow = {"walk_down": "walk", "walk_up": "walk",
                        "walk_side": "walk"}.get(row, row)
                img, m = draw_dog(name, DOGS[name], drow, i, s)
            else:
                img, m = humanoid_frame(name, ACTORS[name], row, i, s)
            sheet.paste(img, (i * cw, r * ch))
            if mask is not None and m is not None:
                mask.paste(m, (i * cw, r * ch))
            frames.append(img)
    return sheet, mask, frames

def save_piskel(name, frames):
    cw, ch = frames[0].size
    chunks = []
    for f in frames:
        buf = io.BytesIO()
        f.save(buf, "PNG")
        chunks.append({"layout": [[len(chunks)]],
                       "base64PNG": "data:image/png;base64," +
                       base64.b64encode(buf.getvalue()).decode()})
    layer = {"name": "Layer 1", "opacity": 1, "frameCount": len(frames),
             "chunks": chunks}
    doc = {"modelVersion": 2, "piskel": {
        "name": name, "description": "Penjara Tudor v34 overhaul karakter",
        "fps": 10, "height": ch, "width": cw,
        "layers": [json.dumps(layer)]}}
    with open(os.path.join(PISKEL, name + ".piskel"), "w") as fh:
        json.dump(doc, fh)

def contact_sheet(names, fname, cell=(150, 210), cols=5, portrait=False):
    rows = math.ceil(len(names) / cols)
    out = Image.new("RGB", (cols * cell[0], rows * cell[1]), (26, 23, 33))
    d = ImageDraw.Draw(out)
    for idx, name in enumerate(names):
        x, y = (idx % cols) * cell[0], (idx // cols) * cell[1]
        if portrait:
            im = Image.open(os.path.join(ART, f"{name}_portrait.png"))
        else:
            im = Image.open(os.path.join(ART, f"{name}_battle_sheet.png"))
            im = im.crop((0, 0, im.width // 6, im.height // 5))
        im.thumbnail((cell[0] - 12, cell[1] - 30))
        out.paste(im, (x + (cell[0] - im.width) // 2, y + 24), im)
        d.text((x + 8, y + 6), name, fill=(240, 220, 170))
    out.save(os.path.join(QC, fname))

def silhouette_sheet(names, fname):
    cell, cols = (150, 210), 5
    rows = math.ceil(len(names) / cols)
    out = Image.new("RGB", (cols * cell[0], rows * cell[1]), (216, 201, 165))
    d = ImageDraw.Draw(out)
    for idx, name in enumerate(names):
        x, y = (idx % cols) * cell[0], (idx // cols) * cell[1]
        im = Image.open(os.path.join(ART, f"{name}_battle_sheet.png"))
        im = im.crop((0, 0, im.width // 6, im.height // 5))
        a = np.asarray(im)[:, :, 3] > 128
        sil = Image.fromarray(np.where(a[:, :, None],
                                       np.array([0, 0, 0, 255], np.uint8),
                                       np.array([216, 201, 165, 255], np.uint8)
                                       ).astype(np.uint8), "RGBA")
        sil.thumbnail((cell[0] - 12, cell[1] - 30))
        out.paste(sil, (x + (cell[0] - sil.width) // 2, y + 24))
        d.text((x + 8, y + 6), name, fill=(20, 16, 12))
    out.save(os.path.join(QC, fname))

def main():
    os.makedirs(QC, exist_ok=True)
    names = list(ACTORS) + list(DOGS)
    report = {}
    for name in names:
        for kind in ("explore", "battle"):
            sheet, mask, frames = build_sheet(name, kind)
            sheet.save(os.path.join(ART, f"{name}_{kind}_sheet.png"))
            if mask is not None:
                mask.save(os.path.join(MASK, f"{name}_battle_mask.png"))
                # verifikasi alpha mask == alpha sheet
                sa = np.asarray(sheet)[:, :, 3] > 128
                ma = np.asarray(mask)[:, :, 3] > 128
                report[f"{name}_mask_alpha_eq"] = bool((sa == ma).all())
            save_piskel(f"{name}_{kind}", frames)
        print("sheet", name)
    for name in PORTRAITS:
        img = draw_portrait(name)
        img.save(os.path.join(ART, f"{name}_portrait.png"))
        save_piskel(f"{name}_portrait", [img])
        print("portrait", name)
    contact_sheet(names, "karakter-v34.png")
    silhouette_sheet(names, "siluet-v34.png")
    contact_sheet(list(PORTRAITS), "portrait-v34.png", cell=(150, 210),
                  cols=5, portrait=True)
    # strip animasi hero + guard (semua baris battle)
    for name in ("hero", "guard", "boss", "dog"):
        im = Image.open(os.path.join(ART, f"{name}_battle_sheet.png"))
        im.thumbnail((1200, 900))
        bg = Image.new("RGB", im.size, (26, 23, 33))
        bg.paste(im, (0, 0), im)
        bg.save(os.path.join(QC, f"anim-{name}-v34.png"))
    with open(os.path.join(QC, "manifest-v34.json"), "w") as fh:
        json.dump(report, fh, indent=1)
    print("mask alpha semua sama:", all(report.values()))

if __name__ == "__main__":
    main()
