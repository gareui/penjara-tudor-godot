#!/usr/bin/env python3
"""Penjara Tudor v146 siklus 3: portrait party/NPC/boss + tekstur
environment digambar ulang penuh artstyle Klein (horror dark retro
dithered, palet hitam/hijau kekuningan busuk/merah darah/krem tulang,
UI tarot occult orisinal) + mask limb geometri sheet v145 (highlight
terang/redup persis bentuk anggota, tanpa bulat).

Portrait digambar dari nol di 96x120 lalu upscale NEAREST x3 (288x360):
bust besar terbaca di kartu tarot kecil panel bawah, lengkung tarot
runcing + mata berlian orisinal, ekspresi waspada/lelah nyata.
Environment: floor/wall 256, props 96, sumur 128, title_bg 1280x720,
semua low-res chunky + kuantisasi 16 warna + Bayer dither.
Mask: 2688x128 (28 frame 96x128 sejajar sheet *_v145_sheet.png),
ID limb = (indeks+1)*24 di kanal R, diturunkan dari alpha sheet +
geometri badan per pose (kepala/torso/tangan/kaki/special).
"""
import os, json, math, random, glob
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")
ART = os.path.join(REPO, "assets/art")
MASK = os.path.join(REPO, "assets/mask")
QC = os.path.join(REPO, "qc/v146-after")
os.makedirs(QC, exist_ok=True)

PAL = [(8,10,6),(18,24,14),(30,40,22),(52,64,32),(86,98,44),(122,132,62),
       (168,170,96),(201,168,58),(217,207,180),(236,226,196),(52,6,12),
       (102,16,26),(150,28,40),(92,74,52),(140,120,88),(176,138,94)]
BAYER = [[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
INK = (8,10,6); BONE = (217,207,180); BONE_L = (236,226,196)
BLOOD = (150,28,40); BLOOD_D = (52,6,12); GOLD = (201,168,58)
MOSS = (86,98,44); MOSS_L = (122,132,62); MOSS_D = (30,40,22)

def quant(im, strength=44.0):
    im = im.convert("RGBA"); px = im.load(); w,h = im.size
    for y in range(h):
        for x in range(w):
            r,g,b,a = px[x,y]
            if a < 128:
                px[x,y] = (0,0,0,0); continue
            dith = (BAYER[y%4][x%4]/16.0 - 0.5) * strength
            rr = min(255,max(0,r*0.94+dith*0.4))
            gg = min(255,max(0,g*1.03+(r*0.35+g*0.45+b*0.2)*0.05+dith*0.4))
            bb = min(255,max(0,b*0.58+dith*0.3))
            best = min(PAL, key=lambda c:(c[0]-rr)**2+(c[1]-gg)**2*1.15+(c[2]-bb)**2)
            px[x,y] = best + (255,)
    return im

def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5)) + (255,)
def poly(d, pts, c): d.polygon(pts, fill=hx(c) if isinstance(c,str) else c+(255,))
def rect(d, x0,y0,x1,y1, c): d.rectangle([x0,y0,x1,y1], fill=hx(c) if isinstance(c,str) else c+(255,))
def line(d, a,b, c, w=1): d.line([a,b], fill=hx(c) if isinstance(c,str) else c+(255,), width=w)
def ell(d, x0,y0,x1,y1, c): d.ellipse([x0,y0,x1,y1], fill=hx(c) if isinstance(c,str) else c+(255,))
def seg(d, a,b, w, c):
    line(d,a,b,c,w); ell(d,a[0]-w/2,a[1]-w/2,a[0]+w/2,a[1]+w/2,c); ell(d,b[0]-w/2,b[1]-w/2,b[0]+w/2,b[1]+w/2,c)

def blood_splat(d, cx, cy, seed=1, s=1):
    rnd = random.Random(seed)
    for i in range(9):
        x = cx + rnd.randint(-6,6)*s; y = cy + rnd.randint(-4,5)*s
        ell(d, x-2*s, y-1, x+2*s, y+2, BLOOD if i%2 else BLOOD_D)
    for dx in (-4,0,5):
        line(d,(cx+dx*s,cy+3),(cx+dx*s,cy+3+rnd.randint(5,11)*s),BLOOD_D,1)

# ---------------------------------------------------------------- portrait
# kind: skin, coat, coat_d, coat_l, accent, gear, prop
KINDS = {
 "hero":      dict(skin="#B08A5E",coat="#4A3A22",coat_d="#241A0E",coat_l="#8A6E42",accent="#7E1420",gear="hat",prop="lantern"),
 "sela":      dict(skin="#C8A88E",coat="#2E3626",coat_d="#141A10",coat_l="#54684A",accent="#7E1420",gear="hair",prop="chain"),
 "bram":      dict(skin="#A87A4E",coat="#3E3018",coat_d="#1E1408",coat_l="#7A6238",accent="#8E1620",gear="hat_beard",prop="keys"),
 "garam":     dict(skin="#B4A482",coat="#3A3E30",coat_d="#1C2016",coat_l="#6E7A58",accent="#7E1420",gear="hood_mask",prop="dagger"),
 "guard":     dict(skin="#B08A5E",coat="#3E4A34",coat_d="#1E2618",coat_l="#5E6E4A",accent="#7E1F24",gear="helm",prop="spear"),
 "guard_elite":dict(skin="#B08A5E",coat="#46543A",coat_d="#222C1A",coat_l="#6E7E52",accent="#A01824",gear="helm_crest",prop="keys"),
 "cultist":   dict(skin="#C8B49A",coat="#4A2430",coat_d="#26121A",coat_l="#6E3644",accent="#C9A83A",gear="hood_bonemask",prop="candle"),
 "cultist_elite":dict(skin="#C8B49A",coat="#562A36",coat_d="#2C141C",coat_l="#7E4250",accent="#C9A83A",gear="hood_tall",prop="lantern"),
 "boss":      dict(skin="#A87A4E",coat="#3A1418",coat_d="#18080A",coat_l="#5E2228",accent="#C9A83A",gear="crown_mask",prop="medallion"),
 "dog":       dict(skin="#8A6E4A",coat="#4A3A26",coat_d="#261C10",coat_l="#6E5836",accent="#7E1420",gear="dog",prop="collar"),
 "dog_elite": dict(skin="#8A6E4A",coat="#54604A",coat_d="#2A3224",coat_l="#7A8A66",accent="#A01824",gear="dog_armor",prop="collar"),
 "sipir":     dict(skin="#B08A5E",coat="#34402E",coat_d="#182014",coat_l="#505E44",accent="#C9A83A",gear="cap",prop="shield"),
 "sipir_isolasi":dict(skin="#A89A7A",coat="#3E4A30",coat_d="#202816",coat_l="#5E6E46",accent="#9AB87A",gear="hood_veil",prop="chain"),
 "sipir_sumur":dict(skin="#9AA48E",coat="#2E4038",coat_d="#16221C",coat_l="#486052",accent="#7E1F24",gear="bucket",prop="bucket"),
 "penakar":   dict(skin="#B4A482",coat="#4E3C1E",coat_d="#2A1E0C",coat_l="#746030",accent="#C9A83A",gear="hat_glass",prop="scale"),
 "prisoner":  dict(skin="#A87A4E",coat="#5A5040",coat_d="#332C20",coat_l="#7A6E56",accent="#7E1420",gear="shaved_beard",prop="shackle"),
 "petugas":   dict(skin="#B08A5E",coat="#36402E",coat_d="#1A2014",coat_l="#525E44",accent="#C9A83A",gear="cap_glass",prop="book"),
 "pemuja":    dict(skin="#C8B49A",coat="#4E3040",coat_d="#2A1822",coat_l="#70485A",accent="#C9A83A",gear="hood_pale",prop="candle"),
 "tahanan2":  dict(skin="#B4A482",coat="#6B5A42",coat_d="#3E3324",coat_l="#8A7656",accent="#7E1420",gear="bandage_beard",prop="knife"),
 "pendengar": dict(skin="#C8B49A",coat="#30463A",coat_d="#16241C",coat_l="#486858",accent="#C9A83A",gear="hood_ear",prop="trumpet"),
 "wraith":    dict(skin="#CFC4B0",coat="#2A332A",coat_d="#121812",coat_l="#424E42",accent="#7E1420",gear="hood_hollow",prop="wings"),
 "sela_wraith":dict(skin="#C8A88E",coat="#2E3626",coat_d="#12160E",coat_l="#46543A",accent="#7E1420",gear="veil_hair",prop="chain"),
}

