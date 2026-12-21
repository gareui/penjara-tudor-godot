#!/usr/bin/env python3
"""v108 siklus 75: gambar ulang musuh dari nol per identitas (skill
penjara-tudor-pixel-art): boss/cultist(+elite)/sipir(+sumur/isolasi)/
dog(+elite)/wraith/sela_wraith/guard_elite. Siluet beda per tokoh
(bukan template recolor), lengan turun berayun, kaki melangkah,
portrait bust penuh tinta arsiran, mask battle dari tag bagian anatomi
sesuai urutan _limb_defs (tangan kanan musuh = kiri layar).
Grid desain 72x96 (explore sel 144x192, battle 240x320), dog 96x72
(explore 96x72, battle 160x120). Api: tidak ada pada musuh (lilin
fisik cultist saja; api pemain hanya Pyromaniac Seq.7 di VFX).
"""
from PIL import Image, ImageDraw
import math, os

ROOT = os.path.join(os.path.dirname(__file__), "..")
ART = os.path.join(ROOT, "assets/art")
MASK = os.path.join(ROOT, "assets/mask")

INK = (14, 12, 16, 255)
BONE = (216, 200, 168, 255); BONE_SH = (164, 146, 116, 255); BONE_LT = (238, 226, 196, 255)
SKIN = (196, 150, 112, 255); SKIN_SH = (146, 104, 74, 255); SKIN_LT = (226, 186, 146, 255)
PALE = (206, 198, 188, 255); PALE_SH = (150, 144, 146, 255)
STEEL = (172, 180, 188, 255); STEEL_SH = (104, 112, 122, 255); STEEL_DK = (58, 62, 70, 255)
BRASS = (178, 138, 62, 255); GOLD = (212, 164, 72, 255)
BLOOD = (122, 30, 34, 255); BLOOD_SH = (78, 18, 24, 255); BLOOD_LT = (164, 52, 48, 255)
# boss: indigo gelap + topeng belah tulang/hitam + cravat merah
BOSS_COAT = (56, 48, 98, 255); BOSS_COAT_SH = (36, 30, 66, 255); BOSS_COAT_LT = (90, 78, 134, 255)
BOSS_CAPE = (42, 36, 80, 255)
# cultist: jubah merah anggur, wajah cat tulang
CULT_ROBE = (104, 30, 36, 255); CULT_ROBE_SH = (64, 18, 24, 255); CULT_ROBE_LT = (140, 48, 48, 255)
CULT_ELITE = (84, 20, 34, 255); CULT_ELITE_SH = (50, 12, 22, 255); CULT_ELITE_LT = (118, 34, 50, 255)
# sipir: besi abu + tabard biru-abu; sumur lumut; isolasi pucat
SIP_IRON = (128, 136, 146, 255); SIP_IRON_SH = (80, 86, 96, 255); SIP_IRON_LT = (172, 180, 188, 255)
SIP_TAB = (52, 64, 88, 255); SIP_TAB_SH = (34, 42, 62, 255)
SUMUR_IRON = (92, 112, 96, 255); SUMUR_SH = (56, 72, 60, 255); SUMUR_LT = (130, 152, 130, 255)
MOSS = (84, 104, 62, 255); WET = (70, 96, 110, 255)
ISO_IRON = (150, 158, 152, 255); ISO_SH = (96, 104, 100, 255); ISO_LT = (192, 198, 190, 255)
# wraith kabut biru; sela wraith pucat ungu
WRAITH = (52, 68, 104, 255); WRAITH_SH = (30, 40, 68, 255); WRAITH_LT = (92, 116, 156, 255)
FOG = (120, 142, 178, 255)
SELAW = (146, 140, 182, 255); SELAW_SH = (94, 88, 130, 255); SELAW_LT = (196, 192, 220, 255)
# guard elite
GE_UNI = (44, 56, 84, 255); GE_UNI_SH = (28, 36, 58, 255); GE_UNI_LT = (68, 84, 114, 255)
# dog
DOG_FUR = (96, 70, 46, 255); DOG_SH = (62, 44, 28, 255); DOG_LT = (132, 100, 66, 255)
DOG_BELLY = (150, 122, 88, 255)
PANTS = (66, 60, 54, 255); PANTS_SH = (44, 40, 38, 255); BOOT = (26, 20, 18, 255)
LANT_GLASS = (255, 205, 120, 255); LANT_CORE = (255, 240, 196, 255); LANT_IRON = (36, 34, 38, 255)

BASE_PARTS = ["kepala", "torso", "tangan_kanan", "tangan_kiri", "kaki_kanan", "kaki_kiri"]
PARTS = {
    "boss": BASE_PARTS + ["topeng"],
    "cultist": BASE_PARTS + ["lentera_lilin"],
    "cultist_elite": BASE_PARTS + ["lentera_lilin"],
    "sipir": BASE_PARTS + ["perisai", "rantai_borgol"],
    "sipir_isolasi": BASE_PARTS + ["perisai", "rantai_borgol"],
    "sipir_sumur": BASE_PARTS + ["ember_sumur", "rantai_basah"],
    "wraith": BASE_PARTS + ["sayap_kabut", "panji"],
    "sela_wraith": BASE_PARTS + ["rantai", "kerudung"],
    "guard_elite": BASE_PARTS + ["gelang_kunci"],
    "dog": ["kepala", "rahang", "torso", "kaki_depan_kanan", "kaki_depan_kiri",
            "kaki_belakang_kanan", "kaki_belakang_kiri", "ekor_sengat"],
    "dog_elite": ["kepala", "rahang", "torso", "kaki_depan_kanan", "kaki_depan_kiri",
                  "kaki_belakang_kanan", "kaki_belakang_kiri", "ekor_sengat"],
}


def mask_col(idx):
    return ((idx + 1) * 24, (idx * 67 + 40) % 256, (idx * 131 + 90) % 256, 255)


class C:
    """Kanvas desain (dw x dh) dirender ke (w x h) + layer mask bagian."""
    def __init__(self, w, h, dw=72, dh=96, parts=None):
        self.w, self.h, self.dw, self.dh = w, h, dw, dh
        self.sx, self.sy = w / dw, h / dh
        self.s = self.sy
        self.im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        self.parts = parts
        self.mk = Image.new("RGBA", (w, h), (0, 0, 0, 0)) if parts else None
        self.md = ImageDraw.Draw(self.mk) if parts else None
        self.part = None

    def X(self, x): return x * self.sx
    def Y(self, y): return y * self.sy

    def _both(self, fn, *a, **k):
        fn(self.d, *a, **k)
        if self.md is not None and self.part in (self.parts or []):
            k2 = dict(k); k2["fill"] = mask_col(self.parts.index(self.part))
            fn(self.md, *a, **k2)

    def rect(self, x0, y0, x1, y1, col):
        self._both(lambda d, **k: d.rectangle(
            [self.X(x0), self.Y(y0), max(self.X(x0), self.X(x1) - 1),
             max(self.Y(y0), self.Y(y1) - 1)], **k), fill=col)

    def poly(self, pts, col):
        p = [(self.X(x), self.Y(y)) for x, y in pts]
        self._both(lambda d, **k: d.polygon(p, **k), fill=col)

    def line(self, pts, col, w=3):
        p = [(self.X(x), self.Y(y)) for x, y in pts]
        self._both(lambda d, **k: d.line(p, width=max(1, round(w * self.s)),
                                         joint="curve", **k), fill=col)

    def ell(self, x0, y0, x1, y1, col):
        self._both(lambda d, **k: d.ellipse(
            [self.X(x0), self.Y(y0), max(self.X(x0), self.X(x1) - 1),
             max(self.Y(y0), self.Y(y1) - 1)], **k), fill=col)

    def px(self, x, y, col):
        self.rect(x, y, x + 1, y + 1, col)

    def finish(self, scale=2):
        im = self.im
        a = im.split()[3]
        out = Image.new("RGBA", im.size, (0, 0, 0, 0))
        op = out.load(); ap = a.load()
        for y in range(self.h):
            for x in range(self.w):
                if ap[x, y] == 0:
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < self.w and 0 <= ny < self.h and ap[nx, ny] > 0:
                            op[x, y] = (70, 44, 20, 255) if dx == 1 and y % 3 else INK
                            break
        out.alpha_composite(im)
        res = out.resize((self.w * scale, self.h * scale), Image.NEAREST)
        if self.mk is None:
            return res
        mk = self.mk.copy(); mp = mk.load(); src = self.mk.load()
        for y in range(self.h):
            for x in range(self.w):
                if src[x, y][3] == 0 and op[x, y][3] > 0:
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < self.w and 0 <= ny < self.h and src[nx, ny][3] > 0:
                            mp[x, y] = src[nx, ny]; break
        return res, mk.resize((self.w * scale, self.h * scale), Image.NEAREST)


STEP = [(-3, 0, 3, -3), (-1, -2, 1, -1), (1, -3, -1, 0),
        (3, -3, -3, 0), (1, -1, -1, -2), (-1, 0, 1, -3)]
BOB = [0, 1, 0, 0, 1, 0]
SWING = [3, 1, -2, -3, -1, 2]


def pose(action, f, cx=36, hand_y=58, spread=16):
    """Pose bersama: tangan kanan layar-kiri, kiri layar-kanan."""
    bob = BOB[f] if action == "walk" else (1 if action == "idle" and f in (1, 2) else 0)
    lean = 0
    if action == "hurt":
        lean = -3
    elif action == "attack":
        lean = [-2, -3, 1, 3, 2, 0][f]
    elif action == "skill":
        lean = [0, -1, -2, 2, 1, 0][f]
    dy = bob + (3 if action == "hurt" and f == 1 else 0)
    sw = SWING[f] if action == "walk" else (1 if action == "idle" and f == 2 else 0)
    st = STEP[f] if action == "walk" else (0, 0, 0, 0)
    rh = (cx - spread, hand_y - sw)
    lh = (cx + spread, hand_y + sw)
    if action == "attack":
        rh = [(cx - spread, hand_y - 6), (cx - spread - 4, 30), (cx - spread - 2, 24),
              (cx + 6, 42), (cx + spread + 4, 50), (cx - spread + 4, hand_y)][f]
        lh = (cx + spread, hand_y + 2)
    elif action == "skill":
        rh = [(cx - spread, hand_y), (cx - spread - 2, 40), (cx - spread - 4, 26),
              (cx - spread - 2, 22), (cx - spread, 36), (cx - spread, hand_y)][f]
        lh = [(cx + spread, hand_y), (cx + spread + 2, 40), (cx + spread + 4, 26),
              (cx + spread + 2, 22), (cx + spread, 36), (cx + spread, hand_y)][f]
    elif action == "hurt":
        rh = (cx - spread + 6, 48); lh = (cx + spread - 6, 48)
    return {"bob": bob, "lean": lean, "dy": dy, "sw": sw, "st": st, "rh": rh, "lh": lh}


