#!/usr/bin/env python3
"""v105 siklus 72: gambar ulang hero/Sela/guard dari nol.

Audit v104: hero & Sela satu template badan recolor (bahu bantalan raksasa,
lengan akimbo statis, kaki jalan nyaris tidak bergerak, wajah kartun).
Di sini tiap tokoh fungsi gambar sendiri (bukan parametrik bersama):
- hero ramping: topi lebar, syal merah kusam kecil, mantel tambalan,
  lentera tangan kiri berayun, pisau kanan.
- Sela lebih pendek: massa rambut ungu panjang asimetris, gaun-mantel
  melebar, liontin bulan, rantai kiri + pisau kanan.
- guard lebar: topi dinas, kumis, seragam biru-abu, gelang kunci besar
  di pinggul kiri (bagian khusus), tongkat kanan. Mask battle dari tag
  bagian yang sama (kepala/torso/tangan/kaki/gelang_kunci).
Grid kasar 72x96 (explore, upscale NEAREST 2x -> sel 144x192) dan
120x160 (battle, upscale 2x -> sel 240x320). Kaki di y=94/158.
Api: tidak ada (lentera fisik saja; api hanya Pyromaniac Seq.7 di VFX).
"""
from PIL import Image, ImageDraw
import math, os

ROOT = os.path.join(os.path.dirname(__file__), "..")
ART = os.path.join(ROOT, "assets/art")
MASK = os.path.join(ROOT, "assets/mask")

# palet Tudor kusam (skill: 3 nilai per bahan, aksen kecil)
INK = (16, 14, 18, 255)
SKIN = (198, 154, 116, 255); SKIN_SH = (150, 108, 78, 255); SKIN_LT = (226, 188, 148, 255)
HERO_COAT = (94, 66, 44, 255); HERO_COAT_SH = (62, 42, 28, 255); HERO_COAT_LT = (128, 92, 60, 255)
HERO_HAT = (74, 52, 36, 255); SCARF = (110, 40, 42, 255); SCARF_SH = (76, 26, 30, 255)
PANTS = (74, 68, 62, 255); PANTS_SH = (48, 44, 42, 255); BOOT = (28, 22, 20, 255)
SHIRT = (172, 156, 128, 255); BELT = (40, 30, 22, 255); BRASS = (178, 138, 62, 255)
STEEL = (196, 202, 208, 255); STEEL_SH = (128, 136, 146, 255)
LANT_GLASS = (255, 205, 120, 255); LANT_CORE = (255, 240, 196, 255); LANT_IRON = (36, 34, 38, 255)
SELA_HAIR = (96, 66, 140, 255); SELA_HAIR_SH = (62, 40, 100, 255); SELA_HAIR_LT = (132, 100, 178, 255)
SELA_DRESS = (44, 34, 78, 255); SELA_DRESS_SH = (28, 20, 54, 255); SELA_DRESS_LT = (66, 52, 104, 255)
SELA_SKIN = (212, 172, 140, 255); SELA_SKIN_SH = (164, 126, 98, 255)
GOLD = (212, 164, 72, 255)
GUARD_UNI = (52, 64, 88, 255); GUARD_UNI_SH = (34, 42, 62, 255); GUARD_UNI_LT = (76, 92, 118, 255)
GUARD_SKIN = (188, 142, 104, 255); GUARD_SKIN_SH = (140, 100, 70, 255)

PART = {"kepala": 0, "torso": 1, "tangan_kanan": 2, "tangan_kiri": 3,
        "kaki_kanan": 4, "kaki_kiri": 5, "gelang_kunci": 6}
MASK_COL = [(24, 67, 131, 255), (48, 134, 6, 255), (72, 201, 137, 255),
            (96, 12, 12, 255), (120, 79, 143, 255), (144, 146, 18, 255),
            (168, 213, 149, 255)]


class C:
    """Kanvas grid kasar + layer mask bagian (opsional)."""
    def __init__(self, w, h, mask=False):
        self.w, self.h = w, h
        self.s = h / 96.0
        self.im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        self.mk = Image.new("RGBA", (w, h), (0, 0, 0, 0)) if mask else None
        self.md = ImageDraw.Draw(self.mk) if mask else None
        self.part = None

    def X(self, x): return x * self.s + (self.w - 72 * self.s) / 2
    def Y(self, y): return y * self.s

    def _both(self, fn, *a, **k):
        fn(self.d, *a, **k)
        if self.md is not None and self.part is not None:
            k2 = dict(k); k2["fill"] = MASK_COL[PART[self.part]]
            if "outline" in k2: k2.pop("outline")
            fn(self.md, *a, **k2)

    def rect(self, x0, y0, x1, y1, col):
        self._both(lambda d, **k: d.rectangle([self.X(x0), self.Y(y0), self.X(x1) - 1, self.Y(y1) - 1], **k), fill=col)

    def poly(self, pts, col):
        p = [(self.X(x), self.Y(y)) for x, y in pts]
        self._both(lambda d, **k: d.polygon(p, **k), fill=col)

    def line(self, pts, col, w=3):
        p = [(self.X(x), self.Y(y)) for x, y in pts]
        self._both(lambda d, **k: d.line(p, width=max(1, round(w * self.s)), joint="curve", **k), fill=col)

    def ell(self, x0, y0, x1, y1, col):
        self._both(lambda d, **k: d.ellipse([self.X(x0), self.Y(y0), self.X(x1) - 1, self.Y(y1) - 1], **k), fill=col)

    def px(self, x, y, col):
        self.rect(x, y, x + 1, y + 1, col)

    def finish(self, scale=2):
        # outline tinta 1px grid di sisi gelap + rim amber tipis kiri
        im = self.im
        a = im.split()[3]
        out = Image.new("RGBA", im.size, (0, 0, 0, 0))
        op = out.load(); ap = a.load(); ip = im.load()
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
        # mask: dilatasi 1px ke outline (bagian terdekat) lalu upscale sama
        mk = self.mk.copy(); mp = mk.load(); src = self.mk.load()
        for y in range(self.h):
            for x in range(self.w):
                if src[x, y][3] == 0 and op[x, y][3] > 0:
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < self.w and 0 <= ny < self.h and src[nx, ny][3] > 0:
                            mp[x, y] = src[nx, ny]; break
        return res, mk.resize((self.w * scale, self.h * scale), Image.NEAREST)


# langkah jalan 6 frame: kontak F0/F3, ayunan lengan berlawanan, bob 1px
STEP = [(-3, 0, 3, -3), (-1, -2, 1, -1), (1, -3, -1, 0),
        (3, -3, -3, 0), (1, -1, -1, -2), (-1, 0, 1, -3)]  # dxL,dyL,dxR,dyR