def tarot_bg(d, seed=1):
    rect(d,0,0,95,119,(10,14,8))
    # sinar tarot bergantian dari mata berlian atas (orisinal)
    for i in range(9):
        a = math.radians(200 + i*17.5)
        x2 = 48 + 78*math.cos(a); y2 = 16 - 78*math.sin(a)*0.2 + 92*(i%2)*0 + (i-4)*4
        if i % 2 == 0:
            poly(d,[(48,14),(48+70*math.cos(math.radians(180+i*22.5)),14+95*math.sin(math.radians(i*22.5))),
                    (48+70*math.cos(math.radians(180+(i+1)*22.5)),14+95*math.sin(math.radians((i+1)*22.5)))],(22,30,16))
    # lengkung runcing ganda
    for inset,col in ((3,BONE),(6,MOSS)):
        pts = [(inset,119),(inset,34),(20,12),(48,3),(76,12),(95-inset,34),(95-inset,119)]
        d.line(pts, fill=col+(255,), width=1)
    # pilar samping + berlian sudut
    for x in (7,86):
        rect(d,x,40,x+2,119,(30,40,22))
        for y in (52,78,104):
            poly(d,[(x+1,y-4),(x+4,y),(x+1,y+4),(x-2,y)],GOLD)
    # mata berlian darah di puncak
    poly(d,[(48,5),(55,12),(48,19),(41,12)],BLOOD)
    ell(d,46,10,50,14,BONE_L); ell(d,47,11,49,13,INK)
    # lantai dither
    rnd = random.Random(seed)
    for i in range(70):
        x,y = rnd.randint(4,91), rnd.randint(96,117)
        if (x+y) % 2 == 0: rect(d,x,y,x,y,(38,48,28))

def face(d, c, cx, top, expr, skin=None, mask=None):
    skin = skin or c["skin"]
    droop = 3 if expr=="lelah" else 0
    top += droop
    rect(d,cx-4,top+24,cx+4,top+32,skin)  # leher
    poly(d,[(cx-4,top+24),(cx+4,top+24),(cx+4,top+32),(cx,top+32)],"#6E5236")
    # tengkorak tirus: dahi lebar, pipi cekung, rahang sempit
    poly(d,[(cx-11,top+4),(cx+11,top+4),(cx+10,top+15),(cx+6,top+24),(cx+2,top+29),(cx-3,top+29),(cx-7,top+24),(cx-10,top+15)],skin)
    poly(d,[(cx+3,top+4),(cx+11,top+4),(cx+10,top+15),(cx+6,top+24),(cx+2,top+29)],"#8A6A48")
    poly(d,[(cx-11,top+4),(cx-7,top+4),(cx-7,top+22),(cx-10,top+15)],"#D8BC96")
    # telinga
    ell(d,cx-13,top+13,cx-10,top+19,skin); ell(d,cx+10,top+13,cx+13,top+19,"#8A6A48")
    if mask == "bone":
        poly(d,[(cx-10,top+3),(cx+10,top+3),(cx+9,top+16),(cx+5,top+26),(cx,top+29),(cx-6,top+26),(cx-9,top+16)],BONE)
        poly(d,[(cx+2,top+3),(cx+10,top+3),(cx+9,top+16),(cx+5,top+26),(cx,top+29)],(168,170,96))
        for dx in (-4,-1,2,5): line(d,(cx+dx,top+21),(cx+dx,top+26),INK,1)
        line(d,(cx+6,top+5),(cx+3,top+14),INK,1)  # retak
    elif mask == "half":
        poly(d,[(cx,top+3),(cx+11,top+4),(cx+10,top+15),(cx+6,top+24),(cx+1,top+28)],BONE)
        line(d,(cx+7,top+6),(cx+4,top+16),INK,1); line(d,(cx+4,top+16),(cx+7,top+22),INK,1)
        ell(d,cx+3,top+11,cx+8,top+16,INK)
    elif mask == "hollow":
        poly(d,[(cx-10,top+3),(cx+10,top+3),(cx+8,top+20),(cx,top+29),(cx-8,top+20)],(8,10,6))
        ell(d,cx-7,top+11,cx-3,top+15,BLOOD); ell(d,cx+3,top+11,cx+7,top+15,BLOOD)
        return top
    # mata cekung + ekspresi
    for sgn in (-1,1):
        ex = cx + sgn*6
        ell(d,ex-3,top+11,ex+3,top+16,(18,14,10))
        if expr == "waspada":
            ell(d,ex-2,top+11,ex+2,top+15,BONE_L); ell(d,ex-1,top+12,ex+1,top+14,BLOOD)
            line(d,(ex-4,top+8),(ex+3*sgn,top+11),INK,2)  # alis miring marah
        elif expr == "lelah":
            rect(d,ex-3,top+11,ex+3,top+14,skin)  # kelopak turun
            line(d,(ex-3,top+14),(ex+3,top+14),INK,1)
            line(d,(ex-3,top+18),(ex+2,top+18),"#6E5236",1)  # kantung mata
            line(d,(ex-4,top+9),(ex+3,top+8),INK,1)
        else:
            ell(d,ex-1,top+12,ex+1,top+14,BONE)
            line(d,(ex-4,top+9),(ex+3,top+9),INK,2)
    # hidung + pipi cekung
    line(d,(cx,top+14),(cx-2,top+20),"#6E5236",1); rect(d,cx+1,top+20,cx+2,top+20,"#6E5236")
    line(d,(cx-8,top+17),(cx-5,top+23),"#8A6A48",1); line(d,(cx+8,top+17),(cx+5,top+23),"#6E5236",1)
    # mulut
    if expr == "waspada":
        poly(d,[(cx-5,top+24),(cx+5,top+24),(cx+4,top+28),(cx-4,top+28)],(52,6,12))
        for dx in (-4,-1,2): poly(d,[(cx+dx,top+24),(cx+dx+2,top+24),(cx+dx+1,top+27)],BONE_L)
    elif expr == "lelah":
        line(d,(cx-4,top+26),(cx+4,top+27),"#4A3020",1)
    else:
        line(d,(cx-4,top+25),(cx+4,top+25),"#4A3020",1)
    return top

