#!/usr/bin/env python3
"""v157: pasang visual Gemini Klein ke Penjara Tudor.
Keying hijau, potong komponen/frame, sejajarkan kaki/skala, susun ke
format sheet game (kombo 52x80x112, explore 6x7, battle 6x5,
musuh v145 30x96x128 + mask limb dari siluet), tileset, ikon, UI,
portrait tarot. Hero sheet + tarot Bram/Garam belum ada: lama dipertahankan.
"""
import os, json, hashlib
import numpy as np
from PIL import Image, ImageEnhance, ImageDraw
from scipy import ndimage

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
MASK = os.path.join(REPO, "assets/mask")
QC = os.path.join(REPO, "qc/v157-after")
SRC = os.path.expanduser("~/workspace/user/media_library/image")
os.makedirs(QC, exist_ok=True)
FILES = {
 "garam": "1797909331295.jpg", "sela": "1797909331548.jpg",
 "bram": "1797909326046.jpg", "tiles": "1797909325842.jpg",
 "foe": "1797909321564.jpg", "icons": "1797909317573.jpg",
 "tarot_hero": "1797909317914.jpg", "tarot_sela": "1797909301789.jpg",
 "ui": "1797909305164.jpg",
 "hero": "1797910075674.jpg", "tarot_bram": "1797910082530.jpg",
 "tarot_garam": "1797910086836.jpg", "boss": "1797910090974.jpg",
 "vfx": "1797910114947.jpg",
}
report = {"files": {}, "installed": [], "missing": []}

def load(name):
    p = os.path.join(SRC, FILES[name])
    report["files"][name] = hashlib.md5(open(p, "rb").read()).hexdigest()
    return Image.open(p).convert("RGB")