BOB = [0, 1, 0, 0, 1, 0]
SWING = [3, 1, -2, -3, -1, 2]  # ayunan tangan kiri (kanan berlawanan)


def lantern(c, x, y, sway=0):
    c.part = "tangan_kiri"
    c.line([(x, y), (x + sway, y + 3)], LANT_IRON, 1)
    c.rect(x - 3 + sway, y + 3, x + 4 + sway, y + 5, LANT_IRON)
    c.rect(x - 3 + sway, y + 5, x + 4 + sway, y + 12, LANT_GLASS)
    c.rect(x - 1 + sway, y + 7, x + 2 + sway, y + 11, LANT_CORE)
    c.rect(x - 3 + sway, y + 5, x - 2 + sway, y + 12, LANT_IRON)
    c.rect(x + 3 + sway, y + 5, x + 4 + sway, y + 12, LANT_IRON)
    c.rect(x - 3 + sway, y + 12, x + 4 + sway, y + 14, LANT_IRON)


def knife(c, x, y, ang):
    # ang: 0 turun, 1 mendatar kanan, 2 naik, 3 diagonal serang
    c.part = "tangan_kanan"
    c.rect(x - 1, y - 2, x + 1, y + 2, BELT)
    if ang == 0:
        c.poly([(x - 1, y + 2), (x + 2, y + 2), (x + 1, y + 11)], STEEL)
        c.line([(x, y + 3), (x, y + 9)], STEEL_SH, 1)
    elif ang == 1:
        c.poly([(x + 1, y - 2), (x + 12, y), (x + 1, y + 2)], STEEL)
    elif ang == 2:
        c.poly([(x - 1, y - 2), (x + 2, y - 2), (x + 1, y - 12)], STEEL)
    else:
        c.poly([(x, y), (x + 10, y + 7), (x + 8, y + 10), (x - 1, y + 3)], STEEL)


def chain_loop(c, x, y, sway=0):
    c.part = "tangan_kiri"
    for i in range(7):
        a = i / 7 * math.tau
        cx, cy = x + sway + round(math.cos(a) * 4), y + 6 + round(math.sin(a) * 6)
        c.ell(cx - 2, cy - 2, cx + 2, cy + 2, STEEL_SH)
        c.px(cx, cy, INK)


def key_ring(c, x, y):
    c.part = "gelang_kunci"
    for i in range(10):
        a = i / 10 * math.tau
        c.px(x + round(math.cos(a) * 6), y + round(math.sin(a) * 6), GOLD)
    for dx, ln in ((-5, 9), (0, 11), (5, 8)):
        c.rect(x + dx, y + 5, x + dx + 2, y + 5 + ln, BRASS)
        c.rect(x + dx, y + 5 + ln - 2, x + dx + 4, y + 5 + ln, GOLD)