def gear(d, kind, c, cx, top, expr):
    g = c["gear"]; droop = 3 if expr=="lelah" else 0; top += droop
    if g in ("hair","veil_hair"):
        col = "#22281A" if g=="hair" else "#1A2014"
        poly(d,[(cx-14,top-2),(cx+14,top-2),(cx+17,top+26),(cx+13,top+62),(cx+7,top+52),(cx+8,top+14),(cx-8,top+14),(cx-7,top+52),(cx-13,top+62),(cx-17,top+26)],col)
        poly(d,[(cx-14,top-2),(cx-8,top-2),(cx-8,top+50),(cx-13,top+62),(cx-17,top+26)],"#3E4A2E")
        for dx in (-11,-8,9,12): line(d,(cx+dx,top+8),(cx+dx+(1 if dx>0 else -1),top+46),MOSS if dx<0 else INK,1)
        # bulan sabit tulang
        ell(d,cx-13,top-4,cx-5,top+4,BONE); ell(d,cx-10,top-4,cx-3,top+4,(22,30,16))
        if g=="veil_hair":
            for x in range(cx-9,cx+10,3): line(d,(x,top+2),(x,top+30),(52,58,44),1)
    elif g.startswith("hood"):
        tall = 14 if g=="hood_tall" else 6
        poly(d,[(cx,top-6-tall),(cx+16,top+8),(cx+14,top+40),(cx+9,top+24),(cx+9,top+4),(cx-9,top+4),(cx-9,top+24),(cx-14,top+40),(cx-16,top+8)],c["coat_d"])
        poly(d,[(cx,top-6-tall),(cx-16,top+8),(cx-14,top+40),(cx-9,top+24),(cx-9,top+4)],c["coat_l"])
        line(d,(cx-13,top+10),(cx-11,top+34),MOSS_L,1)
        if g=="hood_veil":
            for i,x in enumerate(range(cx-8,cx+9,3)):
                line(d,(x,top+6),(x,top+26),(140,150,110),1)
                ell(d,x-1,top+25,x+1,top+28,GOLD if i%2 else BONE)
        if g=="hood_ear":
            ell(d,cx+10,top+8,cx+20,top+22,"#8A7A52"); ell(d,cx+13,top+11,cx+18,top+19,INK)
    elif g in ("hat","hat_beard","hat_glass"):
        poly(d,[(cx-23,top+6),(cx-12,top+2),(cx+12,top+2),(cx+23,top+6),(cx+18,top+10),(cx-18,top+10)],c["coat_d"])
        poly(d,[(cx-12,top+4),(cx-10,top-12),(cx-3,top-15),(cx+9,top-13),(cx+12,top+4)],c["coat"])
        poly(d,[(cx-12,top+4),(cx-10,top-12),(cx-3,top-15),(cx-3,top+4)],c["coat_l"])
        rect(d,cx-10,top,cx+10,top+4,c["accent"])
        if kind=="bram": rect(d,cx+5,top,cx+9,top+3,GOLD)
        if g=="hat_glass":
            ell(d,cx+2,top+10,cx+11,top+19,GOLD); ell(d,cx+4,top+12,cx+9,top+17,(168,170,96))
    elif g in ("helm","helm_crest"):
        poly(d,[(cx-12,top+12),(cx-11,top-6),(cx,top-11),(cx+11,top-6),(cx+12,top+12),(cx+8,top+12),(cx+8,top+2),(cx-8,top+2),(cx-8,top+12)],"#5A6248")
        poly(d,[(cx-12,top+12),(cx-11,top-6),(cx-4,top-10),(cx-4,top+12)],"#7A8A62")
        rect(d,cx-2,top-11,cx+2,top+2,BLOOD)
        if g=="helm_crest":
            for i in range(5): poly(d,[(cx-8+i*4,top-9),(cx-6+i*4,top-18),(cx-3+i*4,top-9)],BLOOD)
    elif g in ("cap","cap_glass"):
        poly(d,[(cx-12,top+5),(cx-10,top-7),(cx+10,top-7),(cx+12,top+5)],c["coat"])
        poly(d,[(cx-12,top+5),(cx-10,top-7),(cx-3,top-7),(cx-3,top+5)],c["coat_l"])
        rect(d,cx-13,top+4,cx+13,top+7,c["coat_d"]); rect(d,cx-2,top-8,cx+2,top-5,GOLD)
        if g=="cap_glass":
            for sgn in (-1,1):
                ell(d,cx+sgn*6-4,top+10,cx+sgn*6+4,top+18,GOLD); ell(d,cx+sgn*6-2,top+12,cx+sgn*6+2,top+16,(30,40,22))
            line(d,(cx-2,top+13),(cx+2,top+13),GOLD,1)
    elif g == "crown_mask":
        for i in range(5):
            x = cx-14+i*7
            poly(d,[(x,top-2),(x+3,top-14-(4 if i==2 else 0)),(x+7,top-2)],"#3E4A2E")
            ell(d,x+2,top-4,x+4,top-2,BLOOD)
        rect(d,cx-14,top-3,cx+14,top+1,GOLD)
    elif g == "bucket":
        poly(d,[(cx-13,top+14),(cx-11,top-10),(cx+11,top-10),(cx+13,top+14),(cx+8,top+14),(cx+8,top+3),(cx-8,top+3),(cx-8,top+14)],"#486052")
        poly(d,[(cx-13,top+14),(cx-11,top-10),(cx-4,top-10),(cx-4,top+14)],"#647A68")
        for y in (top-4,top+6): line(d,(cx-12,y),(cx+12,y),INK,1)
        for dx in (-9,-3,5,10): line(d,(cx+dx,top+12),(cx+dx,top+20),MOSS_L,1)  # lumut basah menetes
    elif g in ("shaved_beard","bandage_beard"):
        for x in range(cx-9,cx+10,3): rect(d,x,top+2,x,top+3,"#33281A")
        if g=="bandage_beard":
            poly(d,[(cx-12,top+8),(cx+6,top+4),(cx+8,top+11),(cx-10,top+16)],BONE)
            ell(d,cx-8,top+9,cx-4,top+13,BLOOD)
    # janggut
    if g in ("hat_beard","shaved_beard","bandage_beard") or kind in ("hero","penakar"):
        if kind=="hero":
            for x in range(cx-6,cx+7,2): rect(d,x,top+27,x,top+28,"#33220F")
            line(d,(cx+7,top+13),(cx+9,top+21),"#A97854",1)  # bekas luka
        else:
            poly(d,[(cx-11,top+16),(cx+11,top+16),(cx+9,top+34),(cx+4,top+30),(cx,top+44),(cx-4,top+30),(cx-9,top+34)],"#2E2416")
            poly(d,[(cx-10,top+17),(cx-5,top+17),(cx-5,top+34),(cx-9,top+34)],"#57432A")
            for dx in (-5,-1,4): line(d,(cx+dx,top+20),(cx+dx,top+32),(140,120,88),1)
            if expr!="waspada": rect(d,cx-4,top+23,cx+4,top+25,INK)