def keyed(img):
    a = np.array(img).astype(np.int16)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    dom = g - np.maximum(r, b)
    alpha = np.clip(255 - (dom - 25) * 6, 0, 255)
    alpha[g < 90] = 255
    out = np.dstack([r, np.minimum(g, np.maximum(r, b) + 24), b, alpha]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")

def components(img, min_area=3000):
    a = np.array(img)[:, :, 3] > 40
    lab, n = ndimage.label(a)
    comps = []
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        area = int((lab[s] == i).sum())
        if area >= min_area:
            comps.append([s[1].start, s[0].start, s[1].stop, s[0].stop, area])
    # cluster rows by y0
    comps.sort(key=lambda c: (c[1], c[0]))
    rows = []
    for c in comps:
        placed = False
        for row in rows:
            if abs(c[1] - row[0][1]) < 190:
                row.append(c); placed = True; break
        if not placed:
            rows.append([c])
    out = []
    for row in rows:
        row.sort(key=lambda c: c[0])
        # merge small detached (blood/hand) into nearest main in row
        mains = [c for c in row if c[4] > 9000]
        smalls = [c for c in row if c[4] <= 9000]
        for s in smalls:
            if mains:
                m = min(mains, key=lambda m: abs((m[0]+m[2])/2 - (s[0]+s[2])/2))
                m[0] = min(m[0], s[0]); m[1] = min(m[1], s[1])
                m[2] = max(m[2], s[2]); m[3] = max(m[3], s[3])
        if mains:
            out.append([img.crop(tuple(c[:4])) for c in mains])
    return out

def trim(im):
    bbox = im.getchannel("A").getbbox()
    return im.crop(bbox) if bbox else im

def fit(im, w, h, bottom=2, scale_h=0.97):
    im = trim(im)
    s = min(w * 0.98 / im.width, h * scale_h / im.height)
    nw, nh = max(1, round(im.width * s)), max(1, round(im.height * s))
    im = im.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    canvas.alpha_composite(im, ((w - nw) // 2, h - bottom - nh))
    return canvas

def shift(im, dx=0, dy=0):
    c = Image.new("RGBA", im.size, (0, 0, 0, 0))
    c.alpha_composite(im, (dx, dy)); return c

def tint(im, rgb, amt=0.35):
    arr = np.array(im).astype(float)
    for i in range(3):
        arr[:, :, i] = arr[:, :, i] * (1 - amt) + rgb[i] * amt
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")

def save(im, name):
    if im.width * im.height > 60000:  # kuantisasi palet: PCK web ramping
        im = im.quantize(colors=255, method=Image.FASTOCTREE).convert("RGBA")
    im.save(os.path.join(ART, name + ".png"), optimize=True)
    report["installed"].append(name)

def pick(row, idxs):
    return [row[min(i, len(row) - 1)] for i in idxs]

def party_sheets(name, rows):
    # rows: 0 arah/idle, 1 walk samping, 2 luka, 3 buntung, 4 serang
    arah, walk, luka, buntung, serang = rows
    front = arah[0]; side = walk[0]
    back = arah[4] if len(arah) > 4 else arah[-1]
    if name == "bram":
        front, side, back = arah[0], arah[2], arah[3]
    walk12 = (walk * 2)[:12] if len(walk) >= 6 else (walk * 4)[:12]
    frames = [front] + walk12 + [luka[0], buntung[3] if len(buntung) > 3 else buntung[0]]
    frames += pick(arah, [6, 7, 8, 9, 6, 7, 8, 9]) if len(arah) > 6 else [front] * 8
    frames += [back] + ([back, arah[5] if len(arah) > 5 else back] * 4)
    frames += [serang[1] if len(serang) > 1 else serang[0],
               serang[2] if len(serang) > 2 else serang[0],
               luka[1] if len(luka) > 1 else luka[0],
               buntung[-1]]
    frames += pick(walk, [0, 2, 4, 6])          # 36-39 idle samping
    frames += [serang[0], luka[0], luka[2] if len(luka) > 2 else luka[0],
               buntung[-2], buntung[-1],
               serang[3] if len(serang) > 3 else serang[-1],
               serang[1] if len(serang) > 1 else serang[0],
               luka[0]]                          # 40-47
    frames += pick(serang, [0, 0, 1, 1])         # 48-51 stance
    assert len(frames) == 52, (name, len(frames))
    sheet = Image.new("RGBA", (52 * 80, 112), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        sheet.alpha_composite(fit(f, 80, 112), (i * 80, 0))
    save(sheet, name + "_kombo_sheet")
    # explore 6x7 frame 144x192
    erows = [pick(arah, [0, 1, 6, 7, 8, 9]) if len(arah) > 6 else [front] * 6,
             pick(arah, [6, 7, 8, 9, 0, 1]) if len(arah) > 6 else [front] * 6,
             [back] * 6, pick(walk, [0, 1, 2, 3, 4, 5]),
             pick(serang, [0, 1, 2, 3, 4, 5]), pick(luka, [0, 1, 2, 0, 1, 2]),
             pick(buntung, [5, 6, 7, 8, 9, 9])]
    es = Image.new("RGBA", (864, 1344), (0, 0, 0, 0))
    for r, row in enumerate(erows):
        for c, f in enumerate(row):
            es.alpha_composite(fit(f, 144, 192), (c * 144, r * 192))
    save(es, name + "_explore_sheet")
    # battle 6x5 frame 240x320 (sela; bram/garam tidak punya battle sheet lama,
    # tetap dibuat agar party battle bisa memakai bila dibutuhkan)
    brows = [pick(serang, [0, 0, 1, 1, 0, 0]), pick(serang, [1, 2, 3, 4, 5, 6]),
             pick(serang, [6, 7, 8, 9, 8, 9]), pick(luka, [0, 1, 2, 3, 4, 5]),
             pick(buntung, [5, 6, 7, 8, 9, 9])]
    bs = Image.new("RGBA", (1440, 1600), (0, 0, 0, 0))
    for r, row in enumerate(brows):
        for c, f in enumerate(row):
            bs.alpha_composite(fit(f, 240, 320), (c * 240, r * 320))
    save(bs, name + "_battle_sheet")
    return sheet

# --- party ---
party = {}
for name in ["garam", "sela", "bram"]:
    rows = components(keyed(load(name)))
    print(name, [len(r) for r in rows])
    party[name] = party_sheets(name, rows)
# sela wraith dari sheet Sela dipucat
rows = components(keyed(load("sela")))
wraith_rows = [[tint(f, (190, 200, 185), 0.45) for f in r] for r in rows]
party_sheets("sela_wraith", wraith_rows)

# --- musuh ---
foe_rows = components(keyed(load("foe")))
print("foe", [len(r) for r in foe_rows])
# baris: guard, cultist, dog, wraith, guard_elite, boss, snake(cultist_elite)
FOE_MAP = ["guard", "cultist", "dog", "wraith", "guard_elite", "boss", "cultist_elite"]
# anchor limb (fraksi frame 96x128, x dari tengah, y dari kaki) selaras _limb_defs
ANCH = {
 "guard": [(0.01,-0.82),(0,-0.46),(-0.25,-0.53),(0.26,-0.539),(-0.05,-0.09),(0.25,-0.133),(-0.24,-0.27)],
 "cultist": [(0.05,-0.81),(0,-0.44),(-0.21,-0.52),(0.21,-0.52),(-0.16,-0.14),(0.17,-0.148),(0.25,-0.35)],
 "boss": [(0,-0.80),(0,-0.45),(-0.20,-0.50),(0.26,-0.539),(-0.25,-0.13),(0.22,-0.13),(0.06,-0.82)],
 "wraith": [(0,-0.81),(0,-0.44),(-0.20,-0.54),(0.21,-0.50),(-0.10,-0.15),(0.04,-0.15),(-0.27,-0.49),(0.30,-0.555)],
 "dog": [(0.30,-0.36),(0.22,-0.28),(-0.06,-0.32),(0.073,-0.094),(0.30,-0.10),(-0.323,-0.078),(-0.12,-0.09),(-0.35,-0.25)],
 "guard_elite": [(-0.02,-0.68),(-0.05,-0.42),(-0.30,-0.45),(0.30,-0.45),(-0.28,-0.10),(0.02,-0.10),(-0.35,-0.25)],
 "cultist_elite": [(0.10,-0.60),(0,-0.35),(-0.25,-0.35),(0.18,-0.35),(-0.18,-0.12),(0.18,-0.12),(0.32,-0.28)],
}
ANCH["dog_elite"] = ANCH["dog"]

def foe_sheet(kind, frames7, tint_rgb=None):
    idle, walk, wind, contact, hurt, kneel, death = frames7
    if tint_rgb:
        idle, walk, wind, contact, hurt, kneel, death = [tint(f, tint_rgb, 0.3) for f in frames7]
    seq = [idle, walk, idle, walk, idle, walk, contact, walk, idle, idle,
           idle, walk, idle, walk, idle, walk, contact, walk, idle, wind,
           wind, contact, contact, idle, hurt, hurt, kneel, death, idle, death]
    assert len(seq) == 30
    sheet = Image.new("RGBA", (2880, 128), (0, 0, 0, 0))
    fitted = []
    for i, f in enumerate(seq):
        fr = fit(f, 96, 128)
        if i in (1, 3, 5, 7, 11, 13, 15, 17):
            fr = shift(fr, 0, -2 if i % 4 == 1 else 0)
        fitted.append(fr)
        sheet.alpha_composite(fr, (i * 96, 0))
    save(sheet, kind + "_v145_sheet")
    # explore/battle sheet format lama
    es = Image.new("RGBA", (864, 1344), (0, 0, 0, 0))
    erows = [[idle]*6, [walk, idle, walk, contact, walk, idle], [idle]*6,
             [walk, contact, walk, idle, walk, contact],
             [wind, contact, contact, idle, wind, contact],
             [hurt, hurt, kneel, hurt, hurt, kneel],
             [kneel, death, death, death, death, death]]
    for r, row in enumerate(erows):
        for c, f in enumerate(row):
            es.alpha_composite(fit(f, 144, 192), (c * 144, r * 192))
    save(es, kind + "_explore_sheet")
    bs = Image.new("RGBA", (1440, 1600), (0, 0, 0, 0))
    brows = [[idle]*6, [wind, contact, contact, idle, wind, contact],
             [wind, wind, contact, contact, hurt, idle],
             [hurt, hurt, kneel, hurt, hurt, kneel],
             [kneel, death, death, death, death, death]]
    for r, row in enumerate(brows):
        for c, f in enumerate(row):
            bs.alpha_composite(fit(f, 240, 320), (c * 240, r * 320))
    save(bs, kind + "_battle_sheet")
    # mask limb: partisi siluet alpha ke anchor terdekat (highlight persis bentuk)
    anchors = ANCH[kind]
    pts = np.array([[48 + ax * 96, 128 + ay * 128] for ax, ay in anchors], float)
    mask = Image.new("RGBA", (2880, 128), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:128, 0:96]
    for i, fr in enumerate(fitted):
        # frame mati/berlutut: anchor ikut turun ke badan terkapar
        drop = 0.30 if i in (26, 27, 29) else (0.62 if i in (24, 25) else 1.0)
        pts_i = np.array([[p[0], 128 + (p[1] - 128) * drop] for p in pts])
        dist = np.stack([(xx - p[0])**2 + ((yy - p[1]) * 1.25)**2 for p in pts_i])
        nearest = np.argmin(dist, axis=0)
        alpha = np.array(fr)[:, :, 3] > 40
        m = np.zeros((128, 96, 4), np.uint8)
        idx = nearest + 1
        m[:, :, 0] = np.where(alpha, idx * 24, 0)
        m[:, :, 3] = np.array(fr)[:, :, 3]  # alpha mask == alpha sheet persis
        mask.alpha_composite(Image.fromarray(m, "RGBA"), (i * 96, 0))
    mask.save(os.path.join(MASK, kind + "_battle_mask.png"))
    report["installed"].append(kind + "_battle_mask")
    return sheet

foe_sheets = {}
for kind, row in zip(FOE_MAP, foe_rows):
    foe_sheets[kind] = foe_sheet(kind, pick(row, [0, 1, 2, 3, 4, 5, 6]))
foe_sheets["dog_elite"] = foe_sheet("dog_elite", pick(foe_rows[2], [0,1,2,3,4,5,6]), (120, 30, 30))

# --- tileset / environment ---
tiles = keyed(load("tiles"))
tcomps = components(tiles, 2500)
flat = [f for row in tcomps for f in row]
print("tiles comps", [len(r) for r in tcomps])
# crop manual dari koordinat komponen terukur
def crop_rel(img, box):
    return img.crop(box)
wall = load("tiles").crop((0, 0, 332, 334)).resize((256, 256), Image.LANCZOS).convert("RGBA")
save(wall, "wall_stone")
floor = load("tiles").crop((337, 0, 669, 334)).resize((256, 256), Image.LANCZOS).convert("RGBA")
floor = tint(ImageEnhance.Brightness(floor).enhance(0.85), (86, 104, 58), 0.45)
save(floor, "floor_stone")
# prop dari komponen: cari berdasarkan posisi kasar
def comp_at(rows, r, c):
    return rows[r][c]
# baris komponen tiles: 0 tembok/pintu, 1 pintu/rantai, 2 peti/tong/altar/kandang,
# 3 obor/lentera/panji/kerangka, 4 darah/tulang/grate (urutan x)
try:
    save(fit(comp_at(tcomps, 2, 2), 96, 96), "barrel")
    save(fit(comp_at(tcomps, 2, 0), 96, 96), "crate")
    save(fit(comp_at(tcomps, 2, 5), 96, 96), "altar")
    save(fit(comp_at(tcomps, 3, 0), 96, 96), "torch")
    save(fit(comp_at(tcomps, 1, 7), 96, 96), "chains")
    save(fit(comp_at(tcomps, 4, 3), 96, 96), "bones")
except Exception as e:
    print("tiles prop fallback", e)
# panji item dari banner tiles
try:
    save(fit(comp_at(tcomps, 3, 6), 128, 128), "item_panji")
except Exception:
    pass

# --- ikon 6x7 ---
icons = load("icons")
iw, ih = icons.width // 6, icons.height // 7
def icon(c, r):
    return icons.crop((c * iw + 8, r * ih + 8, (c + 1) * iw - 8, (r + 1) * ih - 8)).resize((128, 128), Image.LANCZOS).convert("RGBA")
ICON_MAP = {
 "item_pisau": (0, 0), "item_senapan": (2, 0), "item_besi": (5, 0),
 "item_penenang": (1, 1), "item_minyak": (3, 1), "item_dokumen": (4, 1),
 "item_characteristic": (0, 2), "item_artefak": (1, 2), "item_peluru": (4, 2),
 "item_kunci": (5, 2), "item_perangkap": (0, 3), "item_perak": (2, 3),
 "item_jebakan_besi": (0, 5), "item_garam": (5, 6), "item_kain": (3, 6),
 "item_daging": (0, 2), "item_daun": (2, 1), "item_lilin": (3, 1),
 "item_abu": (4, 6), "item_jamur": (2, 1), "item_roti": (5, 1),
}
for name, (c, r) in ICON_MAP.items():
    save(icon(c, r), name)
# ikon skill Gemini sebagai tekstur baru (dipakai chip skill v157)
SKILL_ICONS = {"gemini_gagak": (0, 4), "gemini_tombak": (1, 4), "gemini_ular": (2, 4),
               "gemini_ledakan": (3, 4), "gemini_rantai": (0, 5), "gemini_topeng": (5, 5),
               "gemini_pistol": (4, 5), "gemini_mata": (2, 2)}
for name, (c, r) in SKILL_ICONS.items():
    save(icon(c, r), name)

# --- UI ---
ui = keyed(load("ui"))
ucomps = components(ui, 2500)
print("ui comps", [len(r) for r in ucomps])
# komponen: baris0 gear, lentera, bar merah, bar hijau, rantai
# baris1 inventory, panel, panel, hotbar ; baris2 party panels
ui_names = [(0, 0, "ui_gear_eye"), (0, 1, "ui_lantern"), (0, 2, "ui_bar_red"),
            (0, 3, "ui_bar_green"), (0, 4, "ui_chain"), (1, 0, "ui_inventory"),
            (1, 1, "ui_panel"), (1, 3, "ui_hotbar")]
for r, c, name in ui_names:
    try:
        save(trim(ucomps[r][c]), name)
    except Exception as e:
        print("ui skip", name, e)
# wajah party dari panel bawah (crop kiri panel)
ui_raw = load("ui")
for i, name in enumerate(["hero", "sela", "bram", "garam"]):
    x0 = [47, 704, 1360, 2016][i]
    face = ui_raw.crop((x0 + 30, 1140, x0 + 300, 1470)).resize((216, 264), Image.LANCZOS).convert("RGBA")
    save(face, name + "_face_gemini")

# --- portrait tarot Hero/Sela (+varian ekspresi tint/crop) ---
for name, key in [("hero", "tarot_hero"), ("sela", "tarot_sela")]:
    im = load(key)
    # crop tengah rasio 288:360
    tw = int(im.height * 288 / 360)
    x0 = (im.width - tw) // 2
    port = im.crop((x0, 0, x0 + tw, im.height)).resize((288, 360), Image.LANCZOS).convert("RGBA")
    save(port, name + "_portrait")
    save(tint(ImageEnhance.Contrast(port).enhance(1.12), (255, 190, 150), 0.12), name + "_portrait_waspada")
    save(tint(ImageEnhance.Brightness(port).enhance(0.78), (150, 160, 190), 0.18), name + "_portrait_lelah")
    save(port, name + "_tarot_gemini")
# portrait musuh dari frame idle Gemini (crop kepala-badan)
for kind, row in zip(FOE_MAP, foe_rows):
    f = fit(row[0], 288, 360)
    save(f, kind + "_portrait")
    save(tint(f, (255, 170, 140), 0.15), kind + "_portrait_waspada")
    save(tint(ImageEnhance.Brightness(f).enhance(0.8), (150, 160, 190), 0.15), kind + "_portrait_lelah")
# portrait party Bram/Garam dari sheet (tarot belum ada)
for name in ["bram", "garam"]:
    rows = components(keyed(load(name)))
    f = fit(rows[0][0], 288, 360)
    save(f, name + "_portrait")
    save(tint(f, (255, 170, 140), 0.15), name + "_portrait_waspada")
    save(tint(ImageEnhance.Brightness(f).enhance(0.8), (150, 160, 190), 0.15), name + "_portrait_lelah")


# --- pelengkap: Hero sheet, boss top-hat, tarot Bram/Garam, VFX ---
hero_rows = components(keyed(load("hero")))
print("hero", [len(r) for r in hero_rows])
party["hero"] = party_sheets("hero", hero_rows[:5])
boss_rows = components(keyed(load("boss")))
print("boss", [len(r) for r in boss_rows])
# baris boss: idle, serang, luka, buntung/death
b_idle, b_atk, b_hurt, b_death = boss_rows
foe_sheets["boss"] = foe_sheet("boss", [b_idle[0], b_atk[3], b_atk[0], b_atk[1], b_hurt[0], b_death[0], b_death[-1]])
save(fit(b_idle[0], 288, 360), "boss_portrait")
for name, key in [("bram", "tarot_bram"), ("garam", "tarot_garam")]:
    im = load(key)
    tw = int(im.height * 288 / 360); x0 = (im.width - tw) // 2
    port = im.crop((x0, 0, x0 + tw, im.height)).resize((288, 360), Image.LANCZOS).convert("RGBA")
    save(port, name + "_portrait"); save(port, name + "_tarot_gemini")
    save(tint(ImageEnhance.Contrast(port).enhance(1.12), (255, 190, 150), 0.12), name + "_portrait_waspada")
    save(tint(ImageEnhance.Brightness(port).enhance(0.78), (150, 160, 190), 0.18), name + "_portrait_lelah")
vfx_rows = components(keyed(load("vfx")), 1200)
print("vfx", [len(r) for r in vfx_rows])
VFX_NAMES = ["vfx_gagak", "vfx_tombak", "vfx_ular", "vfx_rantai", "vfx_darah"]
for name, row in zip(VFX_NAMES, [vfx_rows[0], vfx_rows[1] + vfx_rows[2], vfx_rows[3], vfx_rows[4], vfx_rows[5]]):
    frames = row[:8]
    sheet = Image.new("RGBA", (len(frames) * 160, 120), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        fr = trim(f)
        sc = min(156 / fr.width, 116 / fr.height)
        fr = fr.resize((max(1, round(fr.width * sc)), max(1, round(fr.height * sc))), Image.LANCZOS)
        sheet.alpha_composite(fr, (i * 160 + (160 - fr.width) // 2, (120 - fr.height) // 2))
    save(sheet, name)

# --- QC contact sheet + GIF walk ---
contact = Image.new("RGBA", (1280, 720), (12, 14, 10, 255))
for i, name in enumerate(["sela", "bram", "garam"]):
    sh = party[name]
    for j in range(6):
        fr = sh.crop(((1 + j * 2) * 80, 0, (2 + j * 2) * 80, 112)).resize((160, 224), Image.NEAREST)
        contact.alpha_composite(fr, (40 + j * 170, 20 + i * 235))
contact.convert("RGB").save(os.path.join(QC, "gemini-party-contact.png"))
frames = []
for j in range(12):
    fr = Image.new("RGBA", (480, 224), (12, 14, 10, 255))
    for i, name in enumerate(["sela", "bram", "garam"]):
        f = party[name].crop(((1 + j) * 80, 0, (2 + j) * 80, 112)).resize((160, 224), Image.NEAREST)
        fr.alpha_composite(f, (i * 160, 0))
    frames.append(fr.convert("RGB"))
frames[0].save(os.path.join(QC, "gemini-walk.gif"), save_all=True, append_images=frames[1:], duration=110, loop=0)
foe_contact = Image.new("RGBA", (1280, 560), (12, 14, 10, 255))
for i, kind in enumerate(FOE_MAP):
    sh = foe_sheets[kind]
    for j, fi in enumerate([18, 21, 24, 27]):
        fr = sh.crop((fi * 96, 0, (fi + 1) * 96, 128)).resize((144, 192), Image.NEAREST)
        foe_contact.alpha_composite(fr, (20 + j * 160 + (i % 2) * 640, 10 + (i // 2) * 200))
foe_contact.convert("RGB").save(os.path.join(QC, "gemini-foe-contact.png"))
json.dump(report, open(os.path.join(QC, "qa-v157.json"), "w"), indent=1)
print("installed", len(report["installed"]))
