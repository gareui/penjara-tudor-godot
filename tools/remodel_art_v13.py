#!/usr/bin/env python3
"""Penjara Tudor v13: remodel art karakter + portrait baru + model item.

Jalankan SEKALI dari aset v12 (grading bersifat kumulatif bila diulang;
pulihkan dari git bila perlu mengulang). Tidak menyentuh scripts/docs.

1. Karakter/musuh/NPC/boss yang ada (explore+battle+hero_portrait):
   nama+dimensi+siluet+kaki persis sama. Shading berarah cahaya lentera
   amber dari kiri-atas (hangat+terang) ke kanan-bawah (dingin+gelap),
   kontras/S-curve, posterize bersih, outline gelap di tepi dalam siluet,
   rim light amber di tepi kiri/atas, tekstur chunky halus, aksen detail
   per tokoh. Palet Tudor: hitam/abu/sepia/lumut/krem/merah kusam.
   Api bebas tidak ditambah; lilin cultist tetap lilin (api hanya Seq.7).
2. Portrait baru 288x360 (guard/boss/cultist/dog/sipir/wraith/sela/
   sela_wraith/prisoner): bust besar dari crop kepala+torso sprite battle
   masing-masing, latar gelap bergradasi + glow amber redup kiri-atas,
   bingkai ganda + rivet sudut. Latar hero_portrait diperbagus serupa.
3. Item baru 128x128 transparan, digambar prosedural (supersample 4x):
   roti, penenang, kain, minyak, daging, peluru, perak, kunci,
   characteristic, senapan, perangkap, panji, artefak.
4. Proyek .piskel untuk semua aset baru/diubah (format save() v12).
5. Contact sheet /tmp/v13-art-contact.png.
"""
import base64
import io
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "assets" / "art"
PISKEL = ROOT / "assets" / "piskel"

INK = (13, 11, 10, 255)
CREAM = (222, 208, 178, 255)
AMBER = (232, 154, 62, 255)
AMBER_LT = (255, 214, 140, 255)
AMBER_DIM = (146, 96, 44, 255)
BLOOD = (128, 32, 34, 255)
BLOOD_LT = (172, 54, 48, 255)
MOSS = (74, 96, 52, 255)
STEEL = (150, 156, 164, 255)
STEEL_DK = (72, 76, 84, 255)
WOOD = (104, 74, 44, 255)
WOOD_LT = (146, 108, 66, 255)
WOOD_DK = (64, 44, 26, 255)
BONE = (216, 202, 172, 255)

CHARACTERS = ["hero_explore", "hero_battle", "hero_portrait",
              "guard_explore", "guard_battle", "boss_battle",
              "cultist_explore", "cultist_battle",
              "prisoner_explore", "prisoner_battle",
              "sela_explore", "sela_battle",
              "sela_wraith_explore", "sela_wraith_battle",
              "sipir_explore", "sipir_battle",
              "wraith_explore", "wraith_battle",
              "dog_explore", "dog_battle"]

# portrait baru -> sprite battle sumbernya
PORTRAITS = {"guard_portrait": "guard_battle",
             "boss_portrait": "boss_battle",
             "cultist_portrait": "cultist_battle",
             "dog_portrait": "dog_battle",
             "sipir_portrait": "sipir_battle",
             "wraith_portrait": "wraith_battle",
             "sela_portrait": "sela_battle",
             "sela_wraith_portrait": "sela_wraith_battle",
             "prisoner_portrait": "prisoner_battle"}


def save(name, im):
    im.save(ART / f"{name}.png")
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    layer = {"name": "Layer 1", "opacity": 1, "frameCount": 1,
             "chunks": [{"layout": [[0]], "base64PNG":
                         "data:image/png;base64," +
                         base64.b64encode(buf.getvalue()).decode()}]}
    proj = {"modelVersion": 2,
            "piskel": {"name": name, "description": "Penjara Tudor v13",
                       "fps": 12, "height": im.height, "width": im.width,
                       "layers": [json.dumps(layer)], "hiddenFrames": []}}
    PISKEL.mkdir(parents=True, exist_ok=True)
    (PISKEL / f"{name}.piskel").write_text(json.dumps(proj))
    print("save", name, im.size)


def load(name):
    return Image.open(ART / f"{name}.png").convert("RGBA")