def legs(c, cx, dy, st, col=PANTS, col_sh=PANTS_SH, hip_y=58, spread=5, wdt=6, boot=BOOT):
    for side, (dx, dyy) in enumerate([(st[0], st[1]), (st[2], st[3])]):
        c.part = "kaki_kanan" if side == 0 else "kaki_kiri"
        hx = cx - spread + side * spread * 2
        fx = hx + dx
        c.line([(hx, hip_y + dy), (hx + dx // 2, 74), (fx, 90 + dyy)],
               col_sh if side == 0 else col, wdt)
        c.rect(fx - 3, 90 + dyy, fx + 4, 94 + dyy, boot)
        c.rect(fx - 3, 90 + dyy, fx + 4, 91 + dyy, (52, 42, 34, 255))


def arm(c, shoulder, hand, col, col_lt, part, skin=SKIN, wdt=6):
    c.part = part
    mx = (shoulder[0] + hand[0]) / 2 + (3 if hand[0] < shoulder[0] else -3)
    my = (shoulder[1] + hand[1]) / 2 + 4
    c.line([shoulder, (mx, my), hand], col, wdt)
    c.line([shoulder, (mx, my)], col_lt, 2)
    c.ell(hand[0] - 2, hand[1] - 2, hand[0] + 3, hand[1] + 3, skin)


def blade(c, x, y, ang, part="tangan_kanan", ln=13):
    c.part = part
    c.rect(x - 1, y - 2, x + 1, y + 2, (40, 30, 22, 255))
    if ang == 0:
        c.poly([(x - 1, y + 2), (x + 2, y + 2), (x + 1, y + 2 + ln)], STEEL)
    elif ang == 1:
        c.poly([(x - 1, y - 2), (x - ln, y), (x - 1, y + 2)], STEEL)
    elif ang == 2:
        c.poly([(x - 1, y - 2), (x + 2, y - 2), (x, y - 2 - ln)], STEEL)
    else:
        c.poly([(x, y), (x + ln, y + 7), (x + ln - 2, y + 10), (x - 1, y + 3)], STEEL)
    c.line([(x, y + 3), (x, y + 8)], STEEL_SH, 1) if ang == 0 else None


def chain(c, x, y, part, sway=0, col=STEEL_SH, n=7, rx=4, ry=6):
    c.part = part
    for i in range(n):
        a = i / n * math.tau
        cx = x + sway + round(math.cos(a) * rx)
        cy = y + 6 + round(math.sin(a) * ry)
        c.ell(cx - 2, cy - 2, cx + 2, cy + 2, col)
        c.px(cx, cy, INK)


def key_ring(c, x, y, part="gelang_kunci"):
    c.part = part
    for i in range(10):
        a = i / 10 * math.tau
        c.px(x + round(math.cos(a) * 6), y + round(math.sin(a) * 6), GOLD)
    for dx, ln in ((-5, 9), (0, 11), (5, 8)):
        c.rect(x + dx, y + 5, x + dx + 2, y + 5 + ln, BRASS)
        c.rect(x + dx, y + 5 + ln - 2, x + dx + 4, y + 5 + ln, GOLD)


def candle_lantern(c, x, y, sway=0):
    c.part = "lentera_lilin"
    c.line([(x, y), (x + sway, y + 3)], LANT_IRON, 1)
    c.rect(x - 3 + sway, y + 3, x + 4 + sway, y + 5, LANT_IRON)
    c.rect(x - 3 + sway, y + 5, x + 4 + sway, y + 13, LANT_GLASS)
    c.rect(x - 1 + sway, y + 7, x + 2 + sway, y + 12, LANT_CORE)
    c.rect(x - 3 + sway, y + 5, x - 2 + sway, y + 13, LANT_IRON)
    c.rect(x + 3 + sway, y + 5, x + 4 + sway, y + 13, LANT_IRON)
    c.rect(x - 3 + sway, y + 13, x + 4 + sway, y + 15, LANT_IRON)


def death_pose(c, f, cols, head):
    """Mati frame-by-frame: goyah -> lutut -> rebah miring, diam di akhir."""
    main, sh, lt = cols
    if f == 0:
        c.part = "torso"
        c.poly([(26, 34), (46, 30), (50, 62), (30, 66)], main)
        c.part = "kaki_kanan"; c.line([(32, 62), (28, 90)], PANTS_SH, 6)
        c.rect(25, 90, 32, 94, BOOT)
        c.part = "kaki_kiri"; c.line([(42, 62), (48, 88)], PANTS, 6)
        c.rect(45, 88, 52, 92, BOOT)
        head(c, 40, 24)
        return
    if f == 1:  # lutut jatuh
        c.part = "torso"
        c.poly([(24, 48), (46, 44), (50, 74), (26, 78)], main)
        c.part = "kaki_kanan"; c.line([(32, 74), (26, 90)], PANTS_SH, 6)
        c.rect(23, 90, 30, 94, BOOT)
        c.part = "kaki_kiri"; c.line([(42, 74), (46, 86), (52, 90)], PANTS, 6)
        c.rect(49, 90, 56, 94, BOOT)
        c.part = "tangan_kanan"; c.line([(26, 52), (18, 76)], sh, 6)
        head(c, 38, 38)
        return
    # rebah: badan mendatar, kepala kiri, kaki kanan, kelim mengendap
    sink = [0, 1, 1, 2][f - 2]
    c.part = "kaki_kanan"; c.line([(46, 84 + sink), (60, 86 + sink)], PANTS_SH, 6)
    c.rect(58, 83 + sink, 65, 88 + sink, BOOT)
    c.part = "kaki_kiri"; c.line([(46, 88 + sink), (58, 90 + sink)], PANTS, 6)
    c.rect(56, 87 + sink, 63, 92 + sink, BOOT)
    c.part = "torso"
    c.poly([(18, 76 + sink), (48, 74 + sink), (50, 88 + sink), (20, 90 + sink)], main)
    c.poly([(34, 74 + sink), (48, 74 + sink), (50, 88 + sink), (36, 89 + sink)], sh)
    c.line([(20, 78 + sink), (46, 76 + sink)], lt, 2)
    c.part = "tangan_kanan"; c.line([(24, 80 + sink), (14, 88 + sink)], sh, 5)
    c.part = "tangan_kiri"; c.line([(30, 76 + sink), (38, 68 + sink)], main, 5)
    head(c, 16, 78 + sink)


# ---------------- BOSS: tinggi kurus, topeng belah, jubah kerah tinggi ----
def boss_head(c, hx, hy, view="front"):
    if view == "back":
        c.part = "kepala"
        c.poly([(hx - 6, hy - 8), (hx + 6, hy - 8), (hx + 5, hy + 6), (hx - 5, hy + 6)], (30, 28, 34, 255))
        c.line([(hx, hy - 8), (hx, hy + 6)], BOSS_COAT_LT, 1)
        return
    # separuh kiri layar = wajah pucat (kepala), kanan = topeng tulang
    c.part = "kepala"
    c.poly([(hx - 7, hy - 9), (hx, hy - 10), (hx, hy + 8), (hx - 3, hy + 8),
            (hx - 6, hy + 3)], PALE)
    c.poly([(hx - 7, hy - 9), (hx, hy - 10), (hx, hy - 4), (hx - 6, hy - 3)], PALE_SH)
    c.rect(hx - 5, hy - 2, hx - 1, hy - 1, INK)          # alis
    c.px(hx - 3, hy + 1, (140, 30, 30, 255))             # mata merah kecil
    c.line([(hx - 1, hy + 1), (hx - 2, hy + 4)], PALE_SH, 1)
    c.rect(hx - 4, hy + 6, hx, hy + 7, (96, 52, 48, 255))  # mulut separuh
    c.part = "topeng"
    c.poly([(hx, hy - 10), (hx + 7, hy - 9), (hx + 6, hy + 3), (hx + 3, hy + 8),
            (hx, hy + 8)], BONE)
    c.poly([(hx + 4, hy - 9), (hx + 7, hy - 9), (hx + 6, hy + 3), (hx + 4, hy + 5)], BONE_SH)
    c.ell(hx + 1, hy - 2, hx + 6, hy + 3, INK)           # rongga mata topeng
    c.px(hx + 3, hy, (255, 90, 60, 255))
    c.line([(hx + 1, hy + 5), (hx + 5, hy + 5)], BONE_SH, 1)
    for i in range(3):
        c.px(hx + 1 + i * 2, hy + 6, INK)                # gigi topeng
    c.line([(hx, hy - 10), (hx, hy + 8)], INK, 1)        # belahan
    # mahkota duri besi tipis
    c.part = "kepala"
    for dx in (-6, -3, 0, 3, 6):
        c.poly([(hx + dx - 1, hy - 9), (hx + dx + 1, hy - 9), (hx + dx, hy - 15)], STEEL_DK)


def boss(c, view, action, f):
    if action == "death":
        return death_pose(c, f, (BOSS_COAT, BOSS_COAT_SH, BOSS_COAT_LT),
                          lambda cc, x, y: boss_head(cc, x, y))
    p = pose(action, f, spread=17, hand_y=56)
    dy, lean, cx = p["dy"], p["lean"], 36
    if view == "side":
        return boss_side(c, f, action, p)
    # jubah belakang melebar (torso) + kerah tinggi
    c.part = "torso"
    hem = p["sw"] // 2
    c.poly([(cx - 13 + lean, 26 + dy), (cx + 13 + lean, 26 + dy),
            (cx + 20 + hem, 88), (cx + 8 + hem, 84), (cx + hem, 90),
            (cx - 8 + hem, 84), (cx - 20 + hem, 88)], BOSS_CAPE)
    c.poly([(cx + 6 + lean, 26 + dy), (cx + 13 + lean, 26 + dy),
            (cx + 20 + hem, 88), (cx + 10 + hem, 85)], BOSS_COAT_SH)
    legs(c, cx, dy, p["st"], col=(40, 38, 52, 255), col_sh=(28, 26, 38, 255), spread=5)
    # lengan kanan (layar kiri) tongkat-pedang; kiri cakar terbuka
    arm(c, (cx - 11 + lean, 34 + dy), p["rh"], BOSS_COAT_SH, BOSS_COAT_LT,
        "tangan_kanan", skin=PALE)
    blade(c, p["rh"][0], p["rh"][1], [0, 2, 2, 3, 3, 0][f] if action == "attack" else 0, ln=15)
    arm(c, (cx + 11 + lean, 34 + dy), p["lh"], BOSS_COAT, BOSS_COAT_LT,
        "tangan_kiri", skin=PALE)
    c.part = "tangan_kiri"
    for dx in (-3, 0, 3):
        c.line([(p["lh"][0] + dx, p["lh"][1] + 2), (p["lh"][0] + dx * 2, p["lh"][1] + 7)], PALE_SH, 1)
    # torso ramping, rompi + cravat merah + rantai dada
    c.part = "torso"
    c.poly([(cx - 11 + lean, 30 + dy), (cx + 11 + lean, 30 + dy), (cx + 8, 54 + dy),
            (cx + 12 + hem, 76), (cx + 3 + hem, 72), (cx - 3 + hem, 76),
            (cx - 12 + hem, 74), (cx - 8, 54 + dy)], BOSS_COAT)
    c.poly([(cx + 4 + lean, 30 + dy), (cx + 11 + lean, 30 + dy), (cx + 8, 54 + dy),
            (cx + 12 + hem, 76), (cx + 5 + hem, 73)], BOSS_COAT_SH)
    if view == "front":
        c.poly([(cx - 4 + lean, 31 + dy), (cx + 4 + lean, 31 + dy), (cx + 2, 52 + dy),
                (cx - 2, 52 + dy)], (150, 140, 124, 255))
        c.poly([(cx - 3 + lean, 30 + dy), (cx + 3 + lean, 30 + dy), (cx + 1, 40 + dy),
                (cx - 1, 40 + dy)], BLOOD)               # cravat
        c.px(cx + lean, 33 + dy, GOLD)
        for i in range(5):                               # rantai dada miring
            c.px(cx - 8 + lean + i * 3, 42 + dy + i, BRASS)
        for by in (44, 49):
            c.px(cx - 5 + lean, by + dy, GOLD); c.px(cx + 5 + lean, by + dy, GOLD)
    else:
        c.line([(cx + lean, 32 + dy), (cx + hem, 74)], BOSS_COAT_SH, 2)
        c.poly([(cx - 8 + lean, 36 + dy), (cx + 8 + lean, 36 + dy), (cx, 48 + dy)], BOSS_CAPE)
    c.rect(cx - 8, 52 + dy, cx + 9, 56 + dy, (24, 20, 30, 255))
    c.rect(cx - 2, 53 + dy, cx + 3, 56 + dy, GOLD)
    # lengan di atas jubah agar terbaca + mask tangan tidak tertutup
    arm(c, (cx - 11 + lean, 34 + dy), p["rh"], BOSS_COAT_SH, BOSS_COAT_LT,
        "tangan_kanan", skin=PALE)
    blade(c, p["rh"][0], p["rh"][1], [0, 2, 2, 3, 3, 0][f] if action == "attack" else 0, ln=15)
    arm(c, (cx + 11 + lean, 34 + dy), p["lh"], BOSS_COAT, BOSS_COAT_LT,
        "tangan_kiri", skin=PALE)
    c.part = "tangan_kiri"
    for dx in (-3, 0, 3):
        c.line([(p["lh"][0] + dx, p["lh"][1] + 2), (p["lh"][0] + dx * 2, p["lh"][1] + 7)], PALE_SH, 1)
    # kerah tinggi di belakang kepala
    c.part = "torso"
    c.poly([(cx - 12 + lean, 32 + dy), (cx - 9 + lean, 14 + dy), (cx - 4 + lean, 28 + dy)], BOSS_CAPE)
    c.poly([(cx + 12 + lean, 32 + dy), (cx + 9 + lean, 14 + dy), (cx + 4 + lean, 28 + dy)], BOSS_CAPE)
    boss_head(c, cx + lean, 20 + dy, view)


def boss_side(c, f, action, p):
    dy, cx = p["dy"], 34
    c.part = "torso"
    c.poly([(cx - 6, 26 + dy), (cx + 8, 28 + dy), (cx + 2, 88), (cx - 16, 86),
            (cx - 10, 50 + dy)], BOSS_CAPE)              # jubah menyeret belakang
    legs(c, cx + 2, dy, p["st"], col=(40, 38, 52, 255), col_sh=(28, 26, 38, 255), spread=4)
    arm(c, (cx + 4, 36 + dy), (cx + 16, 54 + p["sw"]), BOSS_COAT, BOSS_COAT_LT,
        "tangan_kiri", skin=PALE)
    c.part = "torso"
    c.poly([(cx - 7, 30 + dy), (cx + 9, 30 + dy), (cx + 7, 56 + dy), (cx - 5, 74),
            (cx - 9, 54 + dy)], BOSS_COAT)
    c.poly([(cx + 3, 31 + dy), (cx + 8, 32 + dy), (cx + 5, 46 + dy)], BLOOD)
    arm(c, (cx + 2, 36 + dy), (cx + 18, 50 - p["sw"]), BOSS_COAT_SH, BOSS_COAT_LT,
        "tangan_kanan", skin=PALE)
    blade(c, cx + 18, 50 - p["sw"], 0, ln=14)
    c.part = "torso"
    c.poly([(cx - 8, 32 + dy), (cx - 6, 13 + dy), (cx + 1, 28 + dy)], BOSS_CAPE)
    boss_head(c, cx + 3, 20 + dy)


# ---------------- CULTIST: bungkuk, tudung, cat tulang, lentera lilin ----
def cultist_head(c, hx, hy, elite=False, view="front"):
    robe = CULT_ELITE if elite else CULT_ROBE
    robe_sh = CULT_ELITE_SH if elite else CULT_ROBE_SH
    c.part = "kepala"
    if view == "back":
        c.poly([(hx - 9, hy - 10), (hx + 9, hy - 10), (hx + 10, hy + 12), (hx - 10, hy + 12)], robe_sh)
        c.line([(hx, hy - 10), (hx, hy + 12)], robe, 2)
        return
    # tudung runcing
    c.poly([(hx - 10, hy + 12), (hx - 9, hy - 4), (hx - 2, hy - 13), (hx + 3, hy - 11),
            (hx + 9, hy - 3), (hx + 10, hy + 12), (hx + 5, hy + 8), (hx - 5, hy + 8)], robe)
    c.poly([(hx + 3, hy - 11), (hx + 9, hy - 3), (hx + 10, hy + 12), (hx + 5, hy + 8)], robe_sh)
    # wajah cat tulang di dalam tudung
    c.poly([(hx - 6, hy - 6), (hx + 6, hy - 6), (hx + 5, hy + 4), (hx + 2, hy + 9),
            (hx - 3, hy + 9), (hx - 6, hy + 3)], BONE)
    c.ell(hx - 5, hy - 3, hx - 1, hy + 2, INK)
    c.ell(hx + 1, hy - 3, hx + 5, hy + 2, INK)
    c.px(hx - 3, hy - 1, (255, 170, 80, 255)); c.px(hx + 3, hy - 1, (255, 170, 80, 255))
    c.poly([(hx - 1, hy + 2), (hx + 1, hy + 2), (hx, hy + 5)], INK)  # hidung tengkorak
    for i in range(4):
        c.rect(hx - 4 + i * 2, hy + 6, hx - 3 + i * 2, hy + 9, BONE_SH)
    c.line([(hx - 5, hy + 6), (hx + 5, hy + 6)], INK, 1)
    if elite:  # mahkota lilin mati (tidak menyala: bukan api Seq.7)
        for dx, ln in ((-8, 7), (-4, 10), (0, 12), (4, 10), (8, 7)):
            c.rect(hx + dx - 1, hy - 11 - ln, hx + dx + 1, hy - 10, BONE)
            c.px(hx + dx, hy - 12 - ln, INK)


def cultist(c, view, action, f, elite=False):
    robe = CULT_ELITE if elite else CULT_ROBE
    robe_sh = CULT_ELITE_SH if elite else CULT_ROBE_SH
    robe_lt = CULT_ELITE_LT if elite else CULT_ROBE_LT
    if action == "death":
        return death_pose(c, f, (robe, robe_sh, robe_lt),
                          lambda cc, x, y: cultist_head(cc, x, y, elite))
    p = pose(action, f, spread=15, hand_y=56)
    dy, cx = p["dy"], 36
    lean = p["lean"] + 2  # bungkuk ke depan tetap
    if view == "side":
        return cultist_side(c, f, action, p, elite)
    legs(c, cx, dy, p["st"], col=(52, 36, 34, 255), col_sh=(38, 26, 26, 255), spread=5)
    # lengan kanan pisau ritual; kiri lentera lilin
    arm(c, (cx - 10 + lean, 38 + dy), p["rh"], robe_sh, robe_lt, "tangan_kanan", skin=BONE_SH)
    blade(c, p["rh"][0], p["rh"][1], [0, 2, 2, 3, 3, 0][f] if action == "attack" else 0, ln=11)
    arm(c, (cx + 10 + lean, 38 + dy), p["lh"], robe, robe_lt, "tangan_kiri", skin=BONE_SH)
    candle_lantern(c, p["lh"][0], p["lh"][1] + 2, sway=p["sw"] // 2)
    # jubah melebar ke kelim robek, bahu sempit bungkuk
    c.part = "torso"
    hem = p["sw"] // 2
    c.poly([(cx - 11 + lean, 34 + dy), (cx + 11 + lean, 34 + dy), (cx + 13, 58 + dy),
            (cx + 17 + hem, 86), (cx + 9 + hem, 82), (cx + 4 + hem, 88),
            (cx - 3 + hem, 82), (cx - 9 + hem, 87), (cx - 17 + hem, 85),
            (cx - 13, 58 + dy)], robe)
    c.poly([(cx + 5 + lean, 34 + dy), (cx + 11 + lean, 34 + dy), (cx + 13, 58 + dy),
            (cx + 17 + hem, 86), (cx + 9 + hem, 82)], robe_sh)
    c.line([(cx - 10 + lean, 38 + dy), (cx - 12, 60 + dy), (cx - 15 + hem, 84)], robe_lt, 2)
    if view == "front":
        # tali pinggang + liontin cakram matahari kusam (logam, bukan api)
        c.rect(cx - 10, 54 + dy, cx + 11, 57 + dy, (58, 40, 26, 255))
        c.line([(cx - 4 + lean, 36 + dy), (cx, 46 + dy), (cx + 4 + lean, 36 + dy)], BRASS, 1)
        c.ell(cx - 4, 45 + dy, cx + 5, 54 + dy, GOLD if elite else BRASS)
        c.ell(cx - 2, 47 + dy, cx + 3, 52 + dy, robe_sh)
        for a in range(8):
            ang = a / 8 * math.tau
            c.px(cx + round(math.cos(ang) * 6), 49 + dy + round(math.sin(ang) * 6), GOLD)
        if elite:
            chain(c, cx - 12, 58 + dy, "torso", col=STEEL_SH, n=6, rx=3, ry=5)
    else:
        c.line([(cx + lean, 36 + dy), (cx + hem, 84)], robe_sh, 2)
        c.rect(cx - 6 + hem, 44 + dy, cx + 6 + hem, 52 + dy, robe_sh)
    arm(c, (cx - 10 + lean, 38 + dy), p["rh"], robe_sh, robe_lt, "tangan_kanan", skin=BONE_SH)
    blade(c, p["rh"][0], p["rh"][1], [0, 2, 2, 3, 3, 0][f] if action == "attack" else 0, ln=11)
    arm(c, (cx + 10 + lean, 38 + dy), p["lh"], robe, robe_lt, "tangan_kiri", skin=BONE_SH)
    candle_lantern(c, p["lh"][0], p["lh"][1] + 2, sway=p["sw"] // 2)
    cultist_head(c, cx + lean, 24 + dy, elite, view)


def cultist_side(c, f, action, p, elite):
    robe = CULT_ELITE if elite else CULT_ROBE
    robe_sh = CULT_ELITE_SH if elite else CULT_ROBE_SH
    robe_lt = CULT_ELITE_LT if elite else CULT_ROBE_LT
    dy, cx = p["dy"], 34
    legs(c, cx + 2, dy, p["st"], col=(52, 36, 34, 255), col_sh=(38, 26, 26, 255), spread=4)
    c.part = "torso"
    c.poly([(cx - 8, 34 + dy), (cx + 8, 36 + dy), (cx + 12, 86), (cx + 4, 82),
            (cx - 4, 87), (cx - 12, 84), (cx - 10, 54 + dy)], robe)
    c.poly([(cx - 8, 34 + dy), (cx - 2, 35 + dy), (cx - 6, 84), (cx - 12, 84)], robe_sh)
    arm(c, (cx + 4, 40 + dy), (cx + 16, 54 + p["sw"]), robe, robe_lt, "tangan_kiri", skin=BONE_SH)
    candle_lantern(c, cx + 16, 56 + p["sw"])
    arm(c, (cx + 2, 40 + dy), (cx + 18, 50 - p["sw"]), robe_sh, robe_lt, "tangan_kanan", skin=BONE_SH)
    blade(c, cx + 18, 50 - p["sw"], 0, ln=10)
    cultist_head(c, cx + 5, 24 + dy, elite)


# ---------------- SIPIR: helm celah, perisai, borgol rantai ---------------
def sipir_head(c, hx, hy, kind, view="front"):
    iron, iron_sh, iron_lt = {
        "sipir": (SIP_IRON, SIP_IRON_SH, SIP_IRON_LT),
        "sipir_sumur": (SUMUR_IRON, SUMUR_SH, SUMUR_LT),
        "sipir_isolasi": (ISO_IRON, ISO_SH, ISO_LT)}[kind]
    c.part = "kepala"
    if view == "back":
        c.poly([(hx - 8, hy - 10), (hx + 8, hy - 10), (hx + 9, hy + 8), (hx - 9, hy + 8)], iron_sh)
        c.rect(hx - 9, hy + 6, hx + 10, hy + 10, iron)
        return
    # helm ember: kubah + celah mata + lubang napas + pelindung leher
    c.poly([(hx - 8, hy + 8), (hx - 8, hy - 6), (hx - 4, hy - 11), (hx + 4, hy - 11),
            (hx + 8, hy - 6), (hx + 8, hy + 8)], iron)
    c.poly([(hx + 3, hy - 11), (hx + 8, hy - 6), (hx + 8, hy + 8), (hx + 4, hy + 8)], iron_sh)
    c.line([(hx - 7, hy - 6), (hx - 7, hy + 7)], iron_lt, 2)
    c.rect(hx - 6, hy - 2, hx + 7, hy + 1, INK)          # celah mata
    c.px(hx - 3, hy - 1, (255, 190, 110, 255)); c.px(hx + 3, hy - 1, (255, 190, 110, 255))
    for i in range(4):
        c.px(hx - 4 + i * 3, hy + 5, INK)                # lubang napas
    c.rect(hx - 9, hy + 8, hx + 10, hy + 12, iron_sh)    # pelindung leher
    c.rect(hx - 1, hy - 14, hx + 2, hy - 10, iron_sh)    # jambul besi pendek
    if kind == "sipir_sumur":
        for dx in (-7, -3, 4, 7):
            c.px(hx + dx, hy + 2, MOSS); c.px(hx + dx, hy + 3, WET)
    if kind == "sipir_isolasi":
        c.rect(hx - 8, hy - 8, hx + 9, hy - 5, ISO_SH)   # pita segel isolasi
        c.px(hx, hy - 7, BLOOD_LT)


def sipir(c, view, action, f, kind="sipir"):
    iron, iron_sh, iron_lt = {
        "sipir": (SIP_IRON, SIP_IRON_SH, SIP_IRON_LT),
        "sipir_sumur": (SUMUR_IRON, SUMUR_SH, SUMUR_LT),
        "sipir_isolasi": (ISO_IRON, ISO_SH, ISO_LT)}[kind]
    tab = SIP_TAB if kind == "sipir" else (SUMUR_SH if kind == "sipir_sumur" else ISO_SH)
    if action == "death":
        return death_pose(c, f, (iron, iron_sh, iron_lt),
                          lambda cc, x, y: sipir_head(cc, x, y, kind))
    p = pose(action, f, spread=18, hand_y=54)
    dy, lean, cx = p["dy"], p["lean"], 36
    if view == "side":
        return sipir_side(c, f, action, p, kind)
    legs(c, cx, dy, p["st"], col=(56, 58, 64, 255), col_sh=(40, 42, 48, 255),
         spread=7, wdt=8)
    # lengan kanan (layar kiri) memegang perisai; kiri rantai borgol/ember
    arm(c, (cx - 13 + lean, 36 + dy), p["rh"], iron_sh, iron_lt, "tangan_kanan",
        skin=SKIN_SH, wdt=8)
    arm(c, (cx + 13 + lean, 36 + dy), p["lh"], iron, iron_lt, "tangan_kiri",
        skin=SKIN_SH, wdt=8)
    # torso lebar berlapis besi + tabard
    c.part = "torso"
    c.poly([(cx - 15 + lean, 30 + dy), (cx + 15 + lean, 30 + dy), (cx + 13, 56 + dy),
            (cx + 10, 66 + dy), (cx - 10, 66 + dy), (cx - 13, 56 + dy)], iron)
    c.poly([(cx + 7 + lean, 30 + dy), (cx + 15 + lean, 30 + dy), (cx + 13, 56 + dy),
            (cx + 10, 66 + dy), (cx + 6, 66 + dy)], iron_sh)
    c.ell(cx - 17 + lean, 28 + dy, cx - 8 + lean, 38 + dy, iron_lt)   # pauldrons
    c.ell(cx + 8 + lean, 28 + dy, cx + 17 + lean, 38 + dy, iron)
    if view == "front":
        c.poly([(cx - 6 + lean, 32 + dy), (cx + 6 + lean, 32 + dy), (cx + 5, 64 + dy),
                (cx, 68 + dy), (cx - 5, 64 + dy)], tab)
        c.line([(cx + lean, 36 + dy), (cx, 62 + dy)], iron_lt, 1)
        c.px(cx + lean, 44 + dy, GOLD)
        for ry in (38, 46, 54):
            c.line([(cx - 13 + lean, ry + dy), (cx - 7 + lean, ry + dy)], iron_sh, 1)
            c.line([(cx + 7 + lean, ry + dy), (cx + 13 + lean, ry + dy)], iron_sh, 1)
    else:
        c.line([(cx + lean, 32 + dy), (cx, 66 + dy)], iron_sh, 2)
        c.rect(cx - 8, 40 + dy, cx + 8, 48 + dy, tab)
    c.rect(cx - 12, 56 + dy, cx + 13, 60 + dy, (36, 28, 22, 255))
    c.rect(cx - 3, 57 + dy, cx + 4, 60 + dy, BRASS)
    # perisai / pintu-perisai di tangan kanan (layar kiri)
    sx, sy = p["rh"][0] - 4, p["rh"][1] - 6
    if kind == "sipir_sumur":
        # gulungan rantai basah di bahu kanan (layar kiri atas)
        c.part = "rantai_basah"
        for r in (8, 6, 4):
            for i in range(10):
                a = i / 10 * math.tau
                c.px(cx - 16 + lean + round(math.cos(a) * r),
                     34 + dy + round(math.sin(a) * r), STEEL_SH if r > 4 else WET)
        # ember sumur di tangan kiri
        ex, ey = p["lh"][0], p["lh"][1] + 2
        c.part = "ember_sumur"
        c.line([(ex - 6, ey), (ex, ey - 5), (ex + 6, ey)], STEEL_SH, 1)
        c.poly([(ex - 7, ey), (ex + 7, ey), (ex + 5, ey + 12), (ex - 5, ey + 12)], (96, 74, 50, 255))
        c.rect(ex - 7, ey, ex + 8, ey + 3, (64, 48, 32, 255))
        c.rect(ex - 5, ey + 3, ex + 6, ey + 6, WET)
        c.line([(ex - 6, ey + 7), (ex + 6, ey + 7)], STEEL_SH, 1)
        for dx in (-4, 0, 4):
            c.px(ex + dx, ey + 14, WET)
    elif kind == "sipir_isolasi":
        c.part = "perisai"  # perisai-pintu besar berjeruji
        c.poly([(sx - 8, sy - 12), (sx + 8, sy - 12), (sx + 8, sy + 26),
                (sx, sy + 32), (sx - 8, sy + 26)], ISO_IRON)
        c.poly([(sx + 3, sy - 12), (sx + 8, sy - 12), (sx + 8, sy + 26), (sx, sy + 32),
                (sx + 3, sy + 28)], ISO_SH)
        for dx in (-5, -1, 3):
            c.rect(sx + dx, sy - 8, sx + dx + 2, sy + 8, INK)  # jeruji celah
        c.rect(sx - 8, sy + 12, sx + 9, sy + 15, ISO_SH)
        c.ell(sx - 3, sy + 16, sx + 4, sy + 23, BRASS)         # gembok
        c.px(sx, sy + 19, INK)
        chain(c, p["lh"][0], p["lh"][1], "rantai_borgol", sway=p["sw"] // 2)
    else:
        c.part = "perisai"
        c.poly([(sx - 9, sy - 10), (sx + 9, sy - 10), (sx + 8, sy + 14),
                (sx, sy + 24), (sx - 8, sy + 14)], SIP_IRON)
        c.poly([(sx + 3, sy - 10), (sx + 9, sy - 10), (sx + 8, sy + 14), (sx, sy + 24),
                (sx + 3, sy + 18)], SIP_IRON_SH)
        c.line([(sx - 8, sy - 9), (sx + 8, sy - 9)], SIP_IRON_LT, 2)
        c.ell(sx - 4, sy - 2, sx + 5, sy + 7, BLOOD)           # lambang segel merah
        c.px(sx, sy + 2, GOLD)
        for dx, dyy in ((-7, -8), (7, -8), (-7, 12), (7, 12)):
            c.px(sx + dx, sy + dyy, BRASS)
        chain(c, p["lh"][0], p["lh"][1], "rantai_borgol", sway=p["sw"] // 2)
        c.part = "rantai_borgol"
        c.ell(p["lh"][0] - 3, p["lh"][1] + 12, p["lh"][0] + 4, p["lh"][1] + 18, STEEL_SH)
    if kind != "sipir_sumur":
        c.part = "tangan_kanan"
        c.line([(cx - 13 + lean, 38 + dy), (sx - 6, sy + 2)], iron_sh, 7)
        c.ell(sx - 10, sy - 3, sx - 3, sy + 5, SKIN_SH)
        c.line([(sx - 8, sy - 2), (sx - 8, sy + 4)], iron_lt, 2)
    sipir_head(c, cx + lean, 20 + dy, kind, view)


def sipir_side(c, f, action, p, kind):
    iron, iron_sh, iron_lt = {
        "sipir": (SIP_IRON, SIP_IRON_SH, SIP_IRON_LT),
        "sipir_sumur": (SUMUR_IRON, SUMUR_SH, SUMUR_LT),
        "sipir_isolasi": (ISO_IRON, ISO_SH, ISO_LT)}[kind]
    dy, cx = p["dy"], 34
    legs(c, cx + 2, dy, p["st"], col=(56, 58, 64, 255), col_sh=(40, 42, 48, 255),
         spread=5, wdt=8)
    c.part = "torso"
    c.poly([(cx - 9, 30 + dy), (cx + 10, 30 + dy), (cx + 9, 58 + dy), (cx - 7, 64 + dy),
            (cx - 10, 48 + dy)], iron)
    c.poly([(cx + 4, 30 + dy), (cx + 10, 30 + dy), (cx + 9, 58 + dy), (cx + 4, 60 + dy)], iron_sh)
    c.ell(cx - 4, 27 + dy, cx + 8, 38 + dy, iron_lt)
    arm(c, (cx + 4, 38 + dy), (cx + 17, 52 + p["sw"]), iron, iron_lt, "tangan_kiri",
        skin=SKIN_SH, wdt=8)
    if kind == "sipir_sumur":
        c.part = "ember_sumur"
        ex, ey = cx + 17, 54 + p["sw"]
        c.poly([(ex - 6, ey), (ex + 6, ey), (ex + 4, ey + 11), (ex - 4, ey + 11)], (96, 74, 50, 255))
        c.rect(ex - 5, ey + 2, ex + 5, ey + 5, WET)
        c.part = "rantai_basah"
        for i in range(8):
            a = i / 8 * math.tau
            c.px(cx - 8 + round(math.cos(a) * 6), 36 + dy + round(math.sin(a) * 6), WET)
    else:
        chain(c, cx + 17, 52 + p["sw"], "rantai_borgol")
    arm(c, (cx + 2, 38 + dy), (cx + 15, 50 - p["sw"]), iron_sh, iron_lt, "tangan_kanan",
        skin=SKIN_SH, wdt=8)
    if kind != "sipir_sumur":
        c.part = "perisai"
        sx, sy = cx + 18, 44 - p["sw"]
        c.poly([(sx - 3, sy - 12), (sx + 6, sy - 10), (sx + 6, sy + 16), (sx, sy + 24),
                (sx - 3, sy + 14)], iron)
        c.ell(sx - 1, sy, sx + 5, sy + 7, BLOOD)
    sipir_head(c, cx + 3, 20 + dy, kind)


# ---------------- WRAITH: sayap kabut + panji punggung, tanpa kaki utuh --
def wraith_head(c, hx, hy, view="front"):
    c.part = "kepala"
    if view == "back":
        c.poly([(hx - 8, hy - 10), (hx + 8, hy - 10), (hx + 9, hy + 12), (hx - 9, hy + 12)], WRAITH_SH)
        return
    c.poly([(hx - 9, hy + 12), (hx - 8, hy - 5), (hx - 2, hy - 12), (hx + 4, hy - 10),
            (hx + 8, hy - 4), (hx + 9, hy + 12), (hx + 4, hy + 7), (hx - 4, hy + 7)], WRAITH_SH)
    c.poly([(hx - 5, hy - 6), (hx + 5, hy - 6), (hx + 4, hy + 5), (hx, hy + 9),
            (hx - 4, hy + 5)], (16, 18, 28, 255))        # wajah gelap
    c.px(hx - 3, hy, (255, 214, 120, 255)); c.px(hx + 3, hy, (255, 214, 120, 255))
    c.rect(hx - 4, hy - 2, hx - 1, hy - 1, WRAITH_LT)
    c.rect(hx + 1, hy - 2, hx + 4, hy - 1, WRAITH_LT)


def wraith(c, view, action, f):
    if action == "death":
        return death_pose(c, f, (WRAITH, WRAITH_SH, WRAITH_LT),
                          lambda cc, x, y: wraith_head(cc, x, y))
    p = pose(action, f, spread=15, hand_y=54)
    dy = p["dy"] - 2  # melayang
    lean, cx = p["lean"], 36
    if view == "side":
        return wraith_side(c, f, action, p)
    # panji di punggung (layar kanan): tiang + kain robek
    c.part = "panji"
    px_ = cx + 20
    c.line([(px_, 18 + dy), (px_, 74)], (52, 40, 30, 255), 3)
    c.poly([(px_, 20 + dy), (px_ + 13, 24 + dy), (px_ + 10, 34 + dy), (px_ + 13, 42 + dy),
            (px_, 44 + dy)], BLOOD_SH)
    c.poly([(px_, 20 + dy), (px_ + 13, 24 + dy), (px_ + 11, 30 + dy), (px_, 30 + dy)], BLOOD)
    c.ell(px_ + 3, 27 + dy, px_ + 9, 34 + dy, GOLD)
    c.px(px_, 16 + dy, GOLD)
    # sayap kabut (layar kiri): tiga lapis bulu robek
    c.part = "sayap_kabut"
    flap = [0, -2, -3, -1][f] if action == "idle" else (p["sw"] // 2)
    for i, (ln, yy) in enumerate([(26, 30), (30, 40), (24, 50)]):
        c.poly([(cx - 8 + lean, yy + dy), (cx - 8 - ln, yy - 8 + dy + flap),
                (cx - 12 - ln + 6, yy + 2 + dy + flap), (cx - 10 + lean, yy + 8 + dy)],
               WRAITH_LT if i == 0 else (WRAITH if i == 1 else WRAITH_SH))
    # sayap kecil kanan belakang panji
    c.poly([(cx + 8 + lean, 34 + dy), (cx + 24, 28 + dy + flap), (cx + 18, 42 + dy),
            (cx + 10 + lean, 46 + dy)], WRAITH_SH)
    # kaki kabut: dua ujung robek (kaki_kanan/kiri tetap bisa ditarget)
    for side, dx in enumerate((-5, 5)):
        c.part = "kaki_kanan" if side == 0 else "kaki_kiri"
        sway = p["sw"] if side == 0 else -p["sw"]
        c.poly([(cx + dx - 4, 62 + dy), (cx + dx + 4, 62 + dy),
                (cx + dx + 2 + sway, 88), (cx + dx + sway, 82),
                (cx + dx - 3 + sway, 90)], WRAITH_SH if side == 0 else WRAITH)
    arm(c, (cx - 10 + lean, 36 + dy), p["rh"], WRAITH_SH, WRAITH_LT, "tangan_kanan",
        skin=FOG, wdt=5)
    arm(c, (cx + 10 + lean, 36 + dy), p["lh"], WRAITH, WRAITH_LT, "tangan_kiri",
        skin=FOG, wdt=5)
    for hand in (p["rh"], p["lh"]):  # cakar kabut panjang
        c.part = "tangan_kanan" if hand is p["rh"] else "tangan_kiri"
        for dx in (-3, 0, 3):
            c.line([(hand[0] + dx, hand[1] + 2), (hand[0] + dx * 2, hand[1] + 9)], FOG, 1)
    c.part = "torso"
    hem = p["sw"] // 2
    c.poly([(cx - 11 + lean, 32 + dy), (cx + 11 + lean, 32 + dy), (cx + 12, 56 + dy),
            (cx + 14 + hem, 74), (cx + 6 + hem, 68), (cx + hem, 76),
            (cx - 6 + hem, 68), (cx - 14 + hem, 73), (cx - 12, 56 + dy)], WRAITH)
    c.poly([(cx + 5 + lean, 32 + dy), (cx + 11 + lean, 32 + dy), (cx + 12, 56 + dy),
            (cx + 14 + hem, 74), (cx + 7 + hem, 69)], WRAITH_SH)
    if view == "front":
        c.poly([(cx - 4 + lean, 34 + dy), (cx + 4 + lean, 34 + dy), (cx + 2, 54 + dy),
                (cx - 2, 54 + dy)], WRAITH_SH)
        for by in (40, 46, 52):
            c.px(cx - 4 + lean, by + dy, GOLD); c.px(cx + 4 + lean, by + dy, GOLD)
        c.rect(cx - 9, 54 + dy, cx + 10, 58 + dy, (30, 26, 36, 255))
        c.rect(cx - 2, 55 + dy, cx + 3, 58 + dy, GOLD)
    else:
        c.line([(cx + lean, 34 + dy), (cx + hem, 72)], WRAITH_SH, 2)
    wraith_head(c, cx + lean, 22 + dy, view)


def wraith_side(c, f, action, p):
    dy, cx = p["dy"] - 2, 34
    c.part = "panji"
    c.line([(cx - 12, 18 + dy), (cx - 12, 72)], (52, 40, 30, 255), 3)
    c.poly([(cx - 12, 20 + dy), (cx - 25, 25 + dy), (cx - 22, 42 + dy), (cx - 12, 44 + dy)], BLOOD_SH)
    c.part = "sayap_kabut"
    for i, (ln, yy) in enumerate([(24, 32), (28, 42), (20, 52)]):
        c.poly([(cx - 4, yy + dy), (cx - 4 - ln, yy - 8 + dy), (cx - 6, yy + 8 + dy)],
               WRAITH_LT if i == 0 else WRAITH)
    for side, dx in enumerate((-4, 5)):
        c.part = "kaki_kanan" if side == 0 else "kaki_kiri"
        c.poly([(cx + dx - 4, 62 + dy), (cx + dx + 4, 62 + dy), (cx + dx + 1, 89),
                (cx + dx - 3, 90)], WRAITH_SH if side == 0 else WRAITH)
    c.part = "torso"
    c.poly([(cx - 8, 32 + dy), (cx + 9, 32 + dy), (cx + 10, 58 + dy), (cx + 8, 74),
            (cx - 2, 68), (cx - 9, 72), (cx - 10, 52 + dy)], WRAITH)
    arm(c, (cx + 4, 38 + dy), (cx + 17, 52 + p["sw"]), WRAITH, WRAITH_LT, "tangan_kiri",
        skin=FOG, wdt=5)
    arm(c, (cx + 2, 38 + dy), (cx + 19, 48 - p["sw"]), WRAITH_SH, WRAITH_LT, "tangan_kanan",
        skin=FOG, wdt=5)
    wraith_head(c, cx + 4, 22 + dy)


# ---------------- SELA WRAITH: rambut pucat panjang, kerudung separuh -----
def selaw_head(c, hx, hy, view="front"):
    if view == "back":
        c.part = "kepala"
        c.poly([(hx - 8, hy - 10), (hx + 8, hy - 10), (hx + 10, hy + 22), (hx - 10, hy + 22)], SELAW_SH)
        return
    # rambut panjang asimetris (kiri layar lebih panjang)
    c.part = "kepala"
    c.poly([(hx - 9, hy + 20), (hx - 9, hy - 6), (hx - 3, hy - 11), (hx + 5, hy - 10),
            (hx + 9, hy - 4), (hx + 8, hy + 12), (hx + 4, hy + 6), (hx - 4, hy + 6)], SELAW)
    c.poly([(hx - 9, hy + 20), (hx - 9, hy - 6), (hx - 5, hy - 8), (hx - 5, hy + 14)], SELAW_SH)
    # wajah pucat separuh kiri
    c.poly([(hx - 5, hy - 6), (hx + 1, hy - 6), (hx + 1, hy + 8), (hx - 2, hy + 8),
            (hx - 5, hy + 3)], PALE)
    c.rect(hx - 4, hy - 2, hx - 1, hy - 1, SELAW_SH)
    c.px(hx - 3, hy + 1, (60, 50, 90, 255))
    c.rect(hx - 4, hy + 6, hx, hy + 7, (130, 90, 100, 255))
    # kerudung separuh kanan (bagian khusus)
    c.part = "kerudung"
    c.poly([(hx + 1, hy - 7), (hx + 7, hy - 5), (hx + 7, hy + 10), (hx + 3, hy + 13),
            (hx + 1, hy + 8)], SELAW_LT)
    c.poly([(hx + 4, hy - 6), (hx + 7, hy - 5), (hx + 7, hy + 10), (hx + 5, hy + 11)], SELAW)
    c.px(hx + 4, hy + 1, (60, 50, 90, 255))              # mata di balik kerudung
    c.line([(hx + 1, hy - 7), (hx + 1, hy + 8)], SELAW_SH, 1)
    c.px(hx - 7, hy - 8, GOLD)                           # jepit bulan kecil


def sela_wraith(c, view, action, f):
    if action == "death":
        return death_pose(c, f, (SELAW, SELAW_SH, SELAW_LT),
                          lambda cc, x, y: selaw_head(cc, x, y))
    p = pose(action, f, spread=14, hand_y=54)
    dy = p["dy"] - 2
    lean, cx = p["lean"], 36
    if view == "side":
        return selaw_side(c, f, action, p)
    for side, dx in enumerate((-5, 5)):                  # ujung gaun kabut = kaki
        c.part = "kaki_kanan" if side == 0 else "kaki_kiri"
        sway = p["sw"] if side == 0 else -p["sw"]
        c.poly([(cx + dx - 4, 64 + dy), (cx + dx + 4, 64 + dy),
                (cx + dx + 2 + sway, 88), (cx + dx - 3 + sway, 90)],
               SELAW_SH if side == 0 else SELAW)
    arm(c, (cx - 9 + lean, 36 + dy), p["rh"], SELAW_SH, SELAW_LT, "tangan_kanan",
        skin=PALE, wdt=5)
    chain(c, p["rh"][0], p["rh"][1], "rantai", sway=p["sw"] // 2, col=STEEL_SH)
    arm(c, (cx + 9 + lean, 36 + dy), p["lh"], SELAW, SELAW_LT, "tangan_kiri",
        skin=PALE, wdt=5)
    blade(c, p["lh"][0], p["lh"][1], 0, part="tangan_kiri", ln=10)
    c.part = "torso"
    hem = p["sw"] // 2
    c.poly([(cx - 10 + lean, 32 + dy), (cx + 10 + lean, 32 + dy), (cx + 11, 54 + dy),
            (cx + 16 + hem, 78), (cx + 7 + hem, 72), (cx + hem, 80),
            (cx - 7 + hem, 72), (cx - 16 + hem, 77), (cx - 11, 54 + dy)], SELAW)
    c.poly([(cx + 4 + lean, 32 + dy), (cx + 10 + lean, 32 + dy), (cx + 11, 54 + dy),
            (cx + 16 + hem, 78), (cx + 8 + hem, 73)], SELAW_SH)
    if view == "front":
        c.poly([(cx - 4 + lean, 33 + dy), (cx + 4 + lean, 33 + dy), (cx + 2, 52 + dy),
                (cx - 2, 52 + dy)], SELAW_LT)
        c.px(cx + lean, 40 + dy, GOLD)                   # liontin bulan
        c.ell(cx - 2 + lean, 38 + dy, cx + 3 + lean, 44 + dy, GOLD)
        c.ell(cx + lean, 38 + dy, cx + 4 + lean, 44 + dy, SELAW_LT)
        c.rect(cx - 8, 52 + dy, cx + 9, 55 + dy, SELAW_SH)
    else:
        c.line([(cx + lean, 34 + dy), (cx + hem, 76)], SELAW_SH, 2)
    arm(c, (cx - 9 + lean, 36 + dy), p["rh"], SELAW_SH, SELAW_LT, "tangan_kanan",
        skin=PALE, wdt=5)
    chain(c, p["rh"][0], p["rh"][1], "rantai", sway=p["sw"] // 2, col=STEEL_SH)
    arm(c, (cx + 9 + lean, 36 + dy), p["lh"], SELAW, SELAW_LT, "tangan_kiri",
        skin=PALE, wdt=5)
    blade(c, p["lh"][0], p["lh"][1], 0, part="tangan_kiri", ln=10)
    selaw_head(c, cx + lean, 22 + dy, view)


def selaw_side(c, f, action, p):
    dy, cx = p["dy"] - 2, 34
    for side, dx in enumerate((-4, 5)):
        c.part = "kaki_kanan" if side == 0 else "kaki_kiri"
        c.poly([(cx + dx - 4, 64 + dy), (cx + dx + 4, 64 + dy), (cx + dx + 1, 89),
                (cx + dx - 3, 90)], SELAW_SH if side == 0 else SELAW)
    c.part = "torso"
    c.poly([(cx - 8, 32 + dy), (cx + 9, 32 + dy), (cx + 11, 56 + dy), (cx + 10, 78),
            (cx - 2, 72), (cx - 12, 76), (cx - 10, 50 + dy)], SELAW)
    c.poly([(cx - 8, 32 + dy), (cx - 3, 32 + dy), (cx - 8, 74), (cx - 12, 76)], SELAW_SH)
    arm(c, (cx + 4, 38 + dy), (cx + 16, 52 + p["sw"]), SELAW, SELAW_LT, "tangan_kiri",
        skin=PALE, wdt=5)
    arm(c, (cx + 2, 38 + dy), (cx + 18, 48 - p["sw"]), SELAW_SH, SELAW_LT, "tangan_kanan",
        skin=PALE, wdt=5)
    chain(c, cx + 18, 48 - p["sw"], "rantai", col=STEEL_SH)
    selaw_head(c, cx + 4, 22 + dy)


# ---------------- GUARD ELITE: epaulet, selempang, jambul, kunci besar ---
def ge_head(c, hx, hy, view="front"):
    c.part = "kepala"
    if view == "back":
        c.poly([(hx - 6, hy - 6), (hx + 6, hy - 6), (hx + 5, hy + 7), (hx - 5, hy + 7)], (52, 38, 28, 255))
        c.rect(hx - 7, hy - 12, hx + 8, hy - 5, GE_UNI_SH)
        return
    c.poly([(hx - 6, hy - 6), (hx + 6, hy - 6), (hx + 5, hy + 5), (hx + 2, hy + 9),
            (hx - 3, hy + 9), (hx - 6, hy + 4)], SKIN)
    c.poly([(hx + 2, hy - 6), (hx + 6, hy - 6), (hx + 5, hy + 5), (hx + 2, hy + 9)], SKIN_SH)
    c.rect(hx - 6, hy - 6, hx + 7, hy - 3, SKIN_SH)      # bayangan topi
    c.rect(hx - 4, hy - 1, hx - 1, hy, INK); c.rect(hx + 2, hy - 1, hx + 5, hy, INK)
    c.px(hx - 3, hy + 1, INK); c.px(hx + 3, hy + 1, INK)
    c.rect(hx - 4, hy + 4, hx + 5, hy + 6, (52, 38, 28, 255))  # kumis tebal
    c.rect(hx - 2, hy + 7, hx + 3, hy + 8, (96, 58, 44, 255))
    c.rect(hx - 6, hy + 2, hx - 5, hy + 7, (52, 38, 28, 255))  # cambang
    # topi dinas + jambul merah + lencana
    c.poly([(hx - 7, hy - 6), (hx + 7, hy - 6), (hx + 6, hy - 13), (hx - 6, hy - 13)], GE_UNI)
    c.rect(hx - 7, hy - 9, hx + 8, hy - 6, BLOOD)
    c.rect(hx - 9, hy - 6, hx + 10, hy - 4, GE_UNI_SH)   # pet
    c.px(hx, hy - 11, GOLD)
    for i in range(4):
        c.poly([(hx - 2 + i, hy - 13), (hx + i, hy - 13), (hx - 1 + i, hy - 19 - (i % 2))], BLOOD_LT)


def guard_elite(c, view, action, f):
    if action == "death":
        return death_pose(c, f, (GE_UNI, GE_UNI_SH, GE_UNI_LT),
                          lambda cc, x, y: ge_head(cc, x, y))
    p = pose(action, f, spread=17, hand_y=56)
    dy, lean, cx = p["dy"], p["lean"], 36
    if view == "side":
        return ge_side(c, f, action, p)
    legs(c, cx, dy, p["st"], col=(44, 50, 66, 255), col_sh=(32, 36, 48, 255), spread=6, wdt=7)
    # tangan kanan tongkat besi, kiri gelang kunci besar
    arm(c, (cx - 12 + lean, 36 + dy), p["rh"], GE_UNI_SH, GE_UNI_LT, "tangan_kanan", wdt=7)
    c.part = "tangan_kanan"
    c.line([(p["rh"][0], p["rh"][1] - 4), (p["rh"][0] - 2, p["rh"][1] + 16)], STEEL_DK, 3)
    c.ell(p["rh"][0] - 3, p["rh"][1] - 8, p["rh"][0] + 3, p["rh"][1] - 2, BRASS)
    arm(c, (cx + 12 + lean, 36 + dy), p["lh"], GE_UNI, GE_UNI_LT, "tangan_kiri", wdt=7)
    key_ring(c, p["lh"][0], p["lh"][1] + 4)
    c.part = "torso"
    c.poly([(cx - 14 + lean, 31 + dy), (cx + 14 + lean, 31 + dy), (cx + 11, 56 + dy),
            (cx + 12, 68 + dy), (cx - 12, 68 + dy), (cx - 11, 56 + dy)], GE_UNI)
    c.poly([(cx + 6 + lean, 31 + dy), (cx + 14 + lean, 31 + dy), (cx + 11, 56 + dy),
            (cx + 12, 68 + dy), (cx + 6, 68 + dy)], GE_UNI_SH)
    # epaulet emas berumbai
    for sx in (cx - 15 + lean, cx + 9 + lean):
        c.rect(sx, 29 + dy, sx + 7, 33 + dy, GOLD)
        for i in range(4):
            c.px(sx + i * 2, 34 + dy, BRASS)
    if view == "front":
        # selempang merah diagonal + kancing dua baris
        c.poly([(cx - 10 + lean, 34 + dy), (cx - 4 + lean, 32 + dy), (cx + 10, 56 + dy),
                (cx + 4, 58 + dy)], BLOOD)
        c.poly([(cx - 10 + lean, 34 + dy), (cx - 7 + lean, 33 + dy), (cx + 7, 57 + dy),
                (cx + 4, 58 + dy)], BLOOD_LT)
        for by in (40, 46, 52):
            c.px(cx - 6 + lean, by + dy, GOLD); c.px(cx + 6 + lean, by + dy, GOLD)
        c.ell(cx - 3 + lean, 36 + dy, cx + 4 + lean, 43 + dy, GOLD)  # medali
        c.px(cx + lean, 39 + dy, BLOOD)
    else:
        c.line([(cx + lean, 33 + dy), (cx, 66 + dy)], GE_UNI_SH, 2)
    c.rect(cx - 11, 56 + dy, cx + 12, 60 + dy, (36, 28, 22, 255))
    c.rect(cx - 3, 57 + dy, cx + 4, 60 + dy, GOLD)
    ge_head(c, cx + lean, 21 + dy, view)


def ge_side(c, f, action, p):
    dy, cx = p["dy"], 34
    legs(c, cx + 2, dy, p["st"], col=(44, 50, 66, 255), col_sh=(32, 36, 48, 255), spread=5, wdt=7)
    c.part = "torso"
    c.poly([(cx - 9, 31 + dy), (cx + 10, 31 + dy), (cx + 9, 58 + dy), (cx - 7, 66 + dy),
            (cx - 10, 48 + dy)], GE_UNI)
    c.rect(cx - 6, 29 + dy, cx + 6, 33 + dy, GOLD)
    c.poly([(cx - 6, 34 + dy), (cx, 33 + dy), (cx + 8, 56 + dy), (cx + 2, 57 + dy)], BLOOD)
    arm(c, (cx + 4, 38 + dy), (cx + 16, 54 + p["sw"]), GE_UNI, GE_UNI_LT, "tangan_kiri", wdt=7)
    key_ring(c, cx + 16, 58 + p["sw"])
    arm(c, (cx + 2, 38 + dy), (cx + 18, 50 - p["sw"]), GE_UNI_SH, GE_UNI_LT, "tangan_kanan", wdt=7)
    c.part = "tangan_kanan"
    c.line([(cx + 18, 46 - p["sw"]), (cx + 16, 66 - p["sw"])], STEEL_DK, 3)
    ge_head(c, cx + 3, 21 + dy)


# ---------------- DOG: kurus berusuk, rahang, ekor sengat -----------------
def dog(c, view, action, f, elite=False):
    """Desain 96x72, menghadap kiri (kepala kiri, ekor kanan)."""
    if action == "death":
        return dog_death(c, f, elite)
    bob = BOB[f] if action == "walk" else (1 if action == "idle" and f in (1, 2) else 0)
    dy = bob + (2 if action == "hurt" and f == 1 else 0)
    lunge = [0, 2, 5, 8, 4, 0][f] if action == "attack" else 0
    crouch = [0, 2, 4, 2, 0, 0][f] if action == "skill" else 0
    dy += crouch
    hx = 22 - lunge          # kepala x
    hy = 26 + dy + (3 if action == "skill" else 0)
    jaw = [2, 4, 7, 9, 5, 2][f] if action in ("attack", "skill") else (3 if f == 2 else 1)
    if action == "hurt":
        jaw = 6
    # ekor sengat melengkung ke atas (kanan)
    c.part = "ekor_sengat"
    wag = SWING[f] if action == "walk" else (1 if f == 2 else 0)
    c.line([(74, 30 + dy), (84, 22 + dy + wag), (88, 12 + dy + wag)], DOG_SH, 5)
    c.poly([(85, 14 + dy + wag), (92, 6 + dy + wag), (90, 16 + dy + wag)], BONE)
    c.px(89, 10 + dy + wag, BLOOD_LT)
    # kaki jauh (kiri anatomis = lebih gelap, sedikit ke belakang)
    step = STEP[f] if action == "walk" else (0, 0, 0, 0)
    for part, lx, dx, dyy, col in [
            ("kaki_depan_kiri", 38, step[2], step[3], DOG_SH),
            ("kaki_belakang_kiri", 68, step[0], step[1], DOG_SH)]:
        c.part = part
        c.line([(lx, 44 + dy), (lx + dx // 2, 56), (lx + dx, 66 + dyy)], col, 5)
        c.rect(lx + dx - 4, 66 + dyy, lx + dx + 2, 69 + dyy, DOG_SH)
    # torso kurus: punggung melengkung, perut naik, rusuk terlihat
    c.part = "torso"
    c.poly([(30 - lunge // 2, 28 + dy), (48, 22 + dy), (70, 24 + dy), (78, 32 + dy),
            (74, 46 + dy), (56, 50 + dy), (38, 48 + dy), (28, 40 + dy)], DOG_FUR)
    c.poly([(48, 22 + dy), (70, 24 + dy), (78, 32 + dy), (74, 40 + dy), (52, 34 + dy)], DOG_LT)
    c.poly([(38, 44 + dy), (56, 47 + dy), (74, 44 + dy), (72, 50 + dy), (44, 50 + dy)], DOG_BELLY)
    for i in range(4):  # rusuk
        rx = 46 + i * 6
        c.line([(rx, 30 + dy), (rx - 2, 44 + dy)], DOG_SH, 2)
    for i in range(6):  # bulu punggung kasar
        bx = 40 + i * 6
        c.poly([(bx, 24 + dy), (bx + 3, 24 + dy), (bx + 1, 18 + dy)], DOG_SH)
    if elite:  # pelat besi rusuk + kalung duri
        for i in range(3):
            px_ = 48 + i * 9
            c.poly([(px_, 26 + dy), (px_ + 7, 27 + dy), (px_ + 6, 44 + dy), (px_ - 1, 43 + dy)],
                   STEEL_SH if i % 2 else STEEL)
            c.px(px_ + 3, 30 + dy, BRASS); c.px(px_ + 3, 40 + dy, BRASS)
    # kaki dekat
    for part, lx, dx, dyy in [
            ("kaki_depan_kanan", 34, step[0], step[1]),
            ("kaki_belakang_kanan", 64, step[2], step[3])]:
        c.part = part
        c.line([(lx, 44 + dy), (lx + dx // 2 - 1, 56), (lx + dx, 66 + dyy)], DOG_FUR, 6)
        c.line([(lx - 2, 46 + dy), (lx + dx - 2, 64 + dyy)], DOG_LT, 2)
        c.rect(lx + dx - 5, 66 + dyy, lx + dx + 2, 69 + dyy, DOG_SH)
        for tx in (-4, -1):
            c.px(lx + dx + tx, 69 + dyy, BONE)
    # leher + kepala: moncong panjang, telinga runcing
    c.part = "kepala"
    c.poly([(hx + 8, hy - 4), (hx + 18, hy + 2), (hx + 14, hy + 14), (hx + 4, hy + 12)], DOG_FUR)
    c.poly([(hx - 2, hy - 8), (hx + 12, hy - 9), (hx + 14, hy + 4), (hx + 6, hy + 10),
            (hx - 4, hy + 6)], DOG_FUR)
    c.poly([(hx - 14, hy + 1), (hx - 2, hy - 2), (hx + 2, hy + 4), (hx - 6, hy + 7),
            (hx - 14, hy + 6)], DOG_LT)                  # moncong atas
    c.rect(hx - 15, hy + 1, hx - 11, hy + 5, INK)        # hidung
    c.poly([(hx + 2, hy - 9), (hx + 7, hy - 17), (hx + 10, hy - 8)], DOG_SH)  # telinga
    c.poly([(hx - 2, hy - 9), (hx + 1, hy - 15), (hx + 5, hy - 8)], DOG_FUR)
    c.px(hx + 4, hy - 2, (255, 190, 90, 255))            # mata amber
    c.rect(hx + 1, hy - 4, hx + 7, hy - 3, DOG_SH)       # alis
    for i in range(3):                                   # taring atas
        tx = hx - 11 + i * 5
        c.poly([(tx, hy + 6), (tx + 2, hy + 6), (tx + 1, hy + 10)], BONE)
    if elite:
        c.part = "kepala"
        for i in range(5):                               # kalung duri
            a = -0.6 + i * 0.35
            kx = hx + 12 + round(math.sin(a) * 4)
            ky = hy + 6 + round(math.cos(a) * 7)
            c.poly([(kx - 1, ky), (kx + 2, ky), (kx, ky + 5)], STEEL)
        c.rect(hx + 9, hy - 2, hx + 13, hy + 12, BLOOD_SH)
    # rahang bawah terpisah (bagian khusus)
    c.part = "rahang"
    c.poly([(hx - 13, hy + 7 + jaw), (hx + 2, hy + 7 + jaw // 2), (hx + 6, hy + 12 + jaw // 2),
            (hx - 4, hy + 13 + jaw), (hx - 13, hy + 11 + jaw)], DOG_SH)
    for i in range(3):
        tx = hx - 10 + i * 5
        c.poly([(tx, hy + 8 + jaw), (tx + 2, hy + 8 + jaw), (tx + 1, hy + 4 + jaw)], BONE)
    if jaw > 3:
        c.poly([(hx - 10, hy + 7), (hx + 2, hy + 7), (hx - 2, hy + 9 + jaw)], BLOOD_SH)


def dog_death(c, f, elite):
    if f == 0:
        dog(c, "front", "hurt", 1, elite)
        return
    sink = [0, 1, 2, 2, 2][f - 1] if f > 0 else 0
    y = 52 + sink
    c.part = "ekor_sengat"
    c.line([(72, y + 4), (86, y + 8)], DOG_SH, 5)
    c.poly([(84, y + 6), (92, y + 12), (82, y + 12)], BONE)
    for part, lx in [("kaki_depan_kiri", 36), ("kaki_belakang_kiri", 62)]:
        c.part = part
        c.line([(lx, y + 8), (lx - 8, y + 16)], DOG_SH, 5)
    c.part = "torso"
    c.poly([(26, y), (52, y - 4), (76, y), (78, y + 12), (40, y + 15), (26, y + 10)], DOG_FUR)
    c.poly([(40, y + 8), (70, y + 8), (72, y + 14), (42, y + 15)], DOG_BELLY)
    for i in range(4):
        c.line([(46 + i * 6, y + 2), (44 + i * 6, y + 12)], DOG_SH, 2)
    for part, lx in [("kaki_depan_kanan", 32), ("kaki_belakang_kanan", 58)]:
        c.part = part
        c.line([(lx, y + 10), (lx - 10, y + 17)], DOG_FUR, 6)
    c.part = "kepala"
    c.poly([(8, y + 2), (24, y - 2), (30, y + 8), (16, y + 13), (6, y + 9)], DOG_FUR)
    c.poly([(16, y - 2), (20, y - 9), (23, y - 1)], DOG_SH)
    c.px(16, y + 4, INK)
    c.part = "rahang"
    c.poly([(6, y + 10), (20, y + 11), (18, y + 15), (8, y + 14)], DOG_SH)


# ---------------- PORTRAIT bust penuh 144x180 -> 288x360 ------------------
def portrait_bg(d, tint=(34, 30, 42)):
    d.rectangle([0, 0, 144, 180], fill=tint + (255,))
    # lengkung sel + jeruji belakang, bidang kapur kusam di belakang kepala
    d.ellipse([18, 6, 126, 150], fill=(58, 52, 62, 255))
    d.ellipse([30, 14, 114, 140], fill=(74, 66, 70, 255))
    for x in (26, 48, 96, 118):
        d.rectangle([x, 0, x + 5, 180], fill=(22, 20, 28, 255))
        d.rectangle([x, 0, x + 1, 180], fill=(70, 64, 72, 255))
    d.rectangle([0, 150, 144, 180], fill=(24, 21, 30, 255))


def hatch(d, x0, y0, x1, y1, n=18, col=(10, 8, 14, 70)):
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1)
        d.line([(x, y0 + (i % 4) * 3), (x - 10, y1)], fill=col, width=2)


def face_expr(d, cx, cy, expr, skin=SKIN, skin_sh=SKIN_SH, w=17):
    """Wajah dewasa: dahi/pipi terang, rongga mata bayang, rahang tegas."""
    d.polygon([(cx - w, cy - 26), (cx + w, cy - 26), (cx + w - 3, cy + 14),
               (cx + 7, cy + 30), (cx - 8, cy + 30), (cx - w + 3, cy + 12)], fill=skin)
    d.polygon([(cx + 4, cy - 26), (cx + w, cy - 26), (cx + w - 3, cy + 14),
               (cx + 7, cy + 30), (cx + 4, cy + 18)], fill=skin_sh)
    d.polygon([(cx - w, cy - 26), (cx + 2, cy - 26), (cx - 2, cy - 10),
               (cx - w + 2, cy - 6)], fill=SKIN_LT if skin == SKIN else skin)
    brow_dy = 3 if expr == "waspada" else (1 if expr == "lelah" else 0)
    lid = 2 if expr == "lelah" else 0
    for sx in (-1, 1):
        ex = cx + sx * 9
        d.rectangle([ex - 6, cy - 6 + brow_dy, ex + 6, cy - 3 + brow_dy], fill=(40, 30, 24, 255))
        d.ellipse([ex - 5, cy - 1, ex + 5, cy + 5], fill=(52, 38, 30, 255))
        if lid:
            d.rectangle([ex - 5, cy - 1, ex + 5, cy + 1 + lid], fill=skin_sh)
        d.point((ex, cy + 2), fill=(20, 14, 12, 255))
        d.point((ex - 2, cy + 1), fill=(220, 205, 180, 255))
    d.line([(cx, cy + 2), (cx - 3, cy + 13)], fill=skin_sh, width=3)
    d.line([(cx - 3, cy + 13), (cx + 2, cy + 14)], fill=skin_sh, width=2)
    if expr == "waspada":
        d.line([(cx - 7, cy + 22), (cx + 7, cy + 21)], fill=(84, 44, 38, 255), width=3)
    elif expr == "lelah":
        d.line([(cx - 6, cy + 23), (cx + 6, cy + 24)], fill=(96, 58, 48, 255), width=3)
        d.rectangle([cx - 14, cy + 6, cx - 4, cy + 9], fill=skin_sh)
        d.rectangle([cx + 4, cy + 6, cx + 14, cy + 9], fill=skin_sh)
    else:
        d.line([(cx - 7, cy + 22), (cx + 7, cy + 22)], fill=(96, 54, 44, 255), width=3)
        d.line([(cx - 4, cy + 25), (cx + 4, cy + 25)], fill=skin_sh, width=2)
    hatch(d, cx + 8, cy + 8, cx + w, cy + 26, n=7, col=(60, 40, 30, 60))


def shoulders(d, col, col_sh, col_lt, cy=118, w=66):
    d.polygon([(72 - w, 180), (72 - w + 8, cy + 18), (72 - 26, cy), (72 + 26, cy),
               (72 + w - 8, cy + 18), (72 + w, 180)], fill=col)
    d.polygon([(72 + 18, cy + 2), (72 + 26, cy), (72 + w - 8, cy + 18),
               (72 + w, 180), (72 + 30, 180)], fill=col_sh)
    d.line([(72 - w + 12, cy + 20), (72 - 24, cy + 4)], fill=col_lt, width=3)
    hatch(d, 96, cy + 34, 136, 178, n=16)
    hatch(d, 14, cy + 40, 44, 178, n=10, col=(10, 8, 14, 46))


def portrait(kind, expr=""):
    im = Image.new("RGBA", (144, 180), (0, 0, 0, 255))
    d = ImageDraw.Draw(im, "RGBA")
    drop = 4 if expr == "lelah" else 0
    cx, cy = 72, 62 + drop
    if kind == "boss":
        portrait_bg(d, (30, 28, 48))
        # kerah tinggi jubah
        d.polygon([(28, 132), (40, 44), (58, 104)], fill=BOSS_CAPE)
        d.polygon([(116, 132), (104, 44), (86, 104)], fill=BOSS_CAPE)
        shoulders(d, BOSS_COAT, BOSS_COAT_SH, BOSS_COAT_LT)
        d.polygon([(58, 116), (86, 116), (80, 168), (64, 168)], fill=(150, 140, 124, 255))
        d.polygon([(64, 114), (80, 114), (76, 140), (68, 140)], fill=BLOOD)
        d.ellipse([68, 120, 77, 129], fill=GOLD)
        for i in range(6):
            d.point((44 + i * 4, 132 + i * 3), fill=BRASS)
        # wajah separuh + topeng separuh, besar
        d.polygon([(cx - 20, cy - 32), (cx, cy - 34), (cx, cy + 30), (cx - 9, cy + 30),
                   (cx - 18, cy + 12)], fill=PALE)
        d.polygon([(cx, cy - 34), (cx + 20, cy - 32), (cx + 18, cy + 12),
                   (cx + 9, cy + 30), (cx, cy + 30)], fill=BONE)
        d.polygon([(cx + 11, cy - 32), (cx + 20, cy - 32), (cx + 18, cy + 12),
                   (cx + 12, cy + 18)], fill=BONE_SH)
        brow = 3 if expr == "waspada" else 0
        d.rectangle([cx - 15, cy - 8 + brow, cx - 4, cy - 4 + brow], fill=INK)
        d.ellipse([cx - 13, cy - 2, cx - 5, cy + 5], fill=(70, 30, 30, 255))
        d.point((cx - 9, cy + 1), fill=(255, 90, 60, 255))
        d.ellipse([cx + 4, cy - 4, cx + 16, cy + 8], fill=INK)
        d.point((cx + 10, cy + 2), fill=(255, 90, 60, 255))
        d.line([(cx - 3, cy + 4), (cx - 5, cy + 15)], fill=PALE_SH, width=3)
        d.line([(cx - 13, cy + 22), (cx, cy + 22)], fill=(96, 52, 48, 255), width=3)
        for i in range(4):
            d.rectangle([cx + 3 + i * 4, cy + 18, cx + 5 + i * 4, cy + 26], fill=BONE_SH)
        d.line([(cx, cy - 34), (cx, cy + 30)], fill=INK, width=2)
        for dx in (-18, -9, 0, 9, 18):
            d.polygon([(cx + dx - 3, cy - 32), (cx + dx + 3, cy - 32), (cx + dx, cy - 48)],
                      fill=STEEL_DK)
        hatch(d, cx + 10, cy + 14, cx + 20, cy + 30, n=6, col=(90, 74, 52, 70))
    elif kind in ("cultist", "cultist_elite"):
        elite = kind == "cultist_elite"
        robe = CULT_ELITE if elite else CULT_ROBE
        robe_sh = CULT_ELITE_SH if elite else CULT_ROBE_SH
        robe_lt = CULT_ELITE_LT if elite else CULT_ROBE_LT
        portrait_bg(d, (42, 26, 30))
        shoulders(d, robe, robe_sh, robe_lt)
        d.line([(52, 118), (72, 140), (92, 118)], fill=BRASS, width=2)
        d.ellipse([60, 136, 85, 161], fill=GOLD if elite else BRASS)
        d.ellipse([66, 142, 79, 155], fill=robe_sh)
        for a in range(8):
            ang = a / 8 * math.tau
            d.point((72 + round(math.cos(ang) * 15), 148 + round(math.sin(ang) * 15)), fill=GOLD)
        # tudung besar membingkai wajah cat tulang
        d.polygon([(34, 128), (38, 52), (58, 18), (88, 20), (106, 54), (110, 128),
                   (92, 104), (52, 104)], fill=robe)
        d.polygon([(88, 20), (106, 54), (110, 128), (92, 104)], fill=robe_sh)
        d.line([(42, 60), (50, 110)], fill=robe_lt, width=3)
        d.polygon([(cx - 19, cy - 26), (cx + 19, cy - 26), (cx + 16, cy + 16),
                   (cx + 7, cy + 32), (cx - 8, cy + 32), (cx - 17, cy + 14)], fill=BONE)
        d.polygon([(cx + 8, cy - 26), (cx + 19, cy - 26), (cx + 16, cy + 16),
                   (cx + 7, cy + 32)], fill=BONE_SH)
        brow = 3 if expr == "waspada" else 0
        d.ellipse([cx - 15, cy - 8 + brow, cx - 3, cy + 6], fill=INK)
        d.ellipse([cx + 3, cy - 8 + brow, cx + 15, cy + 6], fill=INK)
        d.point((cx - 9, cy - 1), fill=(255, 170, 80, 255))
        d.point((cx + 9, cy - 1), fill=(255, 170, 80, 255))
        d.polygon([(cx - 4, cy + 8), (cx + 4, cy + 8), (cx, cy + 17)], fill=INK)
        for i in range(6):
            d.rectangle([cx - 12 + i * 4, cy + 21, cx - 10 + i * 4, cy + 30], fill=BONE_SH)
        d.line([(cx - 13, cy + 21), (cx + 13, cy + 21)], fill=INK, width=2)
        if elite:
            for dx, ln in ((-24, 16), (-12, 24), (0, 30), (12, 24), (24, 16)):
                d.rectangle([cx + dx - 3, 22 - ln, cx + dx + 3, 24], fill=BONE)
                d.point((cx + dx, 20 - ln), fill=INK)
        hatch(d, 96, 70, 112, 126, n=10)
    elif kind in ("sipir", "sipir_sumur", "sipir_isolasi"):
        iron, iron_sh, iron_lt = {
            "sipir": (SIP_IRON, SIP_IRON_SH, SIP_IRON_LT),
            "sipir_sumur": (SUMUR_IRON, SUMUR_SH, SUMUR_LT),
            "sipir_isolasi": (ISO_IRON, ISO_SH, ISO_LT)}[kind]
        portrait_bg(d, (30, 36, 40))
        shoulders(d, iron, iron_sh, iron_lt)
        tab = SIP_TAB if kind == "sipir" else iron_sh
        d.polygon([(56, 116), (88, 116), (84, 180), (60, 180)], fill=tab)
        d.line([(72, 124), (72, 176)], fill=iron_lt, width=2)
        d.ellipse([67, 138, 78, 149], fill=GOLD)
        for ry in (130, 146, 162):
            d.line([(24, ry), (52, ry)], fill=iron_sh, width=2)
            d.line([(92, ry), (120, ry)], fill=iron_sh, width=2)
        # helm ember besar
        d.polygon([(cx - 26, cy + 34), (cx - 26, cy - 18), (cx - 14, cy - 36),
                   (cx + 14, cy - 36), (cx + 26, cy - 18), (cx + 26, cy + 34)], fill=iron)
        d.polygon([(cx + 10, cy - 36), (cx + 26, cy - 18), (cx + 26, cy + 34),
                   (cx + 12, cy + 34)], fill=iron_sh)
        d.line([(cx - 22, cy - 16), (cx - 22, cy + 30)], fill=iron_lt, width=4)
        d.rectangle([cx - 20, cy - 6, cx + 21, cy + 3], fill=INK)
        d.point((cx - 10, cy - 2), fill=(255, 190, 110, 255))
        d.point((cx + 10, cy - 2), fill=(255, 190, 110, 255))
        for i in range(5):
            d.ellipse([cx - 14 + i * 7, cy + 14, cx - 10 + i * 7, cy + 20], fill=INK)
        d.rectangle([cx - 30, cy + 34, cx + 31, cy + 44], fill=iron_sh)
        d.rectangle([cx - 4, cy - 48, cx + 5, cy - 34], fill=iron_sh)
        if kind == "sipir_sumur":
            for dx, dyy in ((-22, 8), (-14, 24), (16, 12), (22, 28)):
                d.ellipse([cx + dx, cy + dyy, cx + dx + 7, cy + dyy + 6], fill=MOSS)
                d.point((cx + dx + 3, cy + dyy + 9), fill=WET)
        if kind == "sipir_isolasi":
            d.rectangle([cx - 26, cy - 28, cx + 27, cy - 19], fill=ISO_SH)
            d.ellipse([cx - 4, cy - 27, cx + 5, cy - 20], fill=BLOOD_LT)
        hatch(d, cx + 14, cy + 6, cx + 26, cy + 34, n=8, col=(30, 34, 40, 70))
    elif kind in ("dog", "dog_elite"):
        elite = kind == "dog_elite"
        portrait_bg(d, (38, 32, 26))
        shoulders(d, DOG_FUR, DOG_SH, DOG_LT, cy=128, w=58)
        for i in range(5):
            d.line([(44 + i * 12, 150), (40 + i * 12, 176)], fill=DOG_SH, width=3)
        if elite:
            for i in range(3):
                px_ = 46 + i * 18
                d.polygon([(px_, 140), (px_ + 15, 142), (px_ + 13, 178), (px_ - 2, 176)],
                          fill=STEEL_SH if i % 2 else STEEL)
        # kepala anjing besar 3/4: moncong kiri, telinga runcing
        d.polygon([(52, 96), (58, 44), (88, 36), (108, 58), (104, 98), (78, 112),
                   (56, 108)], fill=DOG_FUR)
        d.polygon([(88, 36), (108, 58), (104, 98), (88, 104)], fill=DOG_SH)
        d.polygon([(62, 40), (70, 12), (82, 38)], fill=DOG_SH)
        d.polygon([(84, 36), (98, 14), (104, 44)], fill=DOG_FUR)
        d.polygon([(86, 36), (96, 20), (100, 42)], fill=(120, 80, 70, 255))
        d.polygon([(24, 76), (56, 64), (62, 84), (40, 96), (24, 92)], fill=DOG_LT)
        d.ellipse([18, 72, 36, 88], fill=INK)
        d.point((26, 76), fill=(90, 80, 80, 255))
        brow = 3 if expr == "waspada" else 0
        d.rectangle([64, 56 + brow, 80, 60 + brow], fill=DOG_SH)
        d.ellipse([66, 62, 78, 72], fill=(40, 26, 16, 255))
        d.point((72, 66), fill=(255, 190, 90, 255))
        # rahang terbuka + taring
        jaw = 8 if expr == "waspada" else 3
        d.polygon([(28, 94 + jaw), (60, 92 + jaw // 2), (66, 104 + jaw // 2),
                   (40, 110 + jaw), (28, 104 + jaw)], fill=DOG_SH)
        for i in range(4):
            tx = 34 + i * 8
            d.polygon([(tx, 90), (tx + 4, 90), (tx + 2, 100)], fill=BONE)
            d.polygon([(tx, 96 + jaw), (tx + 4, 96 + jaw), (tx + 2, 88 + jaw)], fill=BONE)
        if elite:
            d.rectangle([52, 104, 104, 116], fill=BLOOD_SH)
            for i in range(6):
                kx = 56 + i * 9
                d.polygon([(kx, 116), (kx + 5, 116), (kx + 2, 126)], fill=STEEL)
        hatch(d, 92, 70, 108, 108, n=8, col=(40, 28, 18, 70))
    elif kind == "wraith":
        portrait_bg(d, (26, 30, 48))
        # sayap kabut di belakang bahu
        for i, yy in enumerate((86, 104, 122)):
            d.polygon([(44, yy), (6, yy - 22), (16, yy + 8), (40, yy + 16)],
                      fill=WRAITH_LT if i == 0 else WRAITH)
            d.polygon([(100, yy), (138, yy - 22), (128, yy + 8), (104, yy + 16)],
                      fill=WRAITH if i == 0 else WRAITH_SH)
        shoulders(d, WRAITH, WRAITH_SH, WRAITH_LT)
        d.polygon([(58, 116), (86, 116), (82, 176), (62, 176)], fill=WRAITH_SH)
        for by in (130, 146, 162):
            d.point((58, by), fill=GOLD); d.point((86, by), fill=GOLD)
        d.polygon([(38, 122), (42, 52), (62, 20), (88, 22), (104, 54), (106, 122),
                   (90, 100), (54, 100)], fill=WRAITH_SH)
        d.polygon([(cx - 17, cy - 24), (cx + 17, cy - 24), (cx + 15, cy + 16),
                   (cx, cy + 32), (cx - 15, cy + 16)], fill=(16, 18, 28, 255))
        brow = 3 if expr == "waspada" else 0
        d.rectangle([cx - 14, cy - 6 + brow, cx - 4, cy - 3 + brow], fill=WRAITH_LT)
        d.rectangle([cx + 4, cy - 6 + brow, cx + 14, cy - 3 + brow], fill=WRAITH_LT)
        d.point((cx - 9, cy + 2), fill=(255, 214, 120, 255))
        d.point((cx + 9, cy + 2), fill=(255, 214, 120, 255))
        d.line([(cx - 6, cy + 20), (cx + 6, cy + 20)], fill=(60, 70, 96, 255), width=2)
    elif kind == "sela_wraith":
        portrait_bg(d, (36, 32, 50))
        shoulders(d, SELAW, SELAW_SH, SELAW_LT)
        d.polygon([(58, 116), (86, 116), (82, 172), (62, 172)], fill=SELAW_LT)
        d.ellipse([64, 128, 80, 144], fill=GOLD)
        d.ellipse([70, 128, 84, 144], fill=SELAW_LT)
        # rambut panjang membingkai
        d.polygon([(36, 140), (40, 50), (60, 18), (90, 20), (106, 54), (104, 124),
                   (90, 100), (52, 100)], fill=SELAW)
        d.polygon([(36, 140), (40, 50), (52, 34), (50, 116)], fill=SELAW_SH)
        d.polygon([(cx - 18, cy - 26), (cx + 2, cy - 26), (cx + 2, cy + 30),
                   (cx - 8, cy + 30), (cx - 17, cy + 12)], fill=PALE)
        brow = 3 if expr == "waspada" else 0
        d.rectangle([cx - 14, cy - 6 + brow, cx - 4, cy - 3 + brow], fill=SELAW_SH)
        d.ellipse([cx - 12, cy, cx - 5, cy + 6], fill=(60, 50, 90, 255))
        d.point((cx - 9, cy + 2), fill=(220, 210, 240, 255))
        d.line([(cx - 12, cy + 21), (cx - 2, cy + 21)], fill=(130, 90, 100, 255), width=3)
        # kerudung separuh kanan
        d.polygon([(cx + 2, cy - 28), (cx + 20, cy - 24), (cx + 19, cy + 20),
                   (cx + 8, cy + 34), (cx + 2, cy + 30)], fill=SELAW_LT)
        d.polygon([(cx + 12, cy - 26), (cx + 20, cy - 24), (cx + 19, cy + 20),
                   (cx + 13, cy + 26)], fill=SELAW)
        d.point((cx + 11, cy + 2), fill=(60, 50, 90, 255))
        d.line([(cx + 2, cy - 28), (cx + 2, cy + 30)], fill=SELAW_SH, width=2)
        hatch(d, cx + 10, cy + 12, cx + 20, cy + 30, n=6, col=(90, 84, 120, 70))
    elif kind == "guard_elite":
        portrait_bg(d, (34, 36, 48))
        shoulders(d, GE_UNI, GE_UNI_SH, GE_UNI_LT)
        d.polygon([(30, 122), (48, 114), (114, 168), (96, 178)], fill=BLOOD)
        d.polygon([(30, 122), (40, 118), (104, 172), (96, 178)], fill=BLOOD_LT)
        for sx in (16, 112):
            d.rectangle([sx, 112, sx + 18, 120], fill=GOLD)
            for i in range(5):
                d.point((sx + 2 + i * 4, 124), fill=BRASS)
        d.ellipse([64, 126, 80, 142], fill=GOLD)
        d.point((72, 134), fill=BLOOD)
        d.rectangle([cx - 8, cy + 26, cx + 9, cy + 44], fill=SKIN_SH)
        face_expr(d, cx, cy, expr)
        # kumis + cambang
        d.polygon([(cx - 14, cy + 16), (cx + 14, cy + 16), (cx + 10, cy + 23),
                   (cx - 10, cy + 23)], fill=(52, 38, 28, 255))
        d.rectangle([cx - 19, cy + 2, cx - 15, cy + 20], fill=(52, 38, 28, 255))
        d.rectangle([cx + 15, cy + 2, cx + 19, cy + 20], fill=(52, 38, 28, 255))
        # topi + jambul
        d.polygon([(cx - 21, cy - 22), (cx + 21, cy - 22), (cx + 18, cy - 44),
                   (cx - 18, cy - 44)], fill=GE_UNI)
        d.rectangle([cx - 21, cy - 32, cx + 22, cy - 24], fill=BLOOD)
        d.rectangle([cx - 26, cy - 22, cx + 27, cy - 16], fill=GE_UNI_SH)
        d.ellipse([cx - 4, cy - 42, cx + 5, cy - 34], fill=GOLD)
        for i in range(5):
            d.polygon([(cx - 6 + i * 3, cy - 44), (cx - 2 + i * 3, cy - 44),
                       (cx - 4 + i * 3, cy - 60 - (i % 2) * 4)], fill=BLOOD_LT)
    return im.resize((288, 360), Image.NEAREST)


DRAW = {
    "boss": lambda c, v, a, f: boss(c, v, a, f),
    "cultist": lambda c, v, a, f: cultist(c, v, a, f, False),
    "cultist_elite": lambda c, v, a, f: cultist(c, v, a, f, True),
    "sipir": lambda c, v, a, f: sipir(c, v, a, f, "sipir"),
    "sipir_sumur": lambda c, v, a, f: sipir(c, v, a, f, "sipir_sumur"),
    "sipir_isolasi": lambda c, v, a, f: sipir(c, v, a, f, "sipir_isolasi"),
    "wraith": lambda c, v, a, f: wraith(c, v, a, f),
    "sela_wraith": lambda c, v, a, f: sela_wraith(c, v, a, f),
    "guard_elite": lambda c, v, a, f: guard_elite(c, v, a, f),
    "dog": lambda c, v, a, f: dog(c, v, a, f, False),
    "dog_elite": lambda c, v, a, f: dog(c, v, a, f, True),
}
EXPLORE_ROWS = [("front", "idle", 4), ("front", "walk", 6), ("back", "walk", 6),
                ("side", "walk", 6), ("front", "attack", 6), ("front", "hurt", 3),
                ("front", "death", 6)]
BATTLE_ROWS = [("front", "idle", 4), ("front", "attack", 6), ("front", "skill", 6),
               ("front", "hurt", 3), ("front", "death", 6)]
PORTRAIT_EXPR = {  # berkas varian yang sudah ada / dipakai battle
    "boss": ["", "_waspada", "_lelah"], "cultist": ["", "_waspada", "_lelah"],
    "cultist_elite": ["", "_waspada", "_lelah"], "sipir": ["", "_waspada", "_lelah"],
    "sipir_sumur": ["", "_waspada", "_lelah"], "sipir_isolasi": ["", "_waspada", "_lelah"],
    "dog": ["", "_waspada", "_lelah"], "dog_elite": ["", "_waspada", "_lelah"],
    "wraith": ["", "_waspada", "_lelah"], "sela_wraith": ["", "_waspada", "_lelah"],
    "guard_elite": ["", "_waspada", "_lelah"],
}


def sheet(name, rows, cw, ch, mask=False):
    out = Image.new("RGBA", (cw * 6, ch * len(rows)), (0, 0, 0, 0))
    mout = Image.new("RGBA", (cw * 6, ch * len(rows)), (0, 0, 0, 0)) if mask else None
    is_dog = name.startswith("dog")
    for r, (view, action, n) in enumerate(rows):
        for f in range(n):
            if is_dog:
                # desain 96x72 di kanvas 96x72 (explore) / 80x60 -> upscale 2
                c = C(cw // 2 if cw > 96 else cw, ch // 2 if ch > 72 else ch,
                      dw=96, dh=72, parts=PARTS[name] if mask else None)
                DRAW[name](c, view, action, f)
                if mask:
                    im, mk = c.finish(scale=2)
                else:
                    im = c.finish(scale=1 if cw <= 96 else 2)
                if im.size != (cw, ch):
                    im = im.resize((cw, ch), Image.NEAREST)
                    if mask:
                        mk = mk.resize((cw, ch), Image.NEAREST)
            else:
                c = C(cw // 2, ch // 2, parts=PARTS[name] if mask else None)
                DRAW[name](c, view, action, f)
                if mask:
                    im, mk = c.finish()
                else:
                    im = c.finish()
            out.paste(im, (f * cw, r * ch))
            if mask:
                mout.paste(mk, (f * cw, r * ch))
    return out, mout


def anchor_report():
    """Cetak pusat massa mask tiap bagian (frame idle 0) sebagai anchor
    fraksi _limb_defs: a.x = frac_x-0.5, a.y = frac_y-1."""
    print("ANCHOR idle0 (kind part ax ay):")
    for name in DRAW:
        mk = Image.open(os.path.join(MASK, name + "_battle_mask.png")).convert("RGBA")
        cw, ch = mk.size[0] // 6, mk.size[1] // 5
        cell = mk.crop((0, 0, cw, ch))
        px = cell.load()
        for idx, part in enumerate(PARTS[name]):
            want = mask_col(idx)
            xs = ys = n = 0
            for y in range(ch):
                for x in range(cw):
                    if px[x, y] == want:
                        xs += x; ys += y; n += 1
            if n:
                print(f"  {name} {part} {xs/n/cw-0.5:.3f} {ys/n/ch-1:.3f} n={n}")
            else:
                print(f"  {name} {part} KOSONG!")


if __name__ == "__main__":
    for name in DRAW:
        if name.startswith("dog"):
            im, _ = sheet(name, EXPLORE_ROWS, 96, 72)
        else:
            im, _ = sheet(name, EXPLORE_ROWS, 144, 192)
        im.save(os.path.join(ART, name + "_explore_sheet.png"))
        print(name, "explore", im.size)
        if name.startswith("dog"):
            im, mk = sheet(name, BATTLE_ROWS, 160, 120, mask=True)
        else:
            im, mk = sheet(name, BATTLE_ROWS, 240, 320, mask=True)
        im.save(os.path.join(ART, name + "_battle_sheet.png"))
        mk.save(os.path.join(MASK, name + "_battle_mask.png"))
        print(name, "battle", im.size, "mask", mk.size)
        for suf in PORTRAIT_EXPR[name]:
            expr = suf.strip("_")
            portrait(name, expr).save(os.path.join(ART, f"{name}_portrait{suf}.png"))
        print(name, "portrait x", len(PORTRAIT_EXPR[name]))
    anchor_report()
    # contact sheet QC + strip siluet hitam
    names = list(DRAW)
    qc = Image.new("RGB", (6 * 120, len(names) * 110), (28, 24, 32))
    sil = Image.new("RGB", (6 * 120, len(names) * 110), (216, 201, 165))
    d = ImageDraw.Draw(qc)
    for i, name in enumerate(names):
        im = Image.open(os.path.join(ART, name + "_battle_sheet.png"))
        cw, ch = im.size[0] // 6, im.size[1] // 5
        for j in range(6):
            fr = im.crop((j * cw, 0, (j + 1) * cw, ch)).resize((110, 100), Image.NEAREST)
            qc.paste(fr, (j * 120, i * 110), fr)
            blk = Image.new("RGBA", fr.size, (0, 0, 0, 255))
            sil.paste(blk, (j * 120, i * 110), fr.split()[3])
        d.text((4, i * 110 + 2), name, fill=(255, 220, 150))
    os.makedirs(os.path.join(ROOT, "qc/v108-after"), exist_ok=True)
    qc.save(os.path.join(ROOT, "qc/v108-after/contact-musuh-v108.png"))
    sil.save(os.path.join(ROOT, "qc/v108-after/siluet-musuh-v108.png"))
    # portrait contact
    qp = Image.new("RGB", (len(names) * 110, 160), (28, 24, 32))
    dp = ImageDraw.Draw(qp)
    for i, name in enumerate(names):
        im = Image.open(os.path.join(ART, name + "_portrait.png")).resize((100, 125), Image.NEAREST)
        qp.paste(im, (i * 110, 30), im)
        dp.text((i * 110 + 4, 4), name, fill=(255, 220, 150))
    qp.save(os.path.join(ROOT, "qc/v108-after/contact-portrait-v108.png"))
    print("qc contact/siluet/portrait v108")