# ---------------- HERO (ramping, topi+syal+lentera) ----------------
def hero(c, view, action, f):
    cx = 36
    bob = BOB[f] if action == "walk" else (1 if action == "idle" and f in (1, 2) else 0)
    lean = {"hurt": -3, "attack": [ -2, -3, 1, 3, 2, 0][f] if action == "attack" else 0}.get(action, 0)
    if action == "death":
        return hero_death(c, f)
    dy = bob + (3 if action == "hurt" and f == 1 else 0)
    sw = SWING[f] if action == "walk" else (1 if action == "idle" and f == 2 else 0)
    st = STEP[f] if action == "walk" else (0, 0, 0, 0)
    if view == "side":
        return hero_side(c, f, action, bob)
    # kaki (celana + sepatu bot), langkah terlihat di bawah mantel
    for side, (dx, dyy) in enumerate([(st[0], st[1]), (st[2], st[3])]):
        c.part = "kaki_kanan" if side == 0 else "kaki_kiri"
        hx = cx - 5 + side * 10
        fx = hx + dx
        c.line([(hx, 58 + dy), (hx + dx // 2, 74), (fx, 90 + dyy)], PANTS if side else PANTS_SH, 6)
        c.rect(fx - 3, 90 + dyy, fx + 4, 94 + dyy, BOOT)
        c.rect(fx - 3, 90 + dyy, fx + 4, 91 + dyy, (52, 40, 32, 255))
    # lengan jauh dulu (kiri layar = tangan kanan anatomis? lentera kiri layar)
    # tangan kanan pose serangan
    atk_hand = [(50, 44), (52, 30), (54, 40), (56, 48), (52, 54), (49, 56)]
    skill_hand = [(48, 52), (50, 42), (52, 34), (54, 36), (50, 46), (48, 54)]
    if action == "attack":
        rh = atk_hand[f]
    elif action == "skill":
        rh = skill_hand[f]
    elif action == "hurt":
        rh = (44, 48)
    else:
        rh = (cx + 14, 58 - sw)
    c.part = "tangan_kanan"
    c.line([(cx + 10 + lean, 34 + dy), (cx + 15 + lean, 46 + dy), rh], HERO_COAT_SH, 6)
    c.ell(rh[0] - 2, rh[1] - 2, rh[0] + 3, rh[1] + 3, SKIN_SH)
    knife(c, rh[0], rh[1], [0, 2, 1, 3, 0, 0][f] if action == "attack" else 0)
    # mantel: bahu sempit, pinggang, kelim melebar berayun
    hem = sw // 2
    c.part = "torso"
    c.poly([(cx - 12 + lean, 32 + dy), (cx + 12 + lean, 32 + dy), (cx + 9, 52 + dy),
            (cx + 13 + hem, 68), (cx + 4 + hem, 65), (cx + hem, 69), (cx - 5 + hem, 65),
            (cx - 13 + hem, 68), (cx - 9, 52 + dy)], HERO_COAT)
    c.poly([(cx + 4 + lean, 32 + dy), (cx + 12 + lean, 32 + dy), (cx + 9, 52 + dy),
            (cx + 13 + hem, 68), (cx + 6 + hem, 66), (cx + 5, 52 + dy)], HERO_COAT_SH)
    c.line([(cx - 11 + lean, 34 + dy), (cx - 8, 52 + dy), (cx - 11 + hem, 71)], HERO_COAT_LT, 2)
    if view == "front":
        c.poly([(cx - 4 + lean, 33 + dy), (cx + 4 + lean, 33 + dy), (cx + 1, 52 + dy), (cx - 2, 52 + dy)], SHIRT)
        c.line([(cx + lean, 38 + dy), (cx, 52 + dy)], HERO_COAT_SH, 1)
        for by in (42, 47):
            c.px(cx - 3 + lean, by + dy, BRASS)
        c.rect(cx - 10 + hem, 62, cx - 4 + hem, 68, HERO_COAT_LT)  # tambalan
        c.line([(cx - 10 + hem, 62), (cx - 4 + hem, 62)], SHIRT, 1)
    else:
        c.line([(cx + lean, 34 + dy), (cx + hem, 72)], HERO_COAT_SH, 2)
        c.rect(cx - 6 + hem, 58, cx + 6 + hem, 66, HERO_COAT_SH)  # ransel punggung
        c.rect(cx - 6 + hem, 58, cx + 6 + hem, 60, HERO_COAT_LT)
    c.rect(cx - 9, 51 + dy, cx + 10, 55 + dy, BELT)
    c.rect(cx - 2, 52 + dy, cx + 3, 55 + dy, BRASS)
    c.rect(cx + 8, 55 + dy, cx + 14, 63 + dy, HERO_COAT_SH)  # kantong samping
    # lengan kiri + lentera
    lh = (cx - 14, 58 + sw) if action not in ("attack", "skill") else (cx - 14, 56)
    if action == "hurt":
        lh = (cx - 8, 50)
    c.part = "tangan_kiri"
    c.line([(cx - 10 + lean, 34 + dy), (cx - 15 + lean, 46 + dy), lh], HERO_COAT, 6)
    c.line([(cx - 12 + lean, 36 + dy), (cx - 15 + lean, 45 + dy)], HERO_COAT_LT, 2)
    c.ell(lh[0] - 2, lh[1] - 2, lh[0] + 3, lh[1] + 3, SKIN)
    lantern(c, lh[0], lh[1] + 2, sway=sw // 2)
    # syal kecil + kepala
    c.part = "torso"
    c.rect(cx - 6 + lean, 28 + dy, cx + 7 + lean, 33 + dy, SCARF)
    c.poly([(cx + 2 + lean, 32 + dy), (cx + 7 + lean, 32 + dy), (cx + 6 + hem, 44 + dy), (cx + 2 + hem, 42 + dy)], SCARF_SH)
    c.part = "kepala"
    hx = cx + lean
    if view == "front":
        c.poly([(hx - 6, 15 + dy), (hx + 6, 15 + dy), (hx + 5, 25 + dy), (hx + 2, 29 + dy), (hx - 3, 29 + dy), (hx - 6, 24 + dy)], SKIN)
        c.poly([(hx + 2, 15 + dy), (hx + 6, 15 + dy), (hx + 5, 25 + dy), (hx + 2, 29 + dy)], SKIN_SH)
        c.rect(hx - 6, 15 + dy, hx + 7, 18 + dy, SKIN_SH)  # bayangan topi
        c.rect(hx - 4, 19 + dy, hx - 1, 20 + dy, INK); c.rect(hx + 2, 19 + dy, hx + 5, 20 + dy, INK)
        c.px(hx - 3, 21 + dy, INK); c.px(hx + 3, 21 + dy, INK)
        c.line([(hx, 21 + dy), (hx - 1, 24 + dy)], SKIN_SH, 1)
        c.rect(hx - 2, 26 + dy, hx + 3, 27 + dy, (96, 58, 44, 255))
        c.rect(hx - 6, 24 + dy, hx - 4, 28 + dy, (58, 40, 28, 255))  # rambut samping
    else:
        c.rect(hx - 6, 15 + dy, hx + 7, 28 + dy, (58, 40, 28, 255))
        c.rect(hx - 6, 15 + dy, hx - 3, 28 + dy, (78, 56, 38, 255))
    c.poly([(hx - 7, 15 + dy), (hx + 7, 15 + dy), (hx + 6, 7 + dy), (hx - 5, 7 + dy)], HERO_HAT)
    c.rect(hx - 7, 12 + dy, hx + 7, 15 + dy, SCARF_SH)
    c.rect(hx - 13, 14 + dy, hx + 14, 17 + dy, HERO_HAT)
    c.line([(hx - 13, 14 + dy), (hx + 13, 14 + dy)], HERO_COAT_LT, 1)


def hero_side(c, f, action, bob):
    cx, dy = 34, bob
    st = STEP[f] if action == "walk" else (0, 0, 0, 0)
    sw = SWING[f] if action == "walk" else 0
    # kaki profil: langkah lebar, kaki jauh lebih gelap
    for side, (dx, dyy) in enumerate([(st[0] * 3, st[1]), (st[2] * 3, st[3])]):
        c.part = "kaki_kanan" if side == 0 else "kaki_kiri"
        fx = cx + dx
        c.line([(cx, 58 + dy), (cx + dx // 2, 75), (fx, 90 + dyy)], PANTS_SH if side == 0 else PANTS, 6)
        c.rect(fx - 2, 90 + dyy, fx + 6, 94 + dyy, BOOT)
    c.part = "torso"
    c.poly([(cx - 8, 32 + dy), (cx + 7, 32 + dy), (cx + 6, 52 + dy), (cx + 9, 72),
            (cx - 2, 69), (cx - 12 - sw // 2, 74), (cx - 9, 52 + dy)], HERO_COAT)
    c.poly([(cx + 2, 32 + dy), (cx + 7, 32 + dy), (cx + 6, 52 + dy), (cx + 9, 72), (cx + 2, 70)], HERO_COAT_LT)
    c.rect(cx - 9, 51 + dy, cx + 7, 55 + dy, BELT)
    c.rect(cx - 14, 38 + dy, cx - 7, 54 + dy, HERO_COAT_SH)  # ransel
    # lengan jauh (pisau) lalu dekat (lentera)
    rh = (cx - 2 - sw * 2, 58)
    c.part = "tangan_kanan"
    c.line([(cx + 2, 35 + dy), (cx - 2, 47 + dy), rh], HERO_COAT_SH, 5)
    c.ell(rh[0] - 2, rh[1] - 2, rh[0] + 3, rh[1] + 3, SKIN_SH)
    knife(c, rh[0], rh[1], 0)
    lh = (cx + 4 + sw * 2, 58)
    c.part = "tangan_kiri"
    c.line([(cx + 4, 35 + dy), (cx + 6, 47 + dy), lh], HERO_COAT, 6)
    c.ell(lh[0] - 2, lh[1] - 2, lh[0] + 3, lh[1] + 3, SKIN)
    lantern(c, lh[0], lh[1] + 2, sway=sw)
    c.part = "torso"
    c.rect(cx - 4, 28 + dy, cx + 7, 33 + dy, SCARF)
    c.poly([(cx - 4, 32 + dy), (cx, 32 + dy), (cx - 6 - sw, 44 + dy)], SCARF_SH)
    c.part = "kepala"
    hx = cx + 3
    c.poly([(hx - 5, 15 + dy), (hx + 5, 15 + dy), (hx + 7, 20 + dy), (hx + 5, 26 + dy), (hx, 29 + dy), (hx - 5, 26 + dy)], SKIN)
    c.rect(hx - 5, 15 + dy, hx + 6, 18 + dy, SKIN_SH)
    c.px(hx + 3, 20 + dy, INK)
    c.rect(hx - 6, 16 + dy, hx - 3, 27 + dy, (58, 40, 28, 255))
    c.poly([(hx - 6, 15 + dy), (hx + 6, 15 + dy), (hx + 5, 7 + dy), (hx - 4, 7 + dy)], HERO_HAT)
    c.rect(hx - 6, 12 + dy, hx + 6, 15 + dy, SCARF_SH)
    c.rect(hx - 10, 14 + dy, hx + 12, 17 + dy, HERO_HAT)


def hero_death(c, f):
    if f < 3:  # terhuyung -> berlutut -> roboh miring
        drop = [4, 12, 22][f]
        c.part = "kaki_kanan"; c.line([(31, 58 + drop), (28, 78), (26, 92)], PANTS_SH, 6)
        c.rect(22, 90, 30, 94, BOOT)
        c.part = "kaki_kiri"; c.line([(41, 58 + drop), (44, 74), (48, 88)], PANTS, 6)
        c.rect(44, 86, 52, 90, BOOT)
        c.part = "torso"
        c.poly([(24, 32 + drop), (48, 36 + drop), (46, 58 + drop), (52, 76), (24, 74), (26, 54 + drop)], HERO_COAT)
        c.rect(26, 52 + drop, 46, 56 + drop, BELT)
        c.part = "tangan_kiri"; c.line([(26, 38 + drop), (18, 56 + drop), (16, 72)], HERO_COAT, 6)
        lantern(c, 14, 76)
        c.part = "tangan_kanan"; c.line([(46, 40 + drop), (54, 54 + drop), (56, 68)], HERO_COAT_SH, 6)
        knife(c, 56, 68, 0)
        c.part = "kepala"
        hx, hy = 34 + f * 3, 16 + drop
        c.poly([(hx - 6, hy), (hx + 6, hy), (hx + 5, hy + 10), (hx, hy + 14), (hx - 5, hy + 10)], SKIN)
        c.rect(hx - 12, hy - 2, hx + 13, hy + 1, HERO_HAT)
        c.rect(hx - 6, hy - 8, hx + 7, hy - 1, HERO_HAT)
        c.rect(hx - 3, hy + 5, hx + 4, hy + 6, INK)
    else:  # rebah diam, topi lepas, lentera tergeletak
        c.part = "kaki_kanan"; c.line([(44, 84), (58, 86), (66, 88)], PANTS_SH, 6)
        c.rect(64, 84, 70, 90, BOOT)
        c.part = "kaki_kiri"; c.line([(44, 90), (56, 92), (64, 93)], PANTS, 6)
        c.rect(62, 90, 69, 94, BOOT)
        c.part = "torso"
        c.poly([(20, 78), (46, 80), (48, 90), (22, 92)], HERO_COAT)
        c.poly([(20, 78), (46, 80), (46, 84), (21, 84)], HERO_COAT_LT)
        c.rect(38, 80, 42, 91, BELT)
        c.part = "tangan_kiri"; c.line([(24, 84), (14, 90)], HERO_COAT, 5)
        lantern(c, 8, 78)
        c.part = "tangan_kanan"; c.line([(26, 90), (36, 94)], HERO_COAT_SH, 5)
        c.part = "kepala"
        c.ell(8, 74, 21, 88, SKIN)
        c.rect(10, 79, 17, 80, INK)
        c.rect(24, 70, 40, 73, HERO_HAT); c.rect(28, 65, 37, 71, HERO_HAT)


# ---------------- SELA (pendek, rambut panjang, gaun melebar) ----------------
def sela(c, view, action, f):
    cx = 36
    if action == "death":
        return sela_death(c, f)
    bob = BOB[f] if action == "walk" else (1 if action == "idle" and f in (1, 2) else 0)
    dy = bob + (3 if action == "hurt" and f == 1 else 0)
    lean = -3 if action == "hurt" else ([-2, -3, 1, 3, 2, 0][f] if action == "attack" else 0)
    sw = SWING[f] if action == "walk" else (1 if action == "idle" and f == 2 else 0)
    st = STEP[f] if action == "walk" else (0, 0, 0, 0)
    if view == "side":
        return sela_side(c, f, action, bob)
    for side, (dx, dyy) in enumerate([(st[0], st[1]), (st[2], st[3])]):
        c.part = "kaki_kanan" if side == 0 else "kaki_kiri"
        hx = cx - 5 + side * 10; fx = hx + dx
        c.line([(hx, 66 + dy), (fx, 90 + dyy)], SELA_DRESS_SH if side == 0 else PANTS, 5)
        c.rect(fx - 3, 90 + dyy, fx + 4, 94 + dyy, BOOT)
    atk_hand = [(49, 46), (51, 32), (53, 42), (55, 50), (51, 56), (48, 57)]
    skill_hand = [(47, 54), (46, 44), (48, 36), (52, 34), (49, 46), (47, 55)]
    rh = atk_hand[f] if action == "attack" else skill_hand[f] if action == "skill" else (43, 50) if action == "hurt" else (cx + 13, 59 - sw)
    c.part = "tangan_kanan"
    c.line([(cx + 9 + lean, 36 + dy), (cx + 14 + lean, 48 + dy), rh], SELA_DRESS_SH, 5)
    c.ell(rh[0] - 2, rh[1] - 2, rh[0] + 3, rh[1] + 3, SELA_SKIN_SH)
    knife(c, rh[0], rh[1], [0, 2, 1, 3, 0, 0][f] if action == "attack" else 0)
    # rambut belakang massa panjang (sebelum badan)
    c.part = "kepala"
    sway = sw // 2
    c.poly([(cx - 10 + lean, 16 + dy), (cx + 10 + lean, 16 + dy), (cx + 12 + sway, 52 + dy),
            (cx + 8 + sway, 64), (cx + 3 + sway, 56), (cx - 2 + sway, 66), (cx - 8 + sway, 58),
            (cx - 12 + sway, 62), (cx - 11, 40 + dy)], SELA_HAIR_SH)
    # gaun-mantel: bahu sempit, pinggang kecil, kelim lebar
    hem = sway
    c.part = "torso"
    c.poly([(cx - 10 + lean, 34 + dy), (cx + 10 + lean, 34 + dy), (cx + 7, 52 + dy),
            (cx + 15 + hem, 79), (cx + 6 + hem, 76), (cx + hem, 80), (cx - 7 + hem, 76),
            (cx - 15 + hem, 79), (cx - 7, 52 + dy)], SELA_DRESS)
    c.poly([(cx + 3 + lean, 34 + dy), (cx + 10 + lean, 34 + dy), (cx + 7, 52 + dy),
            (cx + 15 + hem, 79), (cx + 7 + hem, 77), (cx + 4, 52 + dy)], SELA_DRESS_SH)
    c.line([(cx - 9 + lean, 36 + dy), (cx - 6, 52 + dy), (cx - 12 + hem, 77)], SELA_DRESS_LT, 2)
    c.line([(cx - 13 + hem, 78), (cx + 13 + hem, 78)], GOLD, 1)
    if view == "front":
        c.poly([(cx - 4 + lean, 35 + dy), (cx + 4 + lean, 35 + dy), (cx, 46 + dy)], SELA_SKIN_SH)
        # liontin bulan sabit
        c.ell(cx - 3 + lean, 42 + dy, cx + 4 + lean, 50 + dy, GOLD)
        c.ell(cx - 1 + lean, 41 + dy, cx + 5 + lean, 49 + dy, SELA_DRESS)
        for by in (54, 60, 66):
            c.px(cx + lean, by + dy, GOLD)
    c.rect(cx - 8, 51 + dy, cx + 9, 55 + dy, BELT)
    c.rect(cx - 2, 52 + dy, cx + 3, 55 + dy, GOLD)
    lh = (cx - 13, 59 + sw) if action not in ("attack", "skill") else (cx - 13, 57)
    if action == "hurt":
        lh = (cx - 7, 52)
    if action == "skill":  # rantai diayun ke depan
        lh = [(24, 58), (22, 50), (24, 42), (28, 40), (25, 50), (24, 57)][f]
    c.part = "tangan_kiri"
    c.line([(cx - 9 + lean, 36 + dy), (cx - 14 + lean, 48 + dy), lh], SELA_DRESS, 5)
    c.ell(lh[0] - 2, lh[1] - 2, lh[0] + 3, lh[1] + 3, SELA_SKIN)
    chain_loop(c, lh[0], lh[1] + 1, sway=sway)
    # kepala + rambut depan
    c.part = "kepala"
    hx = cx + lean
    if view == "front":
        c.poly([(hx - 6, 17 + dy), (hx + 6, 17 + dy), (hx + 5, 27 + dy), (hx + 2, 31 + dy), (hx - 3, 31 + dy), (hx - 6, 26 + dy)], SELA_SKIN)
        c.poly([(hx + 2, 17 + dy), (hx + 6, 17 + dy), (hx + 5, 27 + dy), (hx + 2, 31 + dy)], SELA_SKIN_SH)
        c.rect(hx - 4, 21 + dy, hx - 1, 22 + dy, INK); c.rect(hx + 2, 21 + dy, hx + 5, 22 + dy, INK)
        c.px(hx - 3, 23 + dy, INK); c.px(hx + 3, 23 + dy, INK)
        c.rect(hx - 2, 28 + dy, hx + 3, 29 + dy, (120, 66, 62, 255))
    c.poly([(hx - 9, 22 + dy), (hx - 8, 11 + dy), (hx - 2, 8 + dy), (hx + 6, 9 + dy),
            (hx + 9, 14 + dy), (hx + 8, 24 + dy), (hx + 5, 18 + dy), (hx - 2, 15 + dy), (hx - 6, 18 + dy)], SELA_HAIR)
    c.line([(hx - 7, 13 + dy), (hx - 8, 30 + dy), (hx - 9 + sway, 48)], SELA_HAIR_LT, 2)
    c.line([(hx - 10, 24 + dy), (hx - 11 + sway, 52)], SELA_HAIR_LT, 2)
    c.line([(hx + 10, 26 + dy), (hx + 11 + sway, 50)], SELA_HAIR_SH, 2)
    c.line([(hx - 4, 10 + dy), (hx - 5, 16 + dy)], SELA_HAIR_LT, 2)
    c.line([(hx + 7, 14 + dy), (hx + 8, 32 + dy)], SELA_HAIR, 3)
    c.px(hx - 7, 10 + dy, GOLD); c.px(hx - 6, 9 + dy, GOLD)  # jepit bulan kecil


def sela_side(c, f, action, bob):
    cx, dy = 34, bob
    st = STEP[f] if action == "walk" else (0, 0, 0, 0)
    sw = SWING[f] if action == "walk" else 0
    for side, (dx, dyy) in enumerate([(st[0] * 3, st[1]), (st[2] * 3, st[3])]):
        c.part = "kaki_kanan" if side == 0 else "kaki_kiri"
        fx = cx + dx
        c.line([(cx, 68 + dy), (fx, 90 + dyy)], SELA_DRESS_SH if side == 0 else PANTS, 5)
        c.rect(fx - 2, 90 + dyy, fx + 6, 94 + dyy, BOOT)
    c.part = "kepala"  # rambut mengalir ke belakang
    c.poly([(cx - 4, 12 + dy), (cx + 6, 14 + dy), (cx + 2, 34 + dy), (cx - 6 - sw, 62),
            (cx - 12 - sw, 66), (cx - 10, 40 + dy), (cx - 9, 20 + dy)], SELA_HAIR_SH)
    c.part = "torso"
    c.poly([(cx - 7, 34 + dy), (cx + 7, 34 + dy), (cx + 6, 52 + dy), (cx + 11, 79),
            (cx - 2, 76), (cx - 13 - sw // 2, 80), (cx - 8, 52 + dy)], SELA_DRESS)
    c.line([(cx + 4, 36 + dy), (cx + 8, 77)], SELA_DRESS_LT, 2)
    c.rect(cx - 8, 51 + dy, cx + 7, 55 + dy, BELT)
    rh = (cx - 1 - sw * 2, 59)
    c.part = "tangan_kanan"
    c.line([(cx + 2, 37 + dy), rh], SELA_DRESS_SH, 5)
    c.ell(rh[0] - 2, rh[1] - 2, rh[0] + 3, rh[1] + 3, SELA_SKIN_SH)
    knife(c, rh[0], rh[1], 0)
    lh = (cx + 5 + sw * 2, 59)
    c.part = "tangan_kiri"
    c.line([(cx + 4, 37 + dy), (cx + 7, 48 + dy), lh], SELA_DRESS, 5)
    c.ell(lh[0] - 2, lh[1] - 2, lh[0] + 3, lh[1] + 3, SELA_SKIN)
    chain_loop(c, lh[0], lh[1] + 1, sway=sw)
    c.part = "kepala"
    hx = cx + 3
    c.poly([(hx - 5, 17 + dy), (hx + 5, 17 + dy), (hx + 7, 22 + dy), (hx + 4, 28 + dy), (hx - 1, 31 + dy), (hx - 5, 27 + dy)], SELA_SKIN)
    c.px(hx + 3, 22 + dy, INK)
    c.poly([(hx - 7, 24 + dy), (hx - 6, 11 + dy), (hx + 2, 8 + dy), (hx + 7, 13 + dy), (hx + 6, 19 + dy), (hx - 2, 15 + dy)], SELA_HAIR)


def sela_death(c, f):
    if f < 3:
        drop = [4, 12, 22][f]
        c.part = "kaki_kanan"; c.line([(31, 68 + drop), (28, 92)], PANTS, 5); c.rect(24, 90, 32, 94, BOOT)
        c.part = "kaki_kiri"; c.line([(41, 68 + drop), (47, 88)], SELA_DRESS_SH, 5); c.rect(43, 86, 51, 90, BOOT)
        c.part = "kepala"
        c.poly([(25, 18 + drop), (47, 20 + drop), (50, 58 + drop), (38, 66 + drop), (26, 58 + drop)], SELA_HAIR_SH)
        c.part = "torso"
        c.poly([(26, 36 + drop), (46, 38 + drop), (52, 78), (24, 78), (27, 54 + drop)], SELA_DRESS)
        c.part = "tangan_kiri"; c.line([(27, 42 + drop), (18, 60 + drop)], SELA_DRESS, 5)
        chain_loop(c, 16, 64)
        c.part = "tangan_kanan"; c.line([(45, 42 + drop), (54, 58 + drop)], SELA_DRESS_SH, 5)
        knife(c, 54, 60 + drop, 0)
        c.part = "kepala"
        hx, hy = 35 + f * 3, 18 + drop
        c.ell(hx - 7, hy - 6, hx + 8, hy + 10, SELA_HAIR)
        c.ell(hx - 4, hy, hx + 6, hy + 12, SELA_SKIN)
        c.rect(hx - 2, hy + 6, hx + 5, hy + 7, INK)
    else:
        c.part = "kaki_kanan"; c.line([(44, 86), (62, 90)], PANTS, 5); c.rect(60, 87, 67, 92, BOOT)
        c.part = "kaki_kiri"; c.line([(44, 91), (60, 93)], SELA_DRESS_SH, 5); c.rect(58, 90, 65, 94, BOOT)
        c.part = "kepala"
        c.poly([(10, 72), (30, 74), (34, 90), (12, 92)], SELA_HAIR_SH)
        c.part = "torso"
        c.poly([(22, 78), (48, 80), (50, 91), (24, 92)], SELA_DRESS)
        c.line([(24, 80), (47, 82)], SELA_DRESS_LT, 2)
        c.part = "tangan_kiri"; c.line([(26, 86), (16, 92)], SELA_DRESS, 5)
        chain_loop(c, 12, 80)
        c.part = "tangan_kanan"; c.line([(28, 91), (38, 94)], SELA_DRESS_SH, 5)
        c.part = "kepala"
        c.ell(9, 74, 22, 88, SELA_SKIN)
        c.poly([(9, 74), (22, 74), (20, 80), (11, 80)], SELA_HAIR)
        c.rect(12, 82, 18, 83, INK)


# ---------------- GUARD (lebar, gelang kunci) ----------------
# Kiri/kanan ANATOMIS: menghadap kamera, tangan kanan guard di kiri layar
# (anchor tangan_kanan x=-0.29, gelang kunci di pinggul kanannya).
def guard(c, view, action, f):
    cx = 36
    if action == "death":
        return guard_death(c, f)
    bob = BOB[f] if action == "walk" else (1 if action == "idle" and f in (1, 2) else 0)
    dy = bob + (3 if action == "hurt" and f == 1 else 0)
    lean = -3 if action == "hurt" else ([-2, -3, 1, 3, 2, 0][f] if action == "attack" else 0)
    sw = SWING[f] if action == "walk" else 0
    st = STEP[f] if action == "walk" else (0, 0, 0, 0)
    if view == "side":
        return guard_side(c, f, action, bob)
    for side, (dx, dyy) in enumerate([(st[0], st[1]), (st[2], st[3])]):
        c.part = "kaki_kanan" if side == 0 else "kaki_kiri"
        hx = cx - 7 + side * 14; fx = hx + dx
        c.line([(hx, 56 + dy), (hx + dx // 2, 74), (fx, 90 + dyy)], GUARD_UNI_SH if side == 0 else PANTS, 7)
        c.rect(fx - 4, 90 + dyy, fx + 5, 94 + dyy, BOOT)
    atk_hand = [(53, 42), (55, 26), (57, 38), (58, 48), (54, 54), (51, 56)]
    skill_hand = [(51, 54), (52, 44), (53, 34), (55, 32), (52, 44), (51, 54)]
    rh = atk_hand[f] if action == "attack" else skill_hand[f] if action == "skill" else (46, 48) if action == "hurt" else (cx + 17, 58 - sw)
    c.part = "tangan_kiri"
    c.line([(cx + 13 + lean, 35 + dy), (cx + 18 + lean, 47 + dy), rh], GUARD_UNI_SH, 7)
    c.ell(rh[0] - 2, rh[1] - 2, rh[0] + 3, rh[1] + 3, GUARD_SKIN_SH)
    # tongkat
    bang = [0, 2, 1, 3, 0, 0][f] if action == "attack" else 0
    if bang == 2:
        c.line([rh, (rh[0] + 2, rh[1] - 16)], BELT, 3)
    elif bang == 1:
        c.line([rh, (rh[0] + 15, rh[1] - 2)], BELT, 3)
    elif bang == 3:
        c.line([rh, (rh[0] + 12, rh[1] + 9)], BELT, 3)
    else:
        c.line([rh, (rh[0] + 1, rh[1] + 15)], (122, 88, 54, 255), 4)
    c.part = "torso"
    c.poly([(cx - 15 + lean, 32 + dy), (cx + 15 + lean, 32 + dy), (cx + 12, 56 + dy),
            (cx - 12, 56 + dy)], GUARD_UNI)
    c.poly([(cx + 5 + lean, 32 + dy), (cx + 15 + lean, 32 + dy), (cx + 12, 56 + dy), (cx + 6, 56 + dy)], GUARD_UNI_SH)
    c.line([(cx - 14 + lean, 34 + dy), (cx - 11, 55 + dy)], GUARD_UNI_LT, 2)
    # epaulette emas
    c.rect(cx - 16 + lean, 30 + dy, cx - 8 + lean, 34 + dy, GOLD)
    c.rect(cx + 9 + lean, 30 + dy, cx + 17 + lean, 34 + dy, (168, 126, 50, 255))
    if view == "front":
        c.line([(cx + lean, 34 + dy), (cx, 56 + dy)], GUARD_UNI_SH, 2)
        for by in (38, 44, 50):
            c.rect(cx - 5 + lean, by + dy, cx - 2 + lean, by + 2 + dy, GOLD)
            c.rect(cx + 3 + lean, by + dy, cx + 6 + lean, by + 2 + dy, GOLD)
        c.rect(cx - 11 + lean, 40 + dy, cx - 6 + lean, 45 + dy, GUARD_UNI_SH)  # saku
    else:
        c.line([(cx + lean, 34 + dy), (cx, 56 + dy)], GUARD_UNI_SH, 2)
    c.rect(cx - 12, 54 + dy, cx + 13, 59 + dy, BELT)
    c.rect(cx - 3, 55 + dy, cx + 4, 59 + dy, BRASS)
    lh = (cx - 17, 58 + sw) if action not in ("attack", "skill") else (cx - 17, 56)
    if action == "hurt":
        lh = (cx - 9, 50)
    c.part = "tangan_kanan"
    c.line([(cx - 13 + lean, 35 + dy), (cx - 18 + lean, 47 + dy), lh], GUARD_UNI, 7)
    c.line([(cx - 15 + lean, 37 + dy), (cx - 18 + lean, 46 + dy)], GUARD_UNI_LT, 2)
    c.ell(lh[0] - 2, lh[1] - 2, lh[0] + 3, lh[1] + 3, GUARD_SKIN)
    key_ring(c, cx - 15, 63 + dy)  # gelang kunci di pinggul kiri layar
    c.part = "kepala"
    hx = cx + lean
    if view == "front":
        c.poly([(hx - 7, 15 + dy), (hx + 7, 15 + dy), (hx + 6, 26 + dy), (hx + 3, 30 + dy), (hx - 4, 30 + dy), (hx - 7, 25 + dy)], GUARD_SKIN)
        c.poly([(hx + 3, 15 + dy), (hx + 7, 15 + dy), (hx + 6, 26 + dy), (hx + 3, 30 + dy)], GUARD_SKIN_SH)
        c.rect(hx - 7, 15 + dy, hx + 8, 18 + dy, GUARD_SKIN_SH)
        c.rect(hx - 5, 19 + dy, hx - 1, 20 + dy, INK); c.rect(hx + 2, 19 + dy, hx + 6, 20 + dy, INK)
        c.px(hx - 3, 21 + dy, INK); c.px(hx + 4, 21 + dy, INK)
        c.rect(hx - 5, 25 + dy, hx + 6, 28 + dy, (52, 40, 34, 255))  # kumis tebal
        c.rect(hx - 2, 28 + dy, hx + 3, 29 + dy, (96, 58, 44, 255))
    else:
        c.rect(hx - 7, 15 + dy, hx + 8, 29 + dy, (52, 40, 34, 255))
    c.poly([(hx - 8, 15 + dy), (hx + 8, 15 + dy), (hx + 7, 7 + dy), (hx - 6, 7 + dy)], GUARD_UNI_SH)
    c.rect(hx - 8, 12 + dy, hx + 8, 15 + dy, GUARD_UNI)
    c.rect(hx - 11, 14 + dy, hx + 12, 17 + dy, GUARD_UNI_SH)
    c.px(hx, 9 + dy, GOLD); c.px(hx, 10 + dy, GOLD)


def guard_side(c, f, action, bob):
    cx, dy = 34, bob
    st = STEP[f] if action == "walk" else (0, 0, 0, 0)
    sw = SWING[f] if action == "walk" else 0
    for side, (dx, dyy) in enumerate([(st[0] * 3, st[1]), (st[2] * 3, st[3])]):
        c.part = "kaki_kanan" if side == 0 else "kaki_kiri"
        fx = cx + dx
        c.line([(cx, 56 + dy), (cx + dx // 2, 74), (fx, 90 + dyy)], GUARD_UNI_SH if side == 0 else PANTS, 7)
        c.rect(fx - 2, 90 + dyy, fx + 7, 94 + dyy, BOOT)
    c.part = "torso"
    c.poly([(cx - 9, 32 + dy), (cx + 9, 32 + dy), (cx + 8, 57 + dy), (cx - 9, 57 + dy)], GUARD_UNI)
    c.poly([(cx + 3, 32 + dy), (cx + 9, 32 + dy), (cx + 8, 57 + dy), (cx + 3, 57 + dy)], GUARD_UNI_LT)
    c.rect(cx - 10, 30 + dy, cx - 2, 34 + dy, GOLD)
    c.rect(cx - 9, 54 + dy, cx + 9, 59 + dy, BELT)
    rh = (cx + 1 - sw * 2, 58)
    c.part = "tangan_kiri"
    c.line([(cx + 3, 36 + dy), rh], GUARD_UNI_SH, 6)
    c.ell(rh[0] - 2, rh[1] - 2, rh[0] + 3, rh[1] + 3, GUARD_SKIN_SH)
    c.line([rh, (rh[0] + 1, rh[1] + 15)], BELT, 3)
    lh = (cx + 6 + sw * 2, 58)
    c.part = "tangan_kanan"
    c.line([(cx + 5, 36 + dy), (cx + 8, 48 + dy), lh], GUARD_UNI, 7)
    c.ell(lh[0] - 2, lh[1] - 2, lh[0] + 3, lh[1] + 3, GUARD_SKIN)
    key_ring(c, cx - 8, 63 + dy)
    c.part = "kepala"
    hx = cx + 3
    c.poly([(hx - 6, 15 + dy), (hx + 6, 15 + dy), (hx + 8, 20 + dy), (hx + 6, 27 + dy), (hx, 30 + dy), (hx - 6, 26 + dy)], GUARD_SKIN)
    c.rect(hx - 6, 15 + dy, hx + 7, 18 + dy, GUARD_SKIN_SH)
    c.px(hx + 4, 20 + dy, INK)
    c.rect(hx + 1, 25 + dy, hx + 7, 28 + dy, (52, 40, 34, 255))
    c.poly([(hx - 7, 15 + dy), (hx + 7, 15 + dy), (hx + 6, 7 + dy), (hx - 5, 7 + dy)], GUARD_UNI_SH)
    c.rect(hx - 10, 14 + dy, hx + 13, 17 + dy, GUARD_UNI_SH)
    c.px(hx + 1, 9 + dy, GOLD)


def guard_death(c, f):
    if f < 3:
        drop = [4, 12, 22][f]
        c.part = "kaki_kanan"; c.line([(29, 56 + drop), (26, 92)], GUARD_UNI_SH, 7); c.rect(21, 90, 30, 94, BOOT)
        c.part = "kaki_kiri"; c.line([(43, 56 + drop), (48, 88)], PANTS, 7); c.rect(44, 86, 53, 90, BOOT)
        c.part = "torso"
        c.poly([(21, 32 + drop), (51, 36 + drop), (49, 58 + drop), (23, 58 + drop)], GUARD_UNI)
        c.rect(23, 54 + drop, 49, 59 + drop, BELT)
        c.part = "tangan_kanan"; c.line([(23, 38 + drop), (15, 58 + drop)], GUARD_UNI, 7)
        key_ring(c, 16, 66 + drop // 2)
        c.part = "tangan_kiri"; c.line([(49, 40 + drop), (57, 56 + drop)], GUARD_UNI_SH, 7)
        c.line([(57, 56 + drop), (58, 72)], BELT, 3)
        c.part = "kepala"
        hx, hy = 35 + f * 3, 16 + drop
        c.poly([(hx - 7, hy), (hx + 7, hy), (hx + 6, hy + 11), (hx, hy + 15), (hx - 6, hy + 11)], GUARD_SKIN)
        c.rect(hx - 5, hy + 9, hx + 6, hy + 12, (52, 40, 34, 255))
        c.rect(hx - 11, hy - 2, hx + 12, hy + 1, GUARD_UNI_SH)
        c.rect(hx - 7, hy - 8, hx + 8, hy - 1, GUARD_UNI_SH)
    else:
        c.part = "kaki_kanan"; c.line([(44, 84), (62, 88)], GUARD_UNI_SH, 7); c.rect(60, 84, 68, 90, BOOT)
        c.part = "kaki_kiri"; c.line([(44, 90), (60, 93)], PANTS, 7); c.rect(58, 90, 66, 94, BOOT)
        c.part = "torso"
        c.poly([(20, 76), (48, 78), (50, 91), (22, 92)], GUARD_UNI)
        c.line([(22, 79), (47, 81)], GUARD_UNI_LT, 2)
        c.rect(38, 78, 43, 91, BELT)
        c.part = "tangan_kanan"; c.line([(24, 84), (14, 90)], GUARD_UNI, 6)
        key_ring(c, 10, 74)
        c.part = "tangan_kiri"; c.line([(26, 90), (36, 94)], GUARD_UNI_SH, 6)
        c.part = "kepala"
        c.ell(7, 72, 21, 88, GUARD_SKIN)
        c.rect(10, 82, 19, 85, (52, 40, 34, 255))
        c.rect(24, 68, 40, 71, GUARD_UNI_SH); c.rect(28, 62, 37, 69, GUARD_UNI_SH)


DRAW = {"hero": hero, "sela": sela, "guard": guard}
EXPLORE_ROWS = [("front", "idle", 4), ("front", "walk", 6), ("back", "walk", 6),
                ("side", "walk", 6), ("front", "attack", 6), ("front", "hurt", 3),
                ("front", "death", 6)]
BATTLE_ROWS = [("front", "idle", 4), ("front", "attack", 6), ("front", "skill", 6),
               ("front", "hurt", 3), ("front", "death", 6)]


def sheet(name, rows, cw, ch, mask=False):
    out = Image.new("RGBA", (cw * 6, ch * len(rows)), (0, 0, 0, 0))
    mout = Image.new("RGBA", (cw * 6, ch * len(rows)), (0, 0, 0, 0)) if mask else None
    for r, (view, action, n) in enumerate(rows):
        for f in range(n):
            c = C(cw // 2, ch // 2, mask=mask)
            DRAW[name](c, view, action, f)
            if mask:
                im, mk = c.finish()
                mout.paste(mk, (f * cw, r * ch))
            else:
                im = c.finish()
            out.paste(im, (f * cw, r * ch))
    return out, mout


def portraits():
    """Portrait hero/Sela: tinta di atas bust lama — mata tidak lagi putih
    kartun, bidang bayang pipi/rahang, arsiran bahu/kerah, lipatan kain."""
    for name in ("hero", "sela"):
        for suf in ("", "_waspada", "_lelah"):
            p = os.path.join(ART, f"{name}_portrait{suf}.png")
            im = Image.open(p).convert("RGBA")
            d = ImageDraw.Draw(im, "RGBA")
            w, h = im.size
            # gelapkan sklera terang -> bidang mata bayang (bukan putih penuh)
            px = im.load()
            for y in range(h):
                for x in range(w):
                    r, g, b, a = px[x, y]
                    if a > 0 and r > 225 and g > 220 and b > 205 and y < h * 0.55:
                        px[x, y] = (172, 150, 122, a)
            # bidang bayang sisi kanan wajah/bahu + arsiran diagonal
            d.polygon([(w * 0.62, 0), (w, 0), (w, h), (w * 0.78, h), (w * 0.70, h * 0.45)], fill=(18, 14, 24, 42))
            for i in range(26):
                x = w * 0.66 + i * 3.2
                d.line([(x, h * 0.62 + (i % 5) * 6), (x - 14, h * 0.62 + 26 + (i % 5) * 6)], fill=(10, 8, 14, 48), width=2)
            for i in range(16):  # arsiran kerah/bahu kiri
                x = w * 0.08 + i * 4
                d.line([(x, h * 0.86), (x - 10, h * 0.86 + 22)], fill=(10, 8, 14, 40), width=2)
            # garis rahang + bawah mata (bidang, bukan outline kartun)
            d.line([(w * 0.38, h * 0.52), (w * 0.46, h * 0.60), (w * 0.58, h * 0.58)], fill=(70, 48, 36, 70), width=3)
            im.save(p)
            print("portrait", p)


if __name__ == "__main__":
    for name in ("hero", "sela", "guard"):
        im, _ = sheet(name, EXPLORE_ROWS, 144, 192)
        im.save(os.path.join(ART, f"{name}_explore_sheet.png")); print(name, "explore", im.size)
        im, mk = sheet(name, BATTLE_ROWS, 240, 320, mask=(name == "guard"))
        im.save(os.path.join(ART, f"{name}_battle_sheet.png")); print(name, "battle", im.size)
        if mk is not None:
            mk.save(os.path.join(MASK, "guard_battle_mask.png")); print("guard mask", mk.size)
    portraits()
    # contact sheet QC: idle/jalan-bawah/samping/serang tiap tokoh
    qc = Image.new("RGB", (432, 3 * 4 * 96), (28, 24, 32))
    for i, name in enumerate(("hero", "sela", "guard")):
        im = Image.open(os.path.join(ART, f"{name}_explore_sheet.png"))
        for j, r in enumerate((0, 1, 3, 4)):
            strip = im.crop((0, r * 192, 864, (r + 1) * 192)).resize((432, 96), Image.NEAREST)
            qc.paste(strip, (0, (i * 4 + j) * 96), strip)
    os.makedirs(os.path.join(ROOT, "qc/v105-after"), exist_ok=True)
    qc.save(os.path.join(ROOT, "qc/v105-after/contact-karakter-v105.png"))
    print("contact qc/v105-after/contact-karakter-v105.png")
