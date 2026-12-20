#!/usr/bin/env python3
"""Rapikan sprite terlemah + simpan proyek .piskel yang bisa dibuka di Piskel.

Edit pixel deterministik (palet gelap Tudor dipertahankan):
- hero/guard/sipir/boss: rim light amber sisi kiri + bayangan diperdalam.
- cultist: gumpalan api terang di tangan diganti lilin kecil (api hanya
  Pyromaniac Seq.7 — pemuja biasa tidak membawa api bebas).
- chains: dicerahkan + outline agar terbaca di gelap.
- bones: diturunkan nadanya, retak, tidak imut.
- bed: isi kanvas diperbesar + selimut bergaris darah kusam.
- torch: bara pixel tambahan.
PNG hasil ditulis ke assets/art/, proyek Piskel ke assets/piskel/.
"""
import base64
import io
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "assets" / "art"
PISKEL = ROOT / "assets" / "piskel"


def load(name):
    return Image.open(ART / f"{name}.png").convert("RGBA")


def save(name, im):
    im.save(ART / f"{name}.png")
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    layer = {"name": "Layer 1", "opacity": 1, "frameCount": 1,
             "chunks": [{"layout": [[0]], "base64PNG":
                         "data:image/png;base64," +
                         base64.b64encode(buf.getvalue()).decode()}]}
    proj = {"modelVersion": 2,
            "piskel": {"name": name, "description": "Penjara Tudor v11",
                       "fps": 12, "height": im.height, "width": im.width,
                       "layers": [json.dumps(layer)], "hiddenFrames": []}}
    PISKEL.mkdir(parents=True, exist_ok=True)
    (PISKEL / f"{name}.piskel").write_text(json.dumps(proj))
    print("refined", name, im.size)


def rim_light(im, color=(216, 164, 92), strength=0.55):
    px = im.load()
    w, h = im.size
    out = im.copy()
    op = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 40:
                continue
            left_open = x == 0 or px[x - 1, y][3] < 40
            top_open = y == 0 or px[x, y - 1][3] < 40
            if left_open or top_open:
                s = strength if left_open else strength * 0.5
                op[x, y] = (int(r + (color[0] - r) * s),
                            int(g + (color[1] - g) * s),
                            int(b + (color[2] - b) * s), a)
            elif x > w * 0.72:  # sisi kanan diperdalam
                op[x, y] = (int(r * 0.82), int(g * 0.82), int(b * 0.85), a)
    return out


def brighten_outline(im, factor=1.7, outline=(18, 16, 14, 255)):
    px = im.load()
    w, h = im.size
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    op = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a >= 40:
                op[x, y] = (min(255, int(r * factor)),
                            min(255, int(g * factor)),
                            min(255, int(b * factor)), a)
            elif any(0 <= x + dx < w and 0 <= y + dy < h
                     and px[x + dx, y + dy][3] >= 40
                     for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                op[x, y] = outline
    return out


def cultist_candle(im):
    """Api bebas -> lilin: piksel kuning/oranye terang jadi amber kecil,
    tepi gumpalan dihapus agar terbaca lilin di tangan, bukan sihir api."""
    px = im.load()
    w, h = im.size
    out = im.copy()
    op = out.load()
    flame = [(x, y) for y in range(h) for x in range(w)
             if px[x, y][3] >= 40 and px[x, y][0] > 200
             and px[x, y][1] > 120 and px[x, y][2] < 110]
    if not flame:
        return out
    xs = [p[0] for p in flame]
    ys = [p[1] for p in flame]
    cx, cy = sum(xs) // len(xs), sum(ys) // len(ys)
    for x, y in flame:
        d = max(abs(x - cx), abs(y - cy))
        if d <= 2:
            op[x, y] = (255, 214, 140, 255)
        elif d <= 4:
            op[x, y] = (216, 140, 60, 255)
        else:
            op[x, y] = (0, 0, 0, 0)
    # badan lilin krem di bawah nyala
    for y in range(cy + 5, min(h, cy + 16)):
        for x in range(cx - 2, cx + 3):
            if 0 <= x < w:
                op[x, y] = (214, 202, 172, 255) if x < cx + 2 else (150, 138, 112, 255)
    return out


def bones_tone(im):
    px = im.load()
    out = im.copy()
    op = out.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a >= 40:
                grey = int((r + g + b) / 3)
                op[x, y] = (int((r * 0.55 + grey * 0.45) * 0.78),
                            int((g * 0.55 + grey * 0.45) * 0.76),
                            int((b * 0.55 + grey * 0.45) * 0.72), a)
    # retak gelap di tengkorak
    for x, y in [(44, 26), (45, 30), (44, 34), (46, 38), (52, 30), (53, 34)]:
        if x < im.width and y < im.height and op[x, y][3] >= 40:
            op[x, y] = (40, 36, 30, 255)
    return out


def bed_fill(im):
    bbox = im.getbbox()
    crop = im.crop(bbox)
    scale = min(92 / crop.width, 84 / crop.height)
    nw, nh = max(1, int(crop.width * scale)), max(1, int(crop.height * scale))
    big = crop.resize((nw, nh), Image.NEAREST)
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.alpha_composite(big, ((im.width - nw) // 2, im.height - nh - 4))
    px = out.load()
    # garis selimut darah kusam
    y0 = im.height - nh // 2
    for x in range(8, im.width - 8):
        for y in range(y0, y0 + 4):
            if px[x, y][3] >= 40:
                px[x, y] = (110, 44, 42, 255)
    return out


def torch_embers(im):
    out = im.copy()
    px = out.load()
    for x, y, c in [(30, 18, (255, 190, 90, 255)), (64, 12, (216, 140, 60, 255)),
                    (58, 26, (255, 214, 140, 255)), (36, 8, (180, 90, 40, 255)),
                    (70, 34, (216, 140, 60, 200))]:
        if x < im.width and y < im.height:
            px[x, y] = c
            if x + 1 < im.width:
                px[x + 1, y] = c
    return out


def main():
    for name in ["hero_explore", "guard_explore", "sipir_explore"]:
        save(name, rim_light(load(name)))
    save("boss_battle", rim_light(load("boss_battle"), strength=0.4))
    save("cultist_explore", cultist_candle(load("cultist_explore")))
    save("chains", brighten_outline(load("chains")))
    save("bones", bones_tone(load("bones")))
    save("bed", bed_fill(load("bed")))
    save("torch", torch_embers(load("torch")))


if __name__ == "__main__":
    main()
