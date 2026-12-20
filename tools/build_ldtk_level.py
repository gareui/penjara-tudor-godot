#!/usr/bin/env python3
"""Bangun level LDtk 1.5.3 Penjara Tudor dari MAP di scripts/main.gd.

Hasil: assets/level/penjara_tudor.ldtk — bisa dibuka/diedit di LDtk
(tools gamedev lokal), dan dibaca langsung oleh game saat runtime:
layer IntGrid "Collisions" (1=tembok) untuk verifikasi denah, layer
IntGrid "Decor" untuk dekor autotile lantai/tembok, layer Entities
untuk penanda spawn/props. Denah gameplay tetap MAP di main.gd agar
kaki/vision/evidence loop tidak berubah; LDtk memperkaya visualnya.
"""
import json
import re
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GRID = 80

# Nilai IntGrid Decor (dibaca game di _load_ldtk / _draw_floor_decor).
DECOR = {
    1: "retak_lantai", 2: "lumut_lantai", 3: "puing", 4: "noda",
    5: "genangan", 6: "goresan", 7: "lumut_tembok", 8: "retak_tembok",
    9: "rantai_tembok", 10: "panji_tembok",
}
ENTITY_CHARS = {
    "S": "Spawn", "G": "Penjaga", "C": "Pemuja", "B": "KepalaPenjara",
    "K": "Kunci", "F": "Roti", "D": "Kasur", "P": "Tahanan",
    "T": "Obor", "a": "Altar", "X": "GerbangKeluar", "U": "PanjiHangus",
    "r": "Portal", "b": "Tong", "c": "Peti", "o": "Tulang", "A": "Artefak",
    "M": "MejaSita", "L": "LemariArsip", "J": "JendelaJeruji", "+": "Pintu",
}


def read_map():
    src = (ROOT / "scripts" / "main.gd").read_text()
    block = re.search(r"const MAP := \[(.*?)\n\]", src, re.S).group(1)
    return re.findall(r'"([^"]+)"', block)


def hash2(c, r):
    return (c * 73856093) ^ (r * 19349663) ^ ((c + r * 31) * 83492791)