# ---------- grading berarah lentera ----------
def directional_grade(im, strength=1.0, rim_px=2, texture=5.0):
    """Cahaya amber kiri-atas -> bayangan dingin kanan-bawah.

    Hanya piksel opak yang diubah; siluet/alpha tidak digeser.
    Tepi dalam siluet digelapkan (outline), tepi kiri/atas diberi rim amber.
    """
    arr = np.asarray(im).astype(np.float32)
    h, w = arr.shape[:2]
    alpha = arr[..., 3]
    opaque = alpha >= 40
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # 1 di kiri-atas, 0 di kanan-bawah (diukur dari bbox siluet)
    ys, xs = np.where(opaque)
    if len(xs):
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    else:
        x0, x1, y0, y1 = 0, w - 1, 0, h - 1
    fx = (xx - x0) / max(1, x1 - x0)
    fy = (yy - y0) / max(1, y1 - y0)
    light = np.clip(1.0 - (fx * 0.58 + fy * 0.42), 0, 1) ** 1.25

    rgb = arr[..., :3]
    # S-curve kontras lembut
    rgb = np.clip(rgb + (rgb - 128) * 0.14 * strength, 0, 255)
    # terang/gelap berarah
    gain = (0.78 + 0.42 * light * strength)[..., None]
    rgb = rgb * gain
    # sisi terang dihangatkan ke amber, sisi gelap didinginkan+desaturasi
    warm = np.array([1.10, 0.99, 0.80], np.float32)
    cool = np.array([0.88, 0.94, 1.06], np.float32)
    tint = cool[None, None, :] + (warm - cool)[None, None, :] * light[..., None]
    rgb = rgb * (1 + (tint - 1) * 0.75 * strength)
    gray = rgb.mean(axis=2, keepdims=True)
    rgb = rgb + (gray - rgb) * (1 - light[..., None]) * 0.16 * strength
    # kilau amber sangat redup di zona paling terang (pantulan lentera)
    rgb += np.array([46, 26, 4], np.float32)[None, None, :] * \
        (light ** 3)[..., None] * 0.55 * strength

    # tekstur chunky deterministik (blok seukuran piksel sprite)
    if texture:
        cell = max(2, h // 150)
        rng = np.random.default_rng(1307 + w * 7 + h)
        noise = rng.normal(0, texture, (h // cell + 2, w // cell + 2))
        noise = np.repeat(np.repeat(noise, cell, 0), cell, 1)[:h, :w]
        rgb += noise[..., None] * (0.35 + 0.65 * light)[..., None]

    # tepi siluet: outline gelap, rim amber di sisi kiri/atas
    pad = np.pad(opaque, 1)
    edge = opaque & (~pad[:-2, 1:-1] | ~pad[2:, 1:-1] |
                     ~pad[1:-1, :-2] | ~pad[1:-1, 2:])
    if rim_px > 1:  # tebalkan outline 1px ke dalam
        ep = np.pad(edge, 1)
        edge2 = opaque & (ep[:-2, 1:-1] | ep[2:, 1:-1] |
                          ep[1:-1, :-2] | ep[1:-1, 2:])
        rgb[edge2] *= 0.55
    lit_edge = edge & (~pad[1:-1, :-2] | ~pad[:-2, 1:-1])
    dark_edge = edge & ~lit_edge
    rgb[dark_edge] = rgb[dark_edge] * 0.30 + np.array([8, 7, 6]) * 0.70
    amber = np.array(AMBER[:3], np.float32)
    rgb[lit_edge] = rgb[lit_edge] * 0.42 + amber * 0.58

    out = np.dstack([np.clip(rgb, 0, 255), alpha]).astype(np.uint8)
    out[~opaque] = (0, 0, 0, 0)
    return Image.fromarray(out, "RGBA")


def clean_base(im):
    """Bersihkan speckle + posterize sebelum grading (alpha dipertahankan)."""
    a = im.split()[3].point(lambda v: 255 if v >= 40 else 0)
    rgb = Image.merge("RGB", im.split()[:3])
    if im.height >= 200:
        rgb = rgb.filter(ImageFilter.MedianFilter(3))
    rgb = ImageOps.posterize(rgb, 6)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.10)
    rgb = ImageEnhance.Color(rgb).enhance(1.10)
    rgb = ImageEnhance.Sharpness(rgb).enhance(1.35)
    out = rgb.convert("RGBA")
    out.putalpha(a)
    return out


def bbox_frac(im, fx, fy):
    bb = im.getbbox() or (0, 0, im.width, im.height)
    return (bb[0] + fx * (bb[2] - bb[0]), bb[1] + fy * (bb[3] - bb[1]))


def accents(name, im):
    """Aksen detail kecil per tokoh; posisi fraksi bbox seperti v12."""
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay, "RGBA")
    u = max(1.6, im.height / 150.0)  # satuan detail

    def dot(fx, fy, r, col):
        x, y = bbox_frac(im, fx, fy)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)

    def glow(fx, fy, r, col=(255, 176, 84, 46)):
        x, y = bbox_frac(im, fx, fy)
        for i in range(3, 0, -1):
            rr = r * i / 2.2
            d.ellipse([x - rr, y - rr, x + rr, y + rr],
                      fill=col[:3] + (col[3] // (4 - i),))

    def line(fx0, fy0, fx1, fy1, col, wdt=None):
        x0, y0 = bbox_frac(im, fx0, fy0)
        x1, y1 = bbox_frac(im, fx1, fy1)
        d.line([x0, y0, x1, y1], fill=col, width=max(1, int(wdt or u)))

    if name.startswith("hero"):
        glow(0.80, 0.58, u * 7)                      # halo lentera
        dot(0.80, 0.58, u * 1.7, AMBER_LT)           # inti lentera
        line(0.36, 0.63, 0.64, 0.63, WOOD_DK, u * 1.4)   # sabuk
        dot(0.50, 0.63, u * 1.3, AMBER)              # gesper
        if name == "hero_portrait":
            line(0.40, 0.55, 0.60, 0.55, (92, 26, 26, 255), u)  # lipatan syal
            line(0.42, 0.60, 0.58, 0.60, (92, 26, 26, 255), u)
            line(0.30, 0.78, 0.70, 0.95, (40, 28, 18, 255), u * 1.6)
    elif name.startswith(("guard", "boss", "sipir")):
        for fx in (0.30, 0.70):                      # rivet bahu
            dot(fx, 0.30, u * 0.9, STEEL)
        line(0.30, 0.55, 0.72, 0.55, (30, 32, 38, 255), u)     # sambungan plat
        if name.startswith("boss"):
            glow(0.50, 0.16, u * 6, (255, 92, 48, 60))
        if name.startswith("sipir"):
            dot(0.16, 0.62, u * 1.6, AMBER)          # kunci di perisai
            line(0.16, 0.65, 0.16, 0.74, AMBER, u * 1.2)
    elif name.startswith("cultist"):
        glow(0.50, 0.20, u * 5)                      # mata di kegelapan tudung
        if name == "cultist_battle":
            glow(0.76, 0.36, u * 8)                  # halo lilin (bukan api bebas)
        line(0.42, 0.62, 0.58, 0.62, AMBER_DIM, u)   # tali pinggang
        dot(0.50, 0.66, u * 1.1, AMBER)
    elif name.startswith("prisoner"):
        for i in range(3):                           # garis rusuk
            fy = 0.36 + i * 0.07
            line(0.40, fy, 0.60, fy + 0.015, (96, 66, 48, 200), u * 0.9)
        line(0.38, 0.24, 0.62, 0.24, (96, 66, 48, 160), u * 0.8)  # tulang selangka
    elif name.startswith("sela") and "wraith" not in name:
        line(0.40, 0.13, 0.47, 0.30, (120, 92, 66, 170), u)  # kilau rambut
        dot(0.60, 0.30, u * 0.9, BLOOD_LT)           # luka pipi ditegaskan
        line(0.34, 0.52, 0.66, 0.52, (34, 44, 40, 255), u)   # lipatan gaun
        line(0.40, 0.36, 0.62, 0.43, (96, 60, 44, 220), u)   # lipatan kain dada
        line(0.38, 0.43, 0.63, 0.43, (80, 50, 36, 255), u)
    elif "wraith" in name and name.startswith("sela"):
        glow(0.50, 0.26, u * 6, (168, 188, 216, 55))  # pendar dingin wajah
        line(0.36, 0.60, 0.64, 0.60, (52, 62, 84, 200), u)
    elif name.startswith("wraith"):
        glow(0.50, 0.20, u * 5, (255, 92, 48, 55))
        dot(0.50, 0.50, u * 1.2, AMBER)              # inti berlian dada
    elif name.startswith("dog"):
        glow(0.16, 0.34, u * 4, (255, 92, 48, 70))   # mata menyala
        line(0.30, 0.30, 0.62, 0.26, (168, 124, 80, 160), u)  # kilau punggung
    im.alpha_composite(overlay)
    return im


# ---------- latar portrait ----------
def portrait_bg(w=288, h=360):
    """Latar gelap sepia: gradasi vertikal, glow amber kiri-atas, vignette,
    blok batu samar, bingkai ganda + rivet/diamond sudut."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    top = np.array([44, 38, 32], np.float32)
    bot = np.array([16, 14, 13], np.float32)
    img = top[None, None, :] + (bot - top)[None, None, :] * (yy / h)[..., None]
    # glow lentera kiri-atas
    dist = np.sqrt((xx - w * 0.16) ** 2 + (yy - h * 0.14) ** 2)
    glow = np.clip(1 - dist / (w * 0.95), 0, 1) ** 2
    img += np.array([96, 58, 18], np.float32)[None, None, :] * glow[..., None]
    # blok batu samar
    mortar = ((yy % 46 < 2) | ((xx + (yy // 46 % 2) * 34) % 68 < 2))
    img[mortar] *= 0.72
    # vignette
    cx, cy = w / 2, h * 0.46
    vd = np.sqrt(((xx - cx) / (w * 0.72)) ** 2 + ((yy - cy) / (h * 0.72)) ** 2)
    img *= np.clip(1.12 - vd * 0.55, 0.35, 1.0)[..., None]
    out = Image.fromarray(np.dstack(
        [np.clip(img, 0, 255), np.full((h, w), 255, np.float32)]
    ).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(out, "RGBA")
    d.rectangle([3, 3, w - 4, h - 4], outline=INK, width=5)
    d.rectangle([10, 10, w - 11, h - 11], outline=AMBER_DIM, width=2)
    d.rectangle([15, 15, w - 16, h - 16], outline=(58, 48, 36, 255), width=1)
    for cx_, cy_ in ((10, 10), (w - 11, 10), (10, h - 11), (w - 11, h - 11)):
        d.polygon([(cx_, cy_ - 7), (cx_ + 7, cy_), (cx_, cy_ + 7),
                   (cx_ - 7, cy_)], fill=AMBER_DIM, outline=INK)
        d.ellipse([cx_ - 2, cy_ - 2, cx_ + 2, cy_ + 2], fill=AMBER_LT)
    return out


def make_portrait(name, src_name, remodeled):
    src = remodeled[src_name]
    bb = src.getbbox()
    x0, y0, x1, y1 = bb
    bw, bh = x1 - x0, y1 - y0
    if name == "dog_portrait":
        # kepala + leher anjing (sisi kiri sprite), bust besar
        crop_box = (x0, y0, x0 + int(bw * 0.52), y0 + int(bh * 0.80))
    else:
        # kepala + torso: tengah 74% lebar, 52% teratas siluet
        mx = int(bw * 0.13)
        frac = 0.46 if name == 'wraith_portrait' else 0.52
        crop_box = (x0 + mx, y0, x1 - mx, y0 + int(bh * frac))
    bust = src.crop(crop_box)
    # bust memenuhi tinggi dalam bingkai; lebar berlebih dipotong tengah
    inner_w, inner_h = 288 - 36, 360 - 30
    scale = inner_h / bust.height
    nw, nh = max(1, int(bust.width * scale)), inner_h
    bust = bust.resize((nw, nh), Image.LANCZOS)
    if nw > inner_w:
        left = (nw - inner_w) // 2
        bust = bust.crop((left, 0, left + inner_w, nh))
        nw = inner_w
    bust = directional_grade(bust, strength=0.55, rim_px=2, texture=2.0)
    bg = portrait_bg()
    # bayangan lembut di belakang bust
    shadow = Image.new("RGBA", bust.size, (0, 0, 0, 0))
    sh_alpha = bust.split()[3].point(lambda v: int(v * 0.55))
    shadow.putalpha(sh_alpha)
    shadow = shadow.filter(ImageFilter.GaussianBlur(7))
    px = (288 - nw) // 2
    py = 360 - 16 - nh
    bg.alpha_composite(shadow, (px + 10, py + 8))
    bg.alpha_composite(bust, (px, py))
    # bingkai digambar ulang di atas tepi bust agar rapi
    d = ImageDraw.Draw(bg, "RGBA")
    d.rectangle([3, 3, 284, 356], outline=INK, width=5)
    d.rectangle([10, 10, 277, 349], outline=AMBER_DIM, width=2)
    return bg


def hero_portrait_bg(im):
    """Latar baru di belakang bust hero yang sudah ada (dimensi tetap)."""
    bg = portrait_bg(im.width, im.height)
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    shadow.putalpha(im.split()[3].point(lambda v: int(v * 0.5)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(7))
    bg.alpha_composite(shadow, (10, 8))
    bg.alpha_composite(im, (0, 0))
    d = ImageDraw.Draw(bg, "RGBA")
    d.rectangle([3, 3, im.width - 4, im.height - 4], outline=INK, width=5)
    d.rectangle([10, 10, im.width - 11, im.height - 11],
                outline=AMBER_DIM, width=2)
    return bg


# ---------- item prosedural 128x128 ----------
SS = 4  # supersample


class Canvas:
    def __init__(self):
        self.im = Image.new("RGBA", (128 * SS, 128 * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def _s(self, pts):
        return [(x * SS, y * SS) for x, y in pts]

    def poly(self, pts, fill, outline=INK, w=2.2):
        self.d.polygon(self._s(pts), fill=fill)
        if outline:
            self.d.line(self._s(pts + [pts[0]]), fill=outline,
                        width=int(w * SS), joint="curve")

    def ellipse(self, box, fill, outline=INK, w=2.2):
        b = [v * SS for v in box]
        self.d.ellipse(b, fill=fill)
        if outline:
            self.d.ellipse(b, outline=outline, width=int(w * SS))

    def rect(self, box, fill, outline=INK, w=2.2, radius=0):
        b = [v * SS for v in box]
        if radius:
            self.d.rounded_rectangle(b, radius=radius * SS, fill=fill,
                                     outline=outline, width=int(w * SS))
        else:
            self.d.rectangle(b, fill=fill)
            if outline:
                self.d.rectangle(b, outline=outline, width=int(w * SS))

    def line(self, pts, fill, w=3):
        self.d.line(self._s(pts), fill=fill, width=int(w * SS), joint="curve")

    def arc(self, box, a0, a1, fill, w=3):
        self.d.arc([v * SS for v in box], a0, a1, fill=fill,
                   width=int(w * SS))

    def finish(self):
        im = self.im.resize((128, 128), Image.LANCZOS)
        im = directional_grade(im, strength=0.8, rim_px=1, texture=2.5)
        return im


def shade_col(col, f):
    return tuple(min(255, int(c * f)) for c in col[:3]) + (255,)


def item_roti():
    c = Canvas()
    c.ellipse([14, 92, 114, 110], (0, 0, 0, 70), outline=None)  # bayangan
    crust, crust_lt, crust_dk = (150, 104, 58, 255), (196, 146, 88, 255), (104, 68, 36, 255)
    c.ellipse([14, 34, 114, 104], crust)
    c.ellipse([14, 34, 114, 90], crust_lt, outline=None)
    c.ellipse([24, 44, 84, 72], (222, 176, 116, 255), outline=None)
    c.arc([16, 62, 112, 104], 15, 165, crust_dk, 5)              # dasar gelap
    for i, x in enumerate((38, 58, 78)):                          # sayatan
        c.line([(x, 52 + (i % 2) * 3), (x + 13, 66)], (240, 214, 164, 255), 6)
        c.line([(x, 55 + (i % 2) * 3), (x + 13, 69)], crust_dk, 2)
    for x, y in ((30, 78), (52, 86), (84, 80), (98, 68), (44, 62)):
        c.ellipse([x, y, x + 5, y + 4], crust_dk, outline=None)  # bintik panggang
    return c.finish()


def bottle(c, glass, glass_lt, liquid, label_col, emblem):
    c.ellipse([38, 104, 90, 116], (0, 0, 0, 70), outline=None)
    # badan + bahu + leher
    c.poly([(46, 52), (82, 52), (90, 70), (90, 104), (84, 110), (44, 110),
            (38, 104), (38, 70)], glass)
    c.rect([54, 30, 74, 54], glass)
    c.rect([52, 26, 76, 34], shade_col(glass, 0.75))              # bibir botol
    c.rect([57, 12, 71, 28], (176, 140, 96, 255))                 # gabus
    c.line([(57, 18), (71, 18)], WOOD_DK, 1.6)
    c.line([(57, 23), (71, 23)], WOOD_DK, 1.6)
    # cairan
    c.poly([(42, 74), (86, 74), (86, 103), (82, 107), (46, 107), (42, 103)],
           liquid, outline=None)
    c.line([(42, 74), (86, 74)], shade_col(liquid, 1.35), 3)
    # label krem
    c.rect([46, 80, 82, 102], label_col, outline=WOOD_DK, w=1.6, radius=2)
    emblem(c)
    # highlight kaca kiri
    c.line([(46, 58), (44, 100)], glass_lt, 5)
    c.line([(60, 34), (60, 50)], glass_lt, 4)
    c.line([(84, 72), (84, 102)], shade_col(glass, 0.55), 4)
    return c


def item_penenang():
    c = Canvas()

    def emblem(c):  # bulan sabit + tetes: penenang/malam
        c.ellipse([56, 84, 72, 99], (74, 96, 84, 255), outline=None)
        c.ellipse([61, 82, 76, 97], CREAM, outline=None)
        c.ellipse([72, 93, 77, 99], (74, 96, 84, 255), outline=None)
    return bottle(c, (52, 84, 66, 255), (150, 196, 168, 200),
                  (44, 110, 84, 255), CREAM, emblem).finish()


def item_minyak():
    c = Canvas()

    def emblem(c):  # tetes minyak amber di label
        c.poly([(64, 83), (58, 93), (60, 99), (68, 99), (70, 93)],
               AMBER, outline=AMBER_DIM, w=1.4)
        c.ellipse([61, 92, 65, 97], AMBER_LT, outline=None)
    return bottle(c, (96, 72, 40, 255), (232, 196, 130, 200),
                  (196, 124, 36, 255), (226, 204, 160, 255), emblem).finish()


def item_kain():
    c = Canvas()
    c.ellipse([18, 100, 112, 114], (0, 0, 0, 70), outline=None)
    cloth, cloth_lt, cloth_dk = (186, 172, 142, 255), (222, 210, 182, 255), (128, 116, 92, 255)
    # ujung kain terurai menjuntai ke kanan-bawah (rumbai)
    c.poly([(66, 62), (104, 74), (108, 100), (96, 92), (88, 106), (78, 94),
            (66, 102)], shade_col(cloth, 0.92))
    c.line([(74, 70), (100, 82)], cloth_dk, 2.6)
    # gulungan kain diagonal: badan silinder + spiral ujung kiri
    c.poly([(34, 34), (92, 52), (84, 84), (28, 66)], cloth)
    c.poly([(34, 34), (92, 52), (88, 66), (30, 48)], cloth_lt, outline=None)
    for t in (0.25, 0.5, 0.75):  # garis lilitan
        x0, y0 = 34 + 58 * t, 34 + 18 * t
        x1, y1 = 28 + 56 * t, 66 + 18 * t
        c.line([(x0, y0), (x1, y1)], cloth_dk, 2.6)
    c.ellipse([16, 30, 46, 70], cloth_lt)          # ujung gulungan
    c.ellipse([22, 37, 40, 63], cloth, outline=cloth_dk, w=2)
    c.ellipse([27, 43, 36, 57], cloth_lt, outline=cloth_dk, w=1.8)
    c.ellipse([30, 47, 34, 53], cloth_dk, outline=None)
    # tambalan merah kusam di badan gulungan
    c.poly([(56, 48), (74, 54), (71, 68), (54, 62)], (128, 52, 48, 255),
           outline=WOOD_DK, w=1.6)
    for x, y in ((58, 51), (65, 53), (71, 55)):
        c.line([(x, y), (x + 4, y + 1)], CREAM, 1.8)
    return c.finish()


def item_daging():
    c = Canvas()
    c.ellipse([16, 100, 112, 114], (0, 0, 0, 70), outline=None)
    meat, meat_lt, meat_dk = (138, 50, 46, 255), (180, 86, 72, 255), (92, 30, 30, 255)
    fat = (236, 214, 184, 255)
    # potongan daging tebal (steak) miring: lemak krem di tepi, tulang T tengah
    c.poly([(26, 30), (72, 16), (104, 34), (106, 72), (82, 100), (38, 102),
            (16, 76), (16, 46)], fat)
    c.poly([(30, 36), (70, 24), (96, 40), (97, 68), (78, 92), (42, 94),
            (24, 72), (24, 48)], meat)
    c.poly([(32, 40), (64, 30), (84, 42), (70, 62), (40, 64), (28, 54)],
           meat_lt, outline=None)
    c.arc([24, 52, 97, 94], 10, 165, meat_dk, 5)
    # tulang T krem di tengah
    c.line([(60, 42), (60, 78)], BONE, 11)
    c.line([(42, 48), (78, 42)], BONE, 10)
    c.ellipse([52, 72, 68, 86], BONE)
    c.line([(56, 46), (56, 74)], (255, 246, 224, 255), 3.4)
    # marmer lemak
    for pts in ([(34, 70), (46, 66), (52, 74)], [(72, 66), (86, 62), (90, 72)],
                [(36, 50), (46, 44)]):
        c.line(pts, fat, 4.4)
    c.ellipse([80, 80, 92, 90], meat_dk, outline=None)
    return c.finish()


def item_peluru():
    c = Canvas()
    c.ellipse([26, 104, 104, 116], (0, 0, 0, 70), outline=None)
    brass, brass_lt, brass_dk = (176, 132, 62, 255), (232, 190, 108, 255), (116, 84, 36, 255)
    lead, lead_lt = (104, 106, 112, 255), (168, 170, 176, 255)

    def bullet(x, top, hgt):
        # proyektil timah runcing
        c.poly([(x, top + 26), (x + 7, top), (x + 14, top + 26)], lead)
        c.poly([(x + 2, top + 24), (x + 7, top + 3), (x + 9, top + 24)],
               lead_lt, outline=None)
        # selongsong kuningan
        c.rect([x - 1, top + 26, x + 15, top + hgt], brass)
        c.line([(x + 2, top + 30), (x + 2, top + hgt - 6)], brass_lt, 3.4)
        c.line([(x + 12, top + 30), (x + 12, top + hgt - 6)], brass_dk, 3)
        c.rect([x - 2, top + hgt - 7, x + 16, top + hgt], brass_dk)  # rim
        c.line([(x - 1, top + 34), (x + 15, top + 34)], brass_dk, 2)
    bullet(30, 34, 74)
    bullet(57, 20, 88)
    bullet(84, 40, 68)
    return c.finish()


def item_perak():
    c = Canvas()
    c.ellipse([24, 100, 106, 114], (0, 0, 0, 70), outline=None)
    sil, sil_lt, sil_dk = (168, 174, 182, 255), (226, 232, 238, 255), (104, 110, 120, 255)
    # tumpukan koin (elips berlapis)
    for i, y in enumerate((94, 82, 70)):
        c.ellipse([26, y, 86, y + 20], sil if i < 2 else sil_lt)
        c.arc([26, y, 86, y + 20], 15, 165, sil_dk, 3.8)
        c.line([(36, y + 5), (52, y + 3)], sil_lt, 3)
    # koin tegak bersandar kanan: cap diamond + bintang
    c.ellipse([66, 26, 110, 78], sil)
    c.ellipse([71, 31, 105, 73], sil_lt, outline=sil_dk, w=1.8)
    c.line([(88, 38), (98, 52), (88, 66), (78, 52), (88, 38)], sil_dk, 2.6)
    c.ellipse([85, 49, 91, 55], sil_dk, outline=None)
    c.arc([66, 26, 110, 78], 110, 250, (255, 255, 255, 255), 3.4)  # kilau tepi
    # koin kecil depan
    c.ellipse([22, 88, 52, 110], sil)
    c.line([(37, 93), (44, 99), (37, 105), (30, 99), (37, 93)], sil_dk, 2)
    return c.finish()


def item_kunci():
    c = Canvas()
    brass, brass_lt, brass_dk = (172, 128, 60, 255), (236, 196, 112, 255), (110, 80, 34, 255)
    # batang diagonal dari kiri-atas ke kanan-bawah
    c.line([(44, 44), (96, 96)], brass, 13)
    c.line([(41, 41), (93, 93)], brass_lt, 4)
    c.line([(48, 48), (98, 98)], brass_dk, 3.4)
    # cincin kepala (bow) berlapis
    c.ellipse([14, 14, 58, 58], brass)
    c.ellipse([24, 24, 48, 48], (0, 0, 0, 0), outline=INK, w=2.4)
    # lubang cincin transparan: timpa dengan alpha 0 lewat mask di akhir tidak
    # bisa; gambar ulang cincin sebagai dua lingkaran outline tebal
    c.d.ellipse([24 * SS, 24 * SS, 48 * SS, 48 * SS], fill=(0, 0, 0, 0))
    c.arc([14, 14, 58, 58], 100, 260, brass_lt, 4)
    c.ellipse([31, 31, 41, 41], brass_dk, outline=None)  # poros tengah kecil
    # collar
    c.line([(52, 44), (62, 54)], brass_dk, 15)
    c.line([(50, 42), (60, 52)], brass_lt, 4)
    # gigi kunci
    c.poly([(84, 78), (104, 72), (108, 84), (90, 92)], brass)
    c.poly([(94, 90), (110, 88), (110, 102), (98, 104)], brass)
    c.line([(88, 80), (102, 76)], brass_lt, 3)
    return c.finish()


def item_characteristic():
    c = Canvas()
    # halo berdenyut statis: cincin konsentris redup
    for r, a in ((52, 34), (42, 52), (33, 74)):
        c.ellipse([64 - r, 64 - r, 64 + r, 64 + r], (196, 52, 44, a),
                  outline=None)
    for ang in range(0, 360, 45):  # percik cahaya pendek
        x0 = 64 + 40 * math.cos(math.radians(ang))
        y0 = 64 + 40 * math.sin(math.radians(ang))
        x1 = 64 + 50 * math.cos(math.radians(ang))
        y1 = 64 + 50 * math.sin(math.radians(ang))
        c.line([(x0, y0), (x1, y1)], (232, 120, 84, 170), 3)
    # berlian merah berfaset (atas datar, bawah runcing)
    c.poly([(44, 34), (84, 34), (98, 54), (64, 102), (30, 54)],
           (148, 30, 34, 255))
    c.poly([(44, 34), (64, 34), (64, 54), (30, 54)], (196, 54, 50, 255),
           outline=None)
    c.poly([(64, 34), (84, 34), (98, 54), (64, 54)], (168, 40, 42, 255),
           outline=None)
    c.poly([(30, 54), (64, 54), (64, 102)], (176, 44, 46, 255), outline=None)
    c.poly([(64, 54), (98, 54), (64, 102)], (116, 22, 28, 255), outline=None)
    c.line([(44, 34), (52, 54), (64, 102)], (84, 14, 18, 255), 2.2)
    c.line([(84, 34), (76, 54), (64, 102)], (84, 14, 18, 255), 2.2)
    c.line([(30, 54), (98, 54)], (240, 150, 120, 255), 2.6)
    # inti menyala + kilau
    c.ellipse([54, 50, 74, 72], (255, 110, 84, 200), outline=None)
    c.ellipse([59, 55, 69, 66], (255, 196, 160, 255), outline=None)
    c.poly([(46, 38), (56, 38), (50, 50)], (255, 220, 200, 255), outline=None)
    return c.finish()


def item_senapan():
    c = Canvas()
    # senapan diagonal besar memenuhi kanvas: laras kiri-atas, popor kanan-bawah
    c.line([(14, 26), (78, 70)], STEEL_DK, 11)                    # laras
    c.line([(14, 23), (78, 67)], STEEL, 3.4)
    c.rect([6, 16, 20, 30], STEEL_DK)                            # moncong
    c.line([(26, 34), (26, 24)], INK, 4)                         # pisir depan
    c.line([(34, 44), (72, 72)], WOOD_DK, 15)                    # badan kayu
    c.line([(34, 41), (72, 69)], WOOD_LT, 4)
    c.line([(46, 50), (60, 60)], AMBER_DIM, 4.4)                 # gelang laras
    # popor besar
    c.poly([(66, 60), (94, 72), (116, 102), (106, 114), (74, 92), (60, 74)],
           WOOD)
    c.poly([(70, 67), (92, 78), (104, 100), (78, 86)], WOOD_LT, outline=None)
    c.line([(84, 80), (102, 104)], WOOD_DK, 3.6)
    c.line([(76, 74), (90, 94)], WOOD_DK, 2.8)
    c.line([(104, 102), (112, 108)], STEEL_DK, 5)                # plat popor
    # mekanisme + bolt + pelatuk + magazen
    c.ellipse([58, 54, 80, 74], STEEL_DK)
    c.ellipse([63, 58, 73, 68], STEEL, outline=None)
    c.line([(72, 58), (86, 48)], STEEL, 5)
    c.ellipse([82, 41, 94, 53], WOOD_DK)
    c.arc([62, 72, 84, 90], 15, 205, INK, 4)
    c.line([(72, 76), (70, 85)], STEEL, 3.4)
    c.poly([(50, 64), (64, 72), (59, 88), (47, 79)], STEEL_DK)
    return c.finish()


def item_perangkap():
    c = Canvas()
    c.ellipse([14, 102, 112, 116], (0, 0, 0, 70), outline=None)
    steel, steel_lt, steel_dk = STEEL, (220, 226, 234, 255), STEEL_DK
    # rantai ke kanan-bawah
    for i in range(3):
        x, y = 98 + i * 8, 94 + i * 5
        c.ellipse([x, y, x + 14, y + 11], (0, 0, 0, 0), outline=steel_dk, w=3)
    # dua rahang busur besar bergerigi kasar, terbuka menganga
    def jaw(upper):
        pts = []
        for i in range(9):
            x = 18 + i * 11.5
            lift = math.sin(i / 8 * math.pi)
            y = (40 - lift * 20) if upper else (92 + lift * 6)
            pts.append((x, y))
        c.line(pts, steel_dk, 11)
        c.line([(x, y - 3) for x, y in pts], steel_lt, 3.6)
        for i in range(6):  # gigi besar segitiga menghadap tengah
            x = 30 + i * 14
            lift = math.sin((x - 18) / 92 * math.pi)
            if upper:
                y = 40 - lift * 20
                c.poly([(x - 6, y + 4), (x + 6, y + 4), (x, y + 24)],
                       steel, outline=INK, w=1.8)
            else:
                y = 92 + lift * 6
                c.poly([(x - 6, y - 4), (x + 6, y - 4), (x, y - 24)],
                       steel, outline=INK, w=1.8)
    jaw(True)
    jaw(False)
    # engsel samping besar + pegas
    for cx in (18, 110):
        c.ellipse([cx - 11, 54, cx + 11, 80], steel_dk)
        c.ellipse([cx - 5, 61, cx + 5, 73], steel_lt, outline=None)
    c.arc([30, 52, 52, 82], 90, 290, steel_dk, 4.4)
    c.arc([76, 52, 98, 82], 250, 90, steel_dk, 4.4)
    # pelat pemicu kuningan di tengah + noda darah
    c.ellipse([46, 62, 82, 84], (128, 102, 62, 255))
    c.ellipse([52, 66, 76, 80], (176, 140, 84, 255), outline=None)
    c.ellipse([59, 69, 69, 77], BLOOD, outline=None)
    return c.finish()


def item_panji():
    c = Canvas()
    # tiang + finial diamond amber
    c.line([(34, 16), (34, 116)], WOOD_DK, 7)
    c.line([(32, 18), (32, 114)], WOOD_LT, 2.4)
    c.poly([(34, 2), (42, 12), (34, 22), (26, 12)], AMBER, outline=AMBER_DIM)
    c.ellipse([31, 9, 37, 15], AMBER_LT, outline=None)
    c.line([(30, 26), (98, 26)], WOOD_DK, 5)                     # palang atas
    # kain panji merah kusam menjuntai, ujung runcing robek
    cloth, cloth_lt, cloth_dk = (128, 36, 36, 255), (164, 58, 52, 255), (88, 24, 26, 255)
    c.poly([(38, 28), (96, 28), (96, 74), (84, 62), (74, 88), (62, 66),
            (50, 92), (38, 70)], cloth)
    c.poly([(38, 28), (62, 28), (58, 80), (50, 92), (38, 70)], cloth_lt,
           outline=None)
    c.line([(80, 30), (80, 66)], cloth_dk, 4)                    # lipatan
    c.line([(66, 30), (64, 70)], cloth_dk, 3)
    c.line([(38, 28), (96, 28)], AMBER_DIM, 3.4)                 # lis atas
    # lambang diamond amber + gerhana
    c.line([(67, 38), (80, 52), (67, 66), (54, 52), (67, 38)], AMBER, 4)
    c.ellipse([61, 46, 73, 58], AMBER, outline=None)
    c.ellipse([65, 44, 76, 56], cloth, outline=None)
    for x, y in ((44, 60), (88, 44), (56, 76)):                  # lubang/robek
        c.ellipse([x, y, x + 6, y + 5], cloth_dk, outline=None)
    return c.finish()


def item_artefak():
    c = Canvas()
    c.ellipse([30, 104, 100, 116], (0, 0, 0, 70), outline=None)
    stone, stone_lt, stone_dk = (96, 92, 84, 255), (140, 134, 120, 255), (58, 55, 50, 255)
    # patung berhala batu kuno: kepala besar, badan kecil, alas
    c.poly([(44, 78), (84, 78), (90, 106), (38, 106)], stone)    # badan/alas
    c.line([(44, 92), (86, 92)], stone_dk, 3)
    c.poly([(52, 84), (76, 84), (72, 100), (56, 100)], stone_dk, outline=None)
    c.ellipse([34, 14, 94, 80], stone)                           # kepala
    c.ellipse([40, 18, 76, 58], stone_lt, outline=None)
    # mahkota/ukiran dahi
    for x in (46, 58, 70):
        c.poly([(x, 22), (x + 6, 8), (x + 12, 22)], stone_dk)
    c.line([(40, 30), (88, 30)], AMBER_DIM, 3.4)
    # mata amber menyala + alis berat
    c.line([(42, 40), (58, 44)], INK, 5)
    c.line([(86, 40), (70, 44)], INK, 5)
    c.ellipse([46, 44, 57, 53], AMBER, outline=INK, w=1.8)
    c.ellipse([71, 44, 82, 53], AMBER, outline=INK, w=1.8)
    c.ellipse([49, 46, 53, 50], AMBER_LT, outline=None)
    c.ellipse([74, 46, 78, 50], AMBER_LT, outline=None)
    # hidung + mulut bergerigi
    c.poly([(64, 50), (58, 64), (70, 64)], stone_dk, outline=None)
    c.rect([48, 68, 80, 78], INK, outline=None)
    for x in (52, 60, 68):
        c.poly([(x, 68), (x + 6, 68), (x + 3, 75)], BONE, outline=None)
    # retak + lumut
    c.line([(84, 34), (78, 48), (84, 60)], stone_dk, 2.4)
    c.ellipse([38, 62, 50, 70], MOSS, outline=None)
    c.ellipse([78, 96, 90, 103], MOSS, outline=None)
    # permata merah di dada alas
    c.poly([(64, 88), (70, 95), (64, 102), (58, 95)], BLOOD_LT,
           outline=INK, w=1.6)
    return c.finish()


ITEMS = {"item_roti": item_roti, "item_penenang": item_penenang,
         "item_kain": item_kain, "item_minyak": item_minyak,
         "item_daging": item_daging, "item_peluru": item_peluru,
         "item_perak": item_perak, "item_kunci": item_kunci,
         "item_characteristic": item_characteristic,
         "item_senapan": item_senapan, "item_perangkap": item_perangkap,
         "item_panji": item_panji, "item_artefak": item_artefak}


def contact_sheet(names, path="/tmp/v13-art-contact.png"):
    cols, cw, ch = 6, 240, 300
    rows = math.ceil(len(names) / cols)
    sheet = Image.new("RGB", (cols * cw, rows * ch), (36, 34, 32))
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(names):
        im = load(n)
        t = im.copy()
        t.thumbnail((cw - 16, ch - 38), Image.NEAREST)
        x, y = (i % cols) * cw, (i // cols) * ch
        sheet.paste(t, (x + (cw - t.width) // 2, y + 30), t)
        d.text((x + 8, y + 7), f"{n} {im.width}x{im.height}",
               fill=(240, 220, 180))
    sheet.save(path)
    print("contact", path, sheet.size)


def main():
    before = {n: load(n).size for n in CHARACTERS}
    remodeled = {}
    for name in CHARACTERS:
        im = clean_base(load(name))
        im = directional_grade(im, strength=1.0,
                               rim_px=2 if im.height >= 200 else 1,
                               texture=3.0 if im.height >= 200 else 1.8)
        im = accents(name, im)
        if name == "hero_portrait":
            im = hero_portrait_bg(im)
        assert im.size == before[name], (name, im.size, before[name])
        remodeled[name] = im
        save(name, im)
    for name, src in PORTRAITS.items():
        im = make_portrait(name, src, remodeled)
        assert im.size == (288, 360), (name, im.size)
        save(name, im)
    for name, fn in ITEMS.items():
        im = fn()
        assert im.size == (128, 128), (name, im.size)
        save(name, im)
    contact_sheet(CHARACTERS + list(PORTRAITS) + list(ITEMS))


if __name__ == "__main__":
    main()