def prop_draw(d, kind, c, cx):
    p = c["prop"]; y = 92
    if p=="lantern":
        x=76; line(d,(x,78),(x,84),INK,2); rect(d,x-7,84,x+7,104,"#241C10"); rect(d,x-5,87,x+5,101,GOLD)
        poly(d,[(x-3,100),(x,90),(x+3,100)],BONE_L)
    elif p=="chain":
        for i in range(7):
            x=18+i*3; yy=84+i*4
            d.ellipse([x-3,yy-3,x+3,yy+3],outline=(168,170,96,255),width=1)
    elif p=="keys":
        d.ellipse([68,80,84,96],outline=GOLD+(255,),width=2)
        rect(d,74,94,77,112,GOLD); rect(d,77,104,83,107,GOLD); rect(d,77,109,81,112,GOLD)
        rect(d,82,92,85,106,(140,110,40)); rect(d,85,100,90,103,(140,110,40))
    elif p=="dagger":
        x=78; rect(d,x-2,80,x+2,88,INK); rect(d,x-6,88,x+6,91,"#5E5644")
        poly(d,[(x-4,91),(x+4,91),(x+2,112),(x,116),(x-2,112)],BONE)
        line(d,(x,93),(x,112),BLOOD,1); blood_splat(d,x,114,3,1)
    elif p=="spear":
        seg(d,(84,116),(70,62),3,"#4A3520"); poly(d,(64,62),(74,58),(76,46),BONE) if False else poly(d,[(64,64),(76,60),(74,46)],BONE)
    elif p=="candle":
        x=78; rect(d,x-4,92,x+4,110,BONE); poly(d,[(x-3,92),(x,82),(x+3,92)],GOLD); ell(d,x-1,86,x+1,90,BONE_L)
    elif p=="medallion":
        line(d,(cx-10,78),(cx,92),GOLD,1); line(d,(cx+10,78),(cx,92),GOLD,1)
        poly(d,[(cx,88),(cx+8,98),(cx,110),(cx-8,98)],BLOOD); ell(d,cx-3,95,cx+3,101,GOLD)
    elif p=="shield":
        poly(d,[(8,76),(28,72),(28,100),(18,114),(8,100)],"#505E44")
        poly(d,[(8,76),(18,74),(18,114),(8,100)],"#6E7E58"); ell(d,14,88,22,96,GOLD)
    elif p=="scale":
        seg(d,(70,84),(88,84),2,GOLD); line(d,(79,84),(79,96),GOLD,2)
        for x in (70,88):
            line(d,(x,84),(x-5,96),GOLD,1); line(d,(x,84),(x+5,96),GOLD,1)
            poly(d,[(x-7,96),(x+7,96),(x+4,101),(x-4,101)],GOLD)
    elif p=="book":
        rect(d,66,88,88,112,BONE); rect(d,66,88,70,112,BLOOD_D)
        for yy in (94,99,104): line(d,(73,yy),(85,yy),INK,1)
        ell(d,76,90,82,96,BLOOD)
    elif p=="shackle":
        d.ellipse([10,92,26,108],outline=(168,170,96,255),width=2)
        for i in range(4): d.ellipse([22+i*5,102+i*3,28+i*5,108+i*3],outline=(140,150,110,255),width=1)
    elif p=="knife":
        seg(d,(72,88),(84,76),3,INK); poly(d,[(84,76),(92,64),(88,82)],BONE); line(d,(86,74),(88,80),BLOOD,1)
    elif p=="trumpet":
        poly(d,[(66,96),(88,84),(88,108)],GOLD); ell(d,84,84,92,108,"#8A6E2A"); ell(d,86,89,90,103,INK)
        seg(d,(52,96),(66,96),3,GOLD)
    elif p=="wings":
        for sgn in (-1,1):
            for i in range(4):
                poly(d,[(cx+sgn*14,70+i*6),(cx+sgn*(40-i*4),52+i*10),(cx+sgn*30,84+i*7)],(30,40,22) if i%2 else (52,64,32))
    elif p=="bucket":
        poly(d,[(68,92),(88,92),(85,112),(71,112)],"#486052"); ell(d,68,88,88,96,MOSS_L)
        for i in range(5): d.ellipse([70+i*4,82,75+i*4,88],outline=(140,150,110,255),width=1)

def portrait(kind, expr=""):
    c = KINDS[kind]; im = Image.new("RGBA",(96,120),(10,14,8,255)); d = ImageDraw.Draw(im,"RGBA")
    tarot_bg(d, seed=len(kind)*7+len(expr))
    cx = 48
    if c["gear"] in ("dog","dog_armor"):
        # anjing: kepala profil besar mengancam + bahu berusuk
        poly(d,[(8,120),(14,88),(40,78),(78,82),(92,96),(92,120)],c["coat"])
        poly(d,[(8,120),(14,88),(40,78),(44,120)],c["coat_l"])
        for i in range(4): d.arc([22+i*13,86,38+i*13,116],300,80,fill=INK+(255,),width=2)
        if c["gear"]=="dog_armor":
            poly(d,[(16,92),(52,82),(58,98),(24,110)],"#647A58"); ell(d,30,92,40,100,GOLD)
        # leher + kepala profil kanan
        poly(d,[(52,84),(66,58),(84,52),(94,62),(92,74),(78,80),(62,92)],c["skin"])
        poly(d,[(52,84),(66,58),(74,56),(66,92)],"#6E5836")
        poly(d,[(60,58),(54,38),(70,50)],c["coat_d"])   # telinga belakang
        poly(d,[(76,54),(78,34),(88,50)],c["coat"])      # telinga depan
        # moncong + rahang
        jaw = 10 if expr=="waspada" else (4 if expr=="lelah" else 7)
        poly(d,[(78,66),(95,64),(95,72),(80,76)],"#7A6242")
        poly(d,[(80,76),(94,72),(92,76+jaw),(82,80+jaw)],(102,16,26))
        for i in range(4): poly(d,[(82+i*3,72),(85+i*3,72),(83+i*3,78)],BONE_L)
        ell(d,90,60,96,66,INK)  # hidung
        if expr=="lelah":
            line(d,(72,60),(80,60),INK,2); line(d,(70,55),(81,57),INK,1)
        else:
            ell(d,71,57,79,63,INK); ell(d,74,58,77,61,BLOOD if expr=="waspada" else BONE)
            line(d,(69,54),(81,57),INK,2)
        # kalung rantai/duri
        for i in range(6):
            x,y = 56+i*4, 82+i*2
            if c["gear"]=="dog_armor": poly(d,[(x,y),(x+4,y),(x+2,y+8)],BONE)
            else: d.ellipse([x-3,y-3,x+3,y+3],outline=(168,170,96,255),width=1)
        blood_splat(d,44,100,5,1)
        return quant(im).resize((288,360),Image.NEAREST)
    # rambut/hood belakang dulu
    if c["gear"] in ("hair","veil_hair","hood_bonemask","hood_tall","hood_pale","hood_hollow","hood_veil","hood_ear","hood_mask"):
        gear(d,kind,c,cx,26,expr)
    # bahu/jubah besar (terbaca kartu kecil)
    sh = 40 if kind=="boss" else 36
    poly(d,[(cx-sh,120),(cx-sh+4,84),(cx-16,70),(cx+16,70),(cx+sh-4,84),(cx+sh,120)],c["coat"])
    poly(d,[(cx-sh,120),(cx-sh+4,84),(cx-16,70),(cx-6,70),(cx-8,120)],c["coat_l"])
    poly(d,[(cx+8,70),(cx+16,70),(cx+sh-4,84),(cx+sh,120),(cx+10,120)],c["coat_d"])
    # kerah + dada + aksen
    poly(d,[(cx-14,68),(cx,88),(cx+14,68),(cx+8,64),(cx-8,64)],c["accent"])
    poly(d,[(cx-6,70),(cx+6,70),(cx,86)],BONE if kind not in ("boss","cultist","cultist_elite") else GOLD)
    line(d,(cx-sh+6,92),(cx+sh-6,92),c["coat_d"],2)
    for yy in (96,104,112): ell(d,cx-2,yy,cx+2,yy+4,GOLD)
    if kind in ("guard","guard_elite","sipir","petugas"):
        poly(d,[(cx-34,80),(cx-18,72),(cx-16,82),(cx-30,90)],GOLD)  # epaulet
        poly(d,[(cx+34,80),(cx+18,72),(cx+16,82),(cx+30,90)],"#8A6E2A")
    if kind=="penakar":
        poly(d,[(cx-18,74),(cx+18,74),(cx+22,120),(cx-22,120)],"#6E5834")  # celemek kulit
        line(d,(cx-18,92),(cx+18,92),INK,1)
    if kind=="sela":
        ell(d,cx-5,86,cx+5,96,BONE); ell(d,cx-2,86,cx+7,96,c["coat"])  # sabit
    # wajah
    mask = None
    if c["gear"] in ("hood_bonemask","hood_tall"): mask="bone"
    if c["gear"]=="hood_mask" or kind=="boss": mask="half"
    if c["gear"]=="hood_hollow": mask="hollow"
    if c["gear"]=="hood_pale": mask="bone"
    face(d,c,cx,26,expr,mask=mask)
    if c["gear"] not in ("hair","veil_hair","hood_bonemask","hood_tall","hood_pale","hood_hollow","hood_veil","hood_ear","hood_mask"):
        gear(d,kind,c,cx,26,expr)
    elif c["gear"] in ("hat_beard","shaved_beard","bandage_beard"):
        gear(d,kind,c,cx,26,expr)
    # janggut untuk hat_beard dll sudah di gear; hero luka di gear
    prop_draw(d,kind,c,cx)
    if expr=="lelah":
        for i in range(90):
            x,y = (i*37)%96,(i*53)%120
            if (x+y)%2==0: rect(d,x,y,x,y,(10,14,8))
    blood_splat(d,cx+18,104,len(kind),1)
    return quant(im).resize((288,360),Image.NEAREST)