def build():
    rows = read_map()
    h, w = len(rows), len(rows[0])
    assert all(len(r) == w for r in rows)

    def tile(c, r):
        return rows[r][c] if 0 <= r < h and 0 <= c < w else "#"

    collisions, decor, entities = [], [], []
    for r in range(h):
        for c in range(w):
            ch = rows[r][c]
            collisions.append(1 if ch == "#" else 0)
            hv = hash2(c, r) % 100
            d = 0
            if ch == "#":
                faces_floor = any(tile(c + dx, r + dy) != "#"
                                  for dx, dy in ((0, 1), (1, 0), (-1, 0)))
                if faces_floor:
                    if hv < 7:
                        d = 7
                    elif hv < 13:
                        d = 8
                    elif hv < 16:
                        d = 9
                    elif hv < 18 and tile(c, r + 1) != "#":
                        d = 10
            elif ch == ".":
                if hv < 9:
                    d = 1
                elif hv < 16:
                    d = 2
                elif hv < 21:
                    d = 3
                elif hv < 26:
                    d = 4
                elif hv < 29:
                    d = 5
                elif hv < 33:
                    d = 6
            decor.append(d)
            if ch in ENTITY_CHARS:
                entities.append({
                    "__identifier": ENTITY_CHARS[ch],
                    "__grid": [c, r],
                    "__pivot": [0.5, 0.62],
                    "__tags": [],
                    "__tile": None,
                    "__smartColor": "#D9A441",
                    "iid": str(uuid.uuid5(uuid.NAMESPACE_URL,
                                          f"penjara-tudor/{ch}/{c}/{r}")),
                    "width": GRID, "height": GRID,
                    "defUid": 100 + list(ENTITY_CHARS).index(ch),
                    "px": [c * GRID + GRID // 2, r * GRID + int(GRID * 0.62)],
                    "fieldInstances": [],
                })

    def layer_def(uid, ident, typ, color, values=None):
        return {
            "__type": typ, "identifier": ident, "type": typ, "uid": uid,
            "doc": None, "uiColor": color, "gridSize": GRID,
            "guideGridWid": 0, "guideGridHei": 0, "displayOpacity": 1,
            "inactiveOpacity": 1, "hideInList": False,
            "hideFieldsWhenInactive": False, "canSelectWhenInactive": True,
            "renderInWorldView": True, "pxOffsetX": 0, "pxOffsetY": 0,
            "parallaxFactorX": 0, "parallaxFactorY": 0,
            "parallaxScaling": True, "requiredTags": [], "excludedTags": [],
            "autoTilesKilledByOtherLayerUid": None, "uiFilterTags": [],
            "useAsyncRender": False,
            "intGridValues": values or [], "intGridValuesGroups": [],
            "autoRuleGroups": [], "autoSourceLayerDefUid": None,
            "tilesetDefUid": None, "tilePivotX": 0, "tilePivotY": 0,
            "biomeFieldUid": None,
        }

    def intgrid_value(v, ident, color):
        return {"value": v, "identifier": ident, "color": color,
                "tile": None, "groupUid": 0}

    decor_colors = ["#6B6257", "#4E5D3A", "#7A6A52", "#5A2A2A", "#3E4A55",
                    "#8A7D63", "#4E5D3A", "#2E2A26", "#9A9484", "#7A2226"]
    defs = {
        "layers": [
            layer_def(1, "Entities", "Entities", "#D9A441"),
            layer_def(2, "Decor", "IntGrid", "#7A6A52",
                      [intgrid_value(v, DECOR[v], decor_colors[v - 1])
                       for v in sorted(DECOR)]),
            layer_def(3, "Collisions", "IntGrid", "#3A3630",
                      [intgrid_value(1, "tembok", "#3A3630")]),
        ],
        "entities": [
            {"identifier": name, "uid": 100 + i, "tags": [],
             "exportToToc": True, "allowOutOfBounds": False, "doc": None,
             "width": GRID, "height": GRID, "resizableX": False,
             "resizableY": False, "minWidth": None, "maxWidth": None,
             "minHeight": None, "maxHeight": None, "keepAspectRatio": False,
             "tileOpacity": 1, "fillOpacity": 0.08, "lineOpacity": 0,
             "hollow": False, "color": "#D9A441", "renderMode": "Rectangle",
             "showName": True, "tilesetId": None, "tileRenderMode": "Stretch",
             "tileRect": None, "uiTileRect": None, "nineSliceBorders": [],
             "maxCount": 0, "limitScope": "PerLevel",
             "limitBehavior": "MoveLastOne", "pivotX": 0.5, "pivotY": 0.62,
             "fieldDefs": []}
            for i, name in enumerate(ENTITY_CHARS.values())
        ],
        "tilesets": [], "enums": [], "externalEnums": [], "levelFields": [],
    }

    def layer_inst(uid, ident, typ, csv=None, ents=None):
        return {
            "__identifier": ident, "__type": typ, "__cWid": w, "__cHei": h,
            "__gridSize": GRID, "__opacity": 1, "__pxTotalOffsetX": 0,
            "__pxTotalOffsetY": 0, "__tilesetDefUid": None,
            "__tilesetRelPath": None, "iid": str(uuid.uuid5(
                uuid.NAMESPACE_URL, f"penjara-tudor/layer/{ident}")),
            "levelId": 0, "layerDefUid": uid, "pxOffsetX": 0, "pxOffsetY": 0,
            "visible": True, "optionalRules": [], "intGridCsv": csv or [],
            "autoLayerTiles": [], "seed": 1337, "overrideTilesetUid": None,
            "gridTiles": [], "entityInstances": ents or [],
        }

    level = {
        "identifier": "Penjara_Tudor", "iid": str(uuid.uuid5(
            uuid.NAMESPACE_URL, "penjara-tudor/level")),
        "uid": 0, "worldX": 0, "worldY": 0, "worldDepth": 0,
        "pxWid": w * GRID, "pxHei": h * GRID, "__bgColor": "#0B0A0C",
        "bgColor": None, "useAutoIdentifier": True, "bgRelPath": None,
        "bgPos": None, "bgPivotX": 0.5, "bgPivotY": 0.5,
        "__smartColor": "#D9A441", "__bgPos": None, "externalRelPath": None,
        "fieldInstances": [],
        "layerInstances": [
            layer_inst(1, "Entities", "Entities", ents=entities),
            layer_inst(2, "Decor", "IntGrid", csv=decor),
            layer_inst(3, "Collisions", "IntGrid", csv=collisions),
        ],
        "__neighbours": [],
    }
    project = {
        "__header__": {"fileType": "LDtk Project JSON",
                       "app": "LDtk", "doc": "https://ldtk.io/json",
                       "schema": "https://ldtk.io/files/JSON_SCHEMA.json",
                       "appAuthor": "Sebastien Benard",
                       "appVersion": "1.5.3",
                       "url": "https://ldtk.io"},
        "iid": str(uuid.uuid5(uuid.NAMESPACE_URL, "penjara-tudor/project")),
        "jsonVersion": "1.5.3", "appBuildId": 0, "nextUid": 200,
        "identifierStyle": "Capitalize", "toc": [],
        "worldLayout": "Free", "worldGridWidth": w * GRID,
        "worldGridHeight": h * GRID, "defaultLevelWidth": w * GRID,
        "defaultLevelHeight": h * GRID, "defaultPivotX": 0.5,
        "defaultPivotY": 0.5, "defaultGridSize": GRID,
        "defaultEntityWidth": GRID, "defaultEntityHeight": GRID,
        "bgColor": "#0B0A0C", "defaultLevelBgColor": "#0B0A0C",
        "minifyJson": True, "externalLevels": False, "exportTiled": False,
        "simplifiedExport": False, "imageExportMode": "None",
        "exportLevelBg": True, "pngFilePattern": None,
        "backupOnSave": True, "backupLimit": 10, "backupRelPath": None,
        "levelNamePattern": "Level_%idx", "tutorialDesc": None,
        "customCommands": [], "flags": [], "defs": defs,
        "levels": [level], "worlds": [], "dummyWorldIid": str(uuid.uuid5(
            uuid.NAMESPACE_URL, "penjara-tudor/world")),
    }
    out = ROOT / "assets" / "level" / "penjara_tudor.ldtk"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(project, separators=(",", ":")))
    counts = {DECOR[v]: decor.count(v) for v in sorted(DECOR)}
    print(f"LDtk {w}x{h} grid={GRID} entities={len(entities)} "
          f"decor={sum(1 for d in decor if d)} {counts} -> {out}")


if __name__ == "__main__":
    build()