# ---------------------------------------------------------------- environment
def stone_tex(wall=True):
    S=128; im=Image.new("RGBA",(S,S),(16,20,12,255)); d=ImageDraw.Draw(im,"RGBA")
    rnd=random.Random(146 if wall else 147)
    if wall:
        bh=16
        for row in range(S//bh):
            off = 21 if row%2 else 0
            for x in range(-42,S,42):
                tone = rnd.choice([(52,58,44),(62,68,48),(44,52,38),(70,74,50),(58,62,42)])
                rect(d,x+off,row*bh,x+off+40,row*bh+bh-2,tone)
                rect(d,x+off,row*bh,x+off+40,row*bh+2,(86,98,64))
                rect(d,x+off,row*bh+bh-4,x+off+40,row*bh+bh-2,(24,30,18))
                for i in range(14):
                    px,py=x+off+rnd.randint(2,38),row*bh+rnd.randint(2,bh-4)
                    rect(d,px,py,px,py,rnd.choice([(30,40,22),(96,106,62),(38,48,28)]))
        # lumut menjalar + retak + noda darah kering
        for i in range(26):
            x=rnd.randint(0,S-1); y=rnd.randint(0,S-1)
            ell(d,x-3,y-2,x+3,y+2,MOSS if i%3 else MOSS_D)
        for sx,sy in ((30,10),(92,44),(58,96)):
            x,y=sx,sy
            for i in range(9):
                line(d,(x,y),(x+rnd.randint(-4,5),y+6),INK,1); x+=rnd.randint(-4,5); y+=6
        blood_splat(d,104,108,9,1)
    else:
        # lempeng besar 2x2 per tekstur, sambungan gelap, lumut sudut
        for ty in range(2):
            for tx in range(2):
                tone=rnd.choice([(44,50,36),(52,56,40),(40,48,34),(58,60,42)])
                rect(d,tx*64,ty*64,tx*64+62,ty*64+62,tone)
                rect(d,tx*64,ty*64,tx*64+62,ty*64+3,(74,82,54))
                rect(d,tx*64,ty*64+58,tx*64+62,ty*64+62,(22,28,16))
                for i in range(90):
                    px,py=tx*64+rnd.randint(2,60),ty*64+rnd.randint(2,60)
                    rect(d,px,py,px,py,rnd.choice([(28,36,20),(82,92,56),(36,44,26),(64,68,46)]))
                for i in range(7):
                    x,y=tx*64+rnd.choice([4,58]),ty*64+rnd.choice([4,58])
                    ell(d,x-4,y-3,x+4,y+3,MOSS_D)
        for sx,sy in ((20,30),(96,84)):
            x,y=sx,sy
            for i in range(7):
                line(d,(x,y),(x+rnd.randint(-5,6),y+5),INK,1); x+=rnd.randint(-5,6); y+=5
        blood_splat(d,44,100,11,1)
        ell(d,88,26,112,38,(30,44,34)); ell(d,94,29,106,35,(52,72,52))  # genangan busuk
    return quant(im,36).resize((256,256),Image.NEAREST)

def prop_tex(name):
    S=48; im=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(im,"RGBA")
    if name=="altar":
        poly(d,[(6,44),(10,20),(38,20),(42,44)],"#4A5240"); poly(d,[(6,44),(10,20),(20,20),(20,44)],"#626E52")
        rect(d,8,16,40,21,"#78845E"); poly(d,[(24,26),(30,34),(24,42),(18,34)],BLOOD); ell(d,22,32,26,36,GOLD)
        for x in (13,24,35):
            rect(d,x-2,8,x+2,17,BONE); poly(d,[(x-2,8),(x,2),(x+2,8)],GOLD); ell(d,x-1,4,x+1,7,BONE_L)
        blood_splat(d,32,40,4,1)
    elif name=="barrel":
        poly(d,[(12,6),(36,6),(40,24),(36,44),(12,44),(8,24)],"#5E4A2E")
        poly(d,[(12,6),(20,6),(18,44),(12,44),(8,24)],"#7A623C")
        ell(d,12,3,36,10,"#8A6E42"); ell(d,16,5,32,8,"#5E4A2E")
        for y in (13,24,36): line(d,(9,y),(39,y),"#2E3626",2)
        for x in (18,24,30): line(d,(x,7),(x-1,43),"#3E3018",1)
        rect(d,21,40,27,44,GOLD)
    elif name=="crate":
        rect(d,6,12,42,44,"#5E4A2E"); poly(d,[(6,12),(14,5),(42,5),(42,12)],"#7A623C")
        poly(d,[(42,12),(42,5),(42,44)],"#3E3018")
        for x in (6,42): line(d,(x,12),(x,44),INK,2)
        line(d,(6,12),(42,44),"#3E3018",3); line(d,(42,12),(6,44),"#3E3018",3)
        rect(d,20,24,28,32,"#2E3626"); ell(d,22,26,26,30,GOLD)
    elif name=="bed":
        rect(d,4,28,44,40,"#4A3A22"); rect(d,4,20,10,42,"#5E4A2E"); rect(d,38,24,44,42,"#5E4A2E")
        rect(d,8,26,42,34,"#6E6A52"); poly(d,[(18,26),(42,26),(42,38),(24,38)],"#54604A")
        rect(d,8,22,20,29,BONE); blood_splat(d,34,33,6,1); line(d,(18,26),(42,26),BLOOD,2)
    elif name=="bones":
        ell(d,10,16,28,34,BONE); poly(d,[(14,30),(26,30),(24,40),(16,40)],(168,170,96))
        ell(d,14,22,19,28,INK); ell(d,21,22,26,28,INK); poly(d,[(19,28),(22,28),(20,32)],INK)
        for dx in (16,19,22): line(d,(dx,34),(dx,39),INK,1)
        for i in range(4): d.arc([26+i*4,24,38+i*4,40],300,90,fill=BONE+(255,),width=2)
        seg(d,(8,42),(30,38),3,BONE); ell(d,6,39,11,44,BONE); ell(d,28,35,33,40,BONE)
    elif name=="chains":
        for cx in (12,24,36):
            for i in range(6):
                y=2+i*8; x=cx+(2 if i%2 else -2)
                d.ellipse([x-4,y,x+4,y+8],outline=(96,106,74,255),width=2)
            poly(d,[(cx-3,46),(cx+3,46),(cx,40)],GOLD)
    elif name=="torch":
        seg(d,(24,46),(22,22),5,"#4A3520"); seg(d,(22,24),(18,14),3,"#5E4A2E"); seg(d,(22,24),(27,13),3,"#5E4A2E")
        poly(d,[(15,20),(19,6),(24,0),(29,7),(32,20),(27,26),(19,26)],GOLD)
        poly(d,[(19,20),(22,10),(25,16),(27,21),(23,25)],BONE_L)
        poly(d,[(21,22),(24,15),(26,22)],BLOOD)
        rect(d,18,24,28,28,"#2E2416")
    elif name=="meja_sita":
        rect(d,4,26,44,32,"#5E4A2E"); rect(d,7,32,11,45,"#3E3018"); rect(d,37,32,41,45,"#3E3018")
        seg(d,(24,26),(24,10),3,GOLD); seg(d,(10,12),(38,12),2,GOLD)
        for x in (10,38):
            line(d,(x,12),(x-6,22),GOLD,1); line(d,(x,12),(x+6,22),GOLD,1)
            poly(d,[(x-8,22),(x+8,22),(x+5,27),(x-5,27)],GOLD)
        ell(d,21,6,27,12,BLOOD); rect(d,30,20,40,26,BONE); ell(d,33,21,37,25,BLOOD)
    elif name=="lemari_arsip":
        rect(d,10,4,38,46,"#4A3A22"); rect(d,10,4,22,46,"#5E4A2E")
        for y in (12,22,32):
            rect(d,13,y,35,y+7,"#2E2416")
            for x in range(15,34,4): rect(d,x,y+1,x+2,y+6,random.Random(x+y).choice(["#6E2430","#46543A","#8A7656","#37402E"]))
        line(d,(24,4),(24,46),INK,2); ell(d,20,24,23,27,GOLD); ell(d,25,24,28,27,GOLD)
    elif name=="rak_arsip":
        rect(d,5,5,43,46,"#3E3018")
        for y in (8,20,32):
            rect(d,7,y,41,y+10,"#1E180E")
            x=8
            rnd=random.Random(y)
            while x<38:
                w=rnd.randint(3,5); rect(d,x,y+1,x+w,y+9,rnd.choice(["#6E2430","#46543A","#8A7656","#54604A","#7E4250"])); x+=w+1
            rect(d,5,y+10,43,y+12,"#5E4A2E")
        rect(d,32,21,40,29,BONE); ell(d,34,23,38,27,BLOOD)
    elif name=="jendela_jeruji":
        rect(d,8,3,40,45,"#243028"); rect(d,11,6,37,42,"#16221A")
        ell(d,28,9,36,17,BONE); ell(d,25,8,32,15,"#16221A")  # bulan sabit
        for x in (14,20,26,32): rect(d,x,4,x+2,44,"#0E120C"); rect(d,x,4,x,44,MOSS)
        rect(d,8,22,40,25,"#0E120C")
        poly(d,[(8,45),(16,36),(24,45)],MOSS_D); poly(d,[(26,45),(34,38),(40,45)],MOSS_D)
    return quant(im,30).resize((96,96),Image.NEAREST)

def sumur_tex():
    im=Image.new("RGBA",(64,64),(0,0,0,0)); d=ImageDraw.Draw(im,"RGBA")
    poly(d,[(8,22),(32,6),(56,22),(50,26),(32,14),(14,26)],"#3E3018")
    poly(d,[(8,22),(32,6),(32,14),(14,26)],"#5E4A2E")
    rect(d,13,24,17,44,"#4A3A22"); rect(d,47,24,51,44,"#4A3A22")
    seg(d,(15,30),(49,30),4,"#5E4A2E")
    for i in range(4): d.ellipse([29,30+i*4,35,35+i*4],outline=(140,150,110,255),width=1)
    poly(d,[(26,46),(38,46),(36,56),(28,56)],"#486052"); ell(d,26,43,38,49,MOSS_L)
    poly(d,[(10,58),(14,44),(50,44),(54,58)],"#54604A")
    poly(d,[(10,58),(14,44),(26,44),(26,58)],"#6E7E58")
    ell(d,16,46,48,54,"#101812"); ell(d,22,48,42,52,"#2E4A3A")
    for x in range(14,52,9): line(d,(x,52),(x,58),INK,1)
    return quant(im,30).resize((128,128),Image.NEAREST)

def title_bg():
    im=Image.new("RGBA",(320,180),(8,10,6,255)); d=ImageDraw.Draw(im,"RGBA")
    rnd=random.Random(146)
    # tembok bata busuk
    for row in range(9):
        off=18 if row%2 else 0
        for x in range(-36,320,36):
            tone=rnd.choice([(30,38,24),(38,46,28),(26,34,20),(44,50,32)])
            rect(d,x+off,row*16,x+off+34,row*16+14,tone)
    rect(d,0,140,320,180,(18,22,14))
    for x in range(0,320,40): line(d,(160+(x-160)*0.35,140),(x,180),INK,2)
    # lengkung tarot raksasa + mata berlian
    d.line([(30,180),(30,60),(90,18),(160,4),(230,18),(290,60),(290,180)],fill=BONE+(255,),width=2)
    d.line([(42,180),(42,66),(96,28),(160,15),(224,28),(278,66),(278,180)],fill=MOSS+(255,),width=1)
    poly(d,[(160,16),(176,32),(160,48),(144,32)],BLOOD); ell(d,154,26,166,38,BONE_L); ell(d,157,29,163,35,INK)
    # jeruji siluet
    for x in range(52,276,18): rect(d,x,44,x+3,140,(10,12,8))
    # boss besar tengah belakang, party kecil depan (komposisi artstyle)
    poly(d,[(128,140),(136,84),(184,84),(192,140)],(52,14,18))
    poly(d,[(136,84),(152,84),(150,140),(128,140)],(84,24,32))
    ell(d,148,58,172,84,(150,120,84))
    for i in range(5):
        x=142+i*9; poly(d,[(x,60),(x+4,42-(6 if i==2 else 0)),(x+8,60)],(52,64,32))
    ell(d,152,68,158,74,INK); ell(d,163,68,169,74,INK); line(d,(154,79),(167,79),INK,2)
    seg(d,(188,92),(208,126),4,(140,150,110))
    for i in range(5): d.ellipse([202+i*3,118+i*5,210+i*3,126+i*5],outline=(168,170,96,255),width=1)
    # party kecil siluet + lentera
    for cx,col in ((86,(52,58,36)),(112,(38,46,30)),(214,(58,52,38)),(238,(44,50,34))):
        poly(d,[(cx-9,158),(cx-6,128),(cx+6,128),(cx+9,158)],col)
        ell(d,cx-5,114,cx+5,126,(176,138,94))
        poly(d,[(cx-10,116),(cx+10,116),(cx+6,110),(cx-6,110)],(24,20,12))
    rect(d,96,132,104,144,GOLD); ell(d,92,128,108,148,(201,168,58))
    # kabut dither bawah + bara
    for i in range(260):
        x,y=rnd.randint(0,319),rnd.randint(132,179)
        if (x+y)%2==0: rect(d,x,y,x+1,y,(52,64,40))
    for i in range(24):
        x,y=rnd.randint(20,300),rnd.randint(70,150); rect(d,x,y,x+1,y+1,GOLD if i%3 else BLOOD)
    return quant(im,40).resize((1280,720),Image.NEAREST)

# ---------------------------------------------------------------- mask
# urutan limb per kind = _limb_defs di main.gd (indeks -> R=(i+1)*24)
LIMBS = {
 "guard":["kepala","torso","tangan_kanan","tangan_kiri","kaki_kanan","kaki_kiri","gelang_kunci"],
 "cultist":["kepala","torso","tangan_kanan","tangan_kiri","kaki_kanan","kaki_kiri","lentera_lilin"],
 "boss":["kepala","torso","tangan_kanan","tangan_kiri","kaki_kanan","kaki_kiri","topeng"],
 "sipir":["kepala","torso","tangan_kanan","tangan_kiri","kaki_kanan","kaki_kiri","perisai","rantai_borgol"],
 "sipir_isolasi":["kepala","torso","tangan_kanan","tangan_kiri","kaki_kanan","kaki_kiri","perisai","rantai_borgol"],
 "wraith":["kepala","torso","tangan_kanan","tangan_kiri","kaki_kanan","kaki_kiri","sayap_kabut","panji"],
 "sela_wraith":["kepala","torso","tangan_kanan","tangan_kiri","kaki_kanan","kaki_kiri","rantai","kerudung"],
 "sipir_sumur":["kepala","torso","tangan_kanan","tangan_kiri","kaki_kanan","kaki_kiri","ember_sumur","rantai_basah"],
 "penakar":["kepala","torso","tangan_kanan","tangan_kiri","kaki_kanan","kaki_kiri","rahang_ukur","gulungan_rantai"],
 "dog":["kepala","rahang","torso","kaki_depan_kanan","kaki_depan_kiri","kaki_belakang_kanan","kaki_belakang_kiri","ekor_sengat"],
}
LIMBS["guard_elite"]=LIMBS["guard"]; LIMBS["cultist_elite"]=LIMBS["cultist"]; LIMBS["dog_elite"]=LIMBS["dog"]
SHEET = {k:k for k in LIMBS}
SHEET.update({"guard_elite":"guard","cultist_elite":"cultist","dog_elite":"dog"})
SH = {"guard":19,"cultist":15,"boss":24,"wraith":16,"sela_wraith":14,"sipir":19,
      "sipir_isolasi":18,"sipir_sumur":20,"penakar":17}
# zona special (cx,cy,rx,ry) dalam frame 96x128, prioritas di atas anggota dasar
SPECIAL = {
 "guard":{"gelang_kunci":(24,90,11,13)},
 "cultist":{"lentera_lilin":(76,88,12,16)},
 "boss":{"topeng":(52,22,10,13)},
 "sipir":{"perisai":(18,62,10,24),"rantai_borgol":(76,90,11,14)},
 "sipir_isolasi":{"perisai":(18,62,10,24),"rantai_borgol":(76,90,11,14)},
 "wraith":{"sayap_kabut":(20,62,10,30),"panji":(78,62,10,30)},
 "sela_wraith":{"rantai":(24,92,12,16),"kerudung":(54,20,9,13)},
 "sipir_sumur":{"ember_sumur":(78,92,12,15),"rantai_basah":(25,50,11,16)},
 "penakar":{"rahang_ukur":(72,84,13,17),"gulungan_rantai":(25,50,11,16)},
}
POSE_LEAN = {18:0,19:-3,20:-5,21:6,22:4,23:2,24:-4,25:-7,26:-2,27:0}

def dist_seg(px,py,a,b):
    ax,ay=a; bx,by=b; dx,dy=bx-ax,by-ay
    t=0 if dx*dx+dy*dy==0 else max(0,min(1,((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy)))
    return math.hypot(px-(ax+t*dx),py-(ay+t*dy))

def arm_points(kind, idx, cx, sy, sh):
    pose={18:"stance",19:"windup",20:"windup2",21:"contact",22:"contact2",23:"recover",24:"hit",25:"hit2",26:"death",27:"death3"}.get(idx,"idle")
    pts={}
    for sgn in (-1,1):
        shoulder=(cx+sgn*(sh-2),sy+6)
        if pose in ("death","death3"): elbow=(cx+sgn*(sh+8),sy+26); hand=(cx+sgn*(sh+12),112)
        elif pose in ("windup","windup2") and sgn==1: elbow=(cx+sh+11,sy+2); hand=(cx+sh+6,sy-(14 if pose=="windup2" else 7))
        elif pose=="contact" and sgn==1: elbow=(cx+sh+14,sy+18); hand=(cx+sh+24,sy+30)
        elif pose=="contact2" and sgn==1: elbow=(cx+sh+15,sy+28); hand=(cx+sh+19,sy+44)
        elif pose=="recover" and sgn==1: elbow=(cx+sh+10,sy+24); hand=(cx+sh+14,sy+36)
        elif pose in ("hit","hit2"): elbow=(cx+sgn*(sh+12),sy+14); hand=(cx+sgn*(sh+15),sy+(0 if pose=="hit" else -6))
        elif 1<=idx<=8: hand=(cx+(16 if sgn>0 else -12),sy+34); elbow=(cx+(8 if sgn>0 else -8),sy+22)
        else: hand=(cx+sgn*(sh+7),sy+36); elbow=(cx+sgn*(sh+8),sy+20)
        pts[sgn]=(shoulder,elbow,hand)
    return pts

def classify_biped(kind, idx, x, y):
    sh = SH[SHEET[kind]]; lean = POSE_LEAN.get(idx,0); cx = 48+lean
    drop = {26:16,27:34}.get(idx,0); top = 14+drop+(3 if idx in (20,25) else 0); sy = top+24
    # bayangan/kolam darah lantai bukan anggota
    if y >= 116 and (x < cx-20 or x > cx+20): return None
    if y >= 121: return None
    # special dulu (prop/perisai/topeng persis di tempatnya)
    for lid,(sx,syy,rx,ry) in SPECIAL.get(kind,SPECIAL.get(SHEET[kind],{})).items():
        if ((x-(sx+lean))/rx)**2 + ((y-syy)/ry)**2 <= 1.0:
            return lid
    if y < top+26 and abs(x-cx) <= 15: return "kepala"
    arms = arm_points(kind,idx,cx,sy,sh)
    dl = min(dist_seg(x,y,arms[-1][0],arms[-1][1]), dist_seg(x,y,arms[-1][1],arms[-1][2]))
    dr = min(dist_seg(x,y,arms[1][0],arms[1][1]), dist_seg(x,y,arms[1][1],arms[1][2]))
    torso_core = abs(x-cx) <= sh-3 and sy-2 <= y <= 96
    if not torso_core:
        if dl <= 8 and dl <= dr: return "tangan_kanan"   # kanan musuh = kiri layar
        if dr <= 8: return "tangan_kiri"
    if y >= 92:
        if abs(x-cx) <= sh+4 and y < 100: return "torso"  # hem jubah
        return "kaki_kanan" if x < cx else "kaki_kiri"
    if x < cx-sh-6: return "tangan_kanan"
    if x > cx+sh+6: return "tangan_kiri"
    return "torso"

def classify_dog(idx, x, y):
    lean = {19:-3,21:7,22:5,24:-5,25:-8}.get(idx,0); cx = 48+lean
    if y >= 114: return None  # bayangan/kolam
    if x < cx-24 and y < 78: return "ekor_sengat"
    if x >= cx+30 and y >= 56: return "rahang"
    if x >= cx+14 and y < 74: return "kepala"
    if y >= 90:
        if x >= cx+18: return "kaki_depan_kiri" if x >= cx+27 else "kaki_depan_kanan"
        return "kaki_belakang_kiri" if x >= cx-13 else "kaki_belakang_kanan"
    return "torso"

def make_mask(kind):
    sheet = Image.open(os.path.join(ART, SHEET[kind]+"_v145_sheet.png")).convert("RGBA")
    out = Image.new("RGBA",(2688,128),(0,0,0,0)); px = out.load(); sp = sheet.load()
    limbs = LIMBS[kind]; cover = {}
    for idx in range(28):
        for y in range(128):
            for x in range(96):
                if sp[idx*96+x,y][3] < 128: continue
                lid = classify_dog(idx,x,y) if SHEET[kind]=="dog" else classify_biped(kind,idx,x,y)
                if lid is None or lid not in limbs: continue
                i = limbs.index(lid)
                px[idx*96+x,y] = ((i+1)*24, 0, 0, 255)
                if idx==18: cover[lid]=cover.get(lid,0)+1
    out.save(os.path.join(MASK, kind+"_battle_mask.png"))
    return cover

# ---------------------------------------------------------------- main
def font(sz):
    try: return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",sz)
    except Exception: return ImageFont.load_default()

def main():
    qa = {"portraits":{},"env":{},"mask_cover18":{}}
    # portrait: semua kind x netral/waspada/lelah (guard+prisoner kini ikut)
    for kind in KINDS:
        for expr,suf in (("",""),("waspada","_waspada"),("lelah","_lelah")):
            im = portrait(kind,expr)
            im.save(os.path.join(ART, kind+"_portrait"+suf+".png"))
            cols = len(set(im.convert("RGB").getdata()))
            qa["portraits"][kind+suf] = {"size":im.size,"colors":cols}
        print(kind,"portrait x3 ok")
    # environment
    stone_tex(True).save(os.path.join(ART,"wall_stone.png"))
    stone_tex(False).save(os.path.join(ART,"floor_stone.png"))
    for n in ("altar","barrel","bed","bones","chains","crate","torch","meja_sita","lemari_arsip","jendela_jeruji","rak_arsip"):
        prop_tex(n).save(os.path.join(ART,n+".png")); qa["env"][n]=[96,96]
    sumur_tex().save(os.path.join(ART,"sumur.png")); qa["env"]["sumur"]=[128,128]
    title_bg().save(os.path.join(ART,"title_bg.png")); qa["env"]["title_bg"]=[1280,720]
    qa["env"]["wall_stone"]=[256,256]; qa["env"]["floor_stone"]=[256,256]
    print("environment ok")
    # mask geometri sheet baru
    for kind in LIMBS:
        qa["mask_cover18"][kind] = make_mask(kind)
        print(kind,"mask 2688x128 ok",qa["mask_cover18"][kind])
    # contact sheet portrait
    kinds=list(KINDS); cols=6; rows=(len(kinds)+cols-1)//cols
    sheet=Image.new("RGBA",(cols*144,rows*196),(10,14,8,255)); d=ImageDraw.Draw(sheet)
    for i,k in enumerate(kinds):
        im=Image.open(os.path.join(ART,k+"_portrait.png")).resize((144,180),Image.NEAREST)
        x,y=(i%cols)*144,(i//cols)*196; sheet.alpha_composite(im,(x,y))
        d.text((x+6,y+182),k.upper(),fill=(236,226,196),font=font(13))
    sheet.save(os.path.join(QC,"portrait-party-npc-boss-v146.png"))
    # ekspresi party
    sheet=Image.new("RGBA",(4*3*120,170),(10,14,8,255)); d=ImageDraw.Draw(sheet)
    for ci,k in enumerate(("hero","sela","bram","garam")):
        for ei,suf in enumerate(("", "_waspada","_lelah")):
            im=Image.open(os.path.join(ART,k+"_portrait"+suf+".png")).resize((112,140),Image.NEAREST)
            sheet.alpha_composite(im,((ci*3+ei)*120+4,4))
            d.text(((ci*3+ei)*120+8,148),(k+suf).upper(),fill=(236,226,196),font=font(11))
    sheet.save(os.path.join(QC,"portrait-ekspresi-party-v146.png"))
    # contact environment
    names=["floor_stone","wall_stone","altar","barrel","bed","bones","chains","crate","torch","meja_sita","lemari_arsip","jendela_jeruji","rak_arsip","sumur"]
    sheet=Image.new("RGBA",(7*140,2*160),(10,14,8,255)); d=ImageDraw.Draw(sheet)
    for i,n in enumerate(names):
        im=Image.open(os.path.join(ART,n+".png")).convert("RGBA").resize((128,128),Image.NEAREST)
        x,y=(i%7)*140,(i//7)*160; sheet.alpha_composite(im,(x+6,y+4))
        d.text((x+8,y+138),n.upper(),fill=(236,226,196),font=font(12))
    sheet.save(os.path.join(QC,"environment-v146.png"))
    # GIF highlight limb geometri sheet: terang terpilih, redup sisanya
    gif=[]
    for kind in ("guard","boss","dog"):
        sheet_im=Image.open(os.path.join(ART,SHEET[kind]+"_v145_sheet.png")).convert("RGBA").crop((18*96,0,19*96,128))
        mask=Image.open(os.path.join(MASK,kind+"_battle_mask.png")).convert("RGBA").crop((18*96,0,19*96,128))
        for li,lid in enumerate(LIMBS[kind]):
            canvas=Image.new("RGBA",(520,300),(14,18,10,255)); gd=ImageDraw.Draw(canvas)
            gd.text((18,12),"HIGHLIGHT LIMB v146 — "+kind.upper(),fill=(236,226,196),font=font(20))
            gd.text((18,258),lid.upper()+" terang, sisanya redup (tanpa bulat)",fill=(201,168,58),font=font(17))
            base=sheet_im.resize((192,256),Image.NEAREST)
            dim=Image.new("RGBA",(96,128),(0,0,0,0)); bright=Image.new("RGBA",(96,128),(0,0,0,0))
            mp=mask.load()
            for yy in range(128):
                for xx in range(96):
                    r,g,b,a=mp[xx,yy]
                    if a<128: continue
                    idx=int(round(r/24))-1
                    if idx==li: bright.putpixel((xx,yy),(255,196,84,150))
                    else: dim.putpixel((xx,yy),(4,4,8,120))
            canvas.alpha_composite(base,(170,36))
            canvas.alpha_composite(dim.resize((192,256),Image.NEAREST),(170,36))
            canvas.alpha_composite(bright.resize((192,256),Image.NEAREST),(170,36))
            gif.append(canvas.convert("RGB"))
    gif[0].save(os.path.join(QC,"highlight-limb-geometri-v146.gif"),save_all=True,append_images=gif[1:],duration=420,loop=0)
    json.dump(qa,open(os.path.join(QC,"qa-v146.json"),"w"),indent=1)
    print("QC v146 ok")

if __name__=="__main__":
    main()
