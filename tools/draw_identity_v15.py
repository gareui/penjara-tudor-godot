#!/usr/bin/env python3
"""Penjara Tudor v15: pixel identity redesign.

Klein verdict v14: cartoon, no identity.  Direction (his reference, style
only, nothing copied): tall slim pixel figure ~7 heads, firm silhouette,
long layered coat, chest accent/brooch, slim trousers, pointed shoes,
front/side/back all readable.  Every actor gets ORIGINAL Tudor identity:
silhouette + layered clothing + signature accent + accessory.
Frame-by-frame sheets keep v14 layout/dimensions so gameplay is untouched.
"""
import importlib.util, json, math, os, random
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("v14", os.path.join(ROOT, "tools", "draw_from_zero_v14.py"))
v14 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v14)
Pen, C, shade = v14.Pen, v14.C, v14.shade
INK, BONE, BONE_D, AMBER, AMBER_L = v14.INK, v14.BONE, v14.BONE_D, v14.AMBER, v14.AMBER_L
BLOOD, BLOOD_L, MOSS, IRON, IRON_D = v14.BLOOD, v14.BLOOD_L, v14.MOSS, v14.IRON, v14.IRON_D
GHOST, GHOST_D = v14.GHOST, v14.GHOST_D
ART, PISKEL = v14.ART, v14.PISKEL

# identity: coat tones, inner vest, trim/accent, hair, pants, skin, gear, coat_len
ID = {
 "hero":    dict(coat=(96,66,44),  vest=(52,40,34),  trim=BLOOD,   accent=AMBER,  hair=(38,28,20),  pants=(46,44,50), skin=(204,160,120), gear="rifle",  clen=0.74, bulk=1.0),
 "sela":    dict(coat=(76,60,88),  vest=(44,36,56),  trim=AMBER,   accent=AMBER_L,hair=(34,26,42),  pants=(44,38,54), skin=(212,192,168), gear="chain",  clen=0.78, bulk=0.92),
 "guard":   dict(coat=(66,70,80),  vest=(40,42,50),  trim=AMBER,   accent=AMBER_L,hair=IRON_D,      pants=(40,42,48), skin=(172,126,92),  gear="club",   clen=0.70, bulk=1.08),
 "prisoner":dict(coat=(116,102,82),vest=(84,72,56),  trim=BONE_D,  accent=MOSS,   hair=(40,32,24),  pants=(88,78,62), skin=(178,134,98),  gear="shackle",clen=0.62, bulk=0.94),
 "cultist": dict(coat=(98,36,40),  vest=(56,22,26),  trim=AMBER,   accent=AMBER_L,hair=(44,18,20),  pants=(38,24,28), skin=(212,192,168), gear="candle", clen=0.80, bulk=0.96),
 "boss":    dict(coat=(50,44,60),  vest=(30,26,38),  trim=BLOOD_L, accent=AMBER,  hair=BONE,        pants=(34,32,42), skin=(172,126,92),  gear="sword",  clen=0.82, bulk=1.18),
 "sipir":   dict(coat=(84,88,98),  vest=(52,56,64),  trim=BLOOD,   accent=AMBER,  hair=IRON,        pants=(44,46,54), skin=(172,126,92),  gear="shield", clen=0.68, bulk=1.14),
 "wraith":  dict(coat=(68,76,104), vest=(38,44,68),  trim=GHOST,   accent=AMBER_L,hair=GHOST_D,     pants=(38,44,68), skin=GHOST,         gear="banner", clen=0.84, bulk=1.0),
 "sela_wraith":dict(coat=(98,104,134),vest=(58,64,92),trim=GHOST,  accent=GHOST,  hair=(124,132,162),pants=(54,60,90), skin=GHOST,        gear="chain",  clen=0.82, bulk=0.92),
}

def gear(p, name, hx, hy, ang, s, dirn):
    """Weapon/prop in right hand, slim elegant shapes. ang 0=down."""
    g = ID[name]["gear"]
    dx, dy = math.sin(ang)*dirn, math.cos(ang)
    def pt(t, side=0): return (hx+dx*t*s-dy*side*s*dirn, hy+dy*t*s+dx*side*s*dirn)
    if g == "rifle":
        p.limb(*pt(-9), *pt(17), max(2,int(2.6*s)), (70,46,28))
        p.limb(*pt(3), *pt(21), max(1,int(1.8*s)), IRON_D)
        p.rect(pt(19)[0]-1, pt(19)[1]-1, 2.6*s, 2.6*s, IRON)
        p.poly([pt(-11,2.6), pt(-4,2.6), pt(-5,-1.4), pt(-10,-1.4)], (96,64,38,255))  # stock
        p.rect(pt(6)[0]-1.4*s, pt(6)[1], 2.8*s, 2*s, AMBER)  # brass band
    elif g == "club":
        p.limb(*pt(-4), *pt(13), max(2,int(3*s)), (88,62,38))
        ex, ey = pt(16); p.ell(ex-3.4*s, ey-4.4*s, 6.8*s, 8.8*s, (110,80,46,255))
        for a in range(5):
            q = pt(13+(a % 2)*4.4, -2.6+a*1.3); p.rect(q[0], q[1], 1.8*s, 1.8*s, IRON)
        p.line([pt(2,-2), pt(2,2)], BLOOD, max(1,int(1.6*s)))
    elif g == "sword":
        p.limb(*pt(-5), *pt(2), max(2,int(2.4*s)), (36,28,20))
        p.limb(*pt(2,-4.6), *pt(2,4.6), max(1,int(1.8*s)), AMBER)
        p.poly([pt(2,-1.7), pt(26,0), pt(2,1.7)], IRON)
        p.line([pt(3,0), pt(24,0)], (214,218,224,255), 1)
        ex, ey = pt(-6); p.ell(ex-1.8*s, ey-1.8*s, 3.6*s, 3.6*s, BLOOD_L)
    elif g == "candle":
        ex, ey = pt(8)
        p.line([pt(0), (ex, ey-6*s)], INK, 1)
        p.poly([(ex-3.6*s,ey-5*s),(ex+3.6*s,ey-5*s),(ex+2.6*s,ey-2*s),(ex-2.6*s,ey-2*s)], IRON_D)
        p.rect(ex-3*s, ey-2*s, 6*s, 8*s, IRON_D); p.rect(ex-1.6*s, ey, 3.2*s, 5*s, BONE)
        p.ell(ex-1.6*s, ey-4.6*s, 3.2*s, 4.4*s, AMBER_L)
        p.ell(ex-0.8*s, ey-3.6*s, 1.6*s, 2.4*s, (255,242,205,255))
    elif g == "chain":
        for i in range(7):
            q = pt(2+i*3.1, math.sin(i*1.5)*2.0)
            p.ell(q[0]-1.5*s, q[1]-1.5*s, 3*s, 3*s, IRON if i % 2 else IRON_D)
        ex, ey = pt(24); p.ell(ex-2.8*s, ey-2.8*s, 5.6*s, 5.6*s, IRON_D)
        p.ell(ex-1.3*s, ey-1.3*s, 2.6*s, 2.6*s, INK)
        p.rect(ex-0.8*s, ey-4.6*s, 1.6*s, 2.4*s, AMBER)
    elif g == "shield":
        ex, ey = pt(9)
        p.poly([(ex-7.4*s,ey-11*s),(ex+7.4*s,ey-11*s),(ex+6.4*s,ey+4*s),(ex,ey+13*s),(ex-6.4*s,ey+4*s)], IRON_D)
        p.poly([(ex-5.4*s,ey-9*s),(ex+5.4*s,ey-9*s),(ex+4.6*s,ey+3*s),(ex,ey+10*s),(ex-4.6*s,ey+3*s)], IRON)
        p.poly([(ex-5.4*s,ey-9*s),(ex,ey-9*s),(ex-1*s,ey+8*s),(ex-4.6*s,ey+3*s)], shade(IRON,1.22))
        p.ell(ex-2.2*s, ey-3.4*s, 4.4*s, 4.4*s, AMBER)
        p.line([(ex-5.4*s,ey-9*s),(ex+5.4*s,ey-9*s)], BLOOD, max(1,int(1.8*s)))
    elif g == "banner":
        p.limb(*pt(-10), *pt(21), max(1,int(1.8*s)), (50,38,28))
        ex, ey = pt(19)
        p.poly([(ex,ey),(ex+14*s*dirn,ey+2.6*s),(ex+11*s*dirn,ey+14*s),(ex,ey+11*s)], BLOOD)
        p.poly([(ex,ey),(ex+7*s*dirn,ey+1.4*s),(ex+6*s*dirn,ey+12*s),(ex,ey+11*s)], BLOOD_L)
        p.ell(ex+4.4*s*dirn-2*s, ey+4.4*s, 4*s, 4*s, AMBER)
    elif g == "shackle":
        ex, ey = pt(5); p.ell(ex-2.8*s, ey-2.8*s, 5.6*s, 5.6*s, IRON_D)
        p.ell(ex-1.3*s, ey-1.3*s, 2.6*s, 2.6*s, INK)
        for i in range(4):
            q = pt(8.4+i*3.0, 1); p.ell(q[0]-1.3*s, q[1]-1.3*s, 2.6*s, 2.6*s, IRON)

def humanoid(name, w, h, pose, dirn="down", detail=1):
    """Slim tall figure. Canvas h=96 units: head ~13, coat to ~74, legs long."""
    sp = ID[name]; p = Pen(w, h); s = h/96.0; bulk = sp["bulk"]
    side = dirn in ("left", "right"); f = 1 if dirn != "left" else -1
    cx = w/2 + pose.get("lean", 0)*5*s
    ground = h - 2.5*s
    crouch = pose.get("crouch", 0)*9*s
    hip_y = ground - 40*s + crouch          # long legs
    sho_y = hip_y - 33*s                    # long torso
    head_h = 13.5*s; head_w = 10.5*s*(1.06 if name == "boss" else 1.0)
    head_top = sho_y - head_h - 2.5*s + pose.get("breathe", 0)*1.0*s
    swing, armsw = pose.get("leg", 0), pose.get("arm", 0)
    coat, vest, trim, accent = C(sp["coat"]), C(sp["vest"]), C(sp["trim"]), C(sp["accent"])
    pants, skin, hair = C(sp["pants"]), C(sp["skin"]), C(sp["hair"])
    ghost = name in ("wraith", "sela_wraith")
    tw = 10.6*s*bulk*(0.62 if side else 1.0)     # narrow shoulders
    waist = 7.6*s*bulk*(0.66 if side else 1.0)
    hem_y = sho_y + (hip_y+16*s-sho_y)*sp["clen"]/0.74 if False else ground - (1-sp["clen"])*62*s + crouch*0.7
    hem_w = 12.4*s*bulk*(0.7 if side else 1.0)

    # ---- back pieces: wraith wings, boss cape, banner pole
    if name == "wraith":
        flap = pose.get("flap", 0)*4*s
        for sg in (-1, 1):
            p.poly([(cx,sho_y+2*s),(cx+sg*29*s,sho_y-15*s-flap),(cx+sg*24*s,sho_y+1*s),
                    (cx+sg*30*s,sho_y+9*s),(cx+sg*13*s,sho_y+17*s)], GHOST_D)
            p.poly([(cx,sho_y+3*s),(cx+sg*22*s,sho_y-9*s-flap),(cx+sg*11*s,sho_y+13*s)], shade(GHOST_D,1.32))
    if name == "boss":
        sway = armsw*3*s
        p.poly([(cx-tw,sho_y),(cx+tw,sho_y),(cx+hem_w+3*s,ground-3*s+sway*0.2),
                (cx+5*s,ground-9*s),(cx-3*s,ground-2*s),(cx-hem_w-3*s,ground-7*s)], (42,20,26,255))

    # ---- legs: slim trousers + pointed shoes (ghost: tattered tail)
    if ghost:
        wave = swing*3*s
        pts = [(cx-9.5*s,hip_y),(cx+9.5*s,hip_y),(cx+8*s,ground-13*s)]
        for i in range(5):
            pts.append((cx+8*s-i*4*s, ground-(3 if i % 2 else 11)*s+(wave if i % 2 else -wave)*0.4))
        pts.append((cx-8*s,ground-13*s)); p.poly(pts, shade(coat,0.72))
        p.poly([(cx-9.5*s,hip_y),(cx,hip_y),(cx-2*s,ground-15*s),(cx-8*s,ground-13*s)], shade(coat,0.92))
    else:
        for i, sg in enumerate((-1, 1)):
            sw = swing if i == 0 else -swing
            if side:
                foot = (cx+f*sw*12*s, ground-(abs(sw)*3*s if sw > 0 else 0))
                knee = (cx+f*sw*6.4*s+(2.6*s*f if sw > 0 else 0), (hip_y+ground)/2)
                hip = (cx, hip_y)
            else:
                foot = (cx+sg*5.6*s*bulk+sw*1.8*s, ground-abs(sw)*3.6*s)
                knee = (cx+sg*5.8*s*bulk, (hip_y+ground)/2)
                hip = (cx+sg*4.2*s*bulk, hip_y)
            p.limb(*hip, *knee, max(2,int(5.2*s*bulk)), pants)
            p.limb(*knee, *foot, max(2,int(4.4*s*bulk)), shade(pants,0.84))
            # pointed shoe
            toe = 5.2*s if side else 3.4*s
            p.poly([(foot[0]-2.6*s,foot[1]-2.6*s),(foot[0]+toe,foot[1]-1.2*s),
                    (foot[0]+toe+1.2*s,foot[1]),(foot[0]-2.6*s,foot[1])], (34,27,22,255))
            p.rect(foot[0]-2.6*s, foot[1]-3.4*s, 3.4*s, 1.2*s, shade(pants,1.25))  # cuff
            if name == "prisoner": p.ell(foot[0]-2.6*s, foot[1]-5.6*s, 5.2*s, 3*s, IRON_D)

    # ---- long layered coat: shoulders -> waist -> flared hem
    p.poly([(cx-tw,sho_y),(cx+tw,sho_y),(cx+waist,hip_y-2*s),(cx+hem_w,hem_y),
            (cx+hem_w*0.45,hem_y+2.2*s),(cx-hem_w*0.45,hem_y+2.2*s),(cx-hem_w,hem_y),
            (cx-waist,hip_y-2*s)], coat)
    p.poly([(cx-tw,sho_y),(cx-1.6*s,sho_y),(cx-2.2*s,hem_y+1.6*s),(cx-hem_w,hem_y),
            (cx-waist,hip_y-2*s)], shade(coat,1.24))                    # lantern-lit left
    p.poly([(cx+tw*0.5,sho_y),(cx+tw,sho_y),(cx+waist,hip_y-2*s),(cx+hem_w,hem_y),
            (cx+hem_w*0.45,hem_y+2.2*s)], shade(coat,0.7))              # shadow right
    # coat front opening: vest triangle + shirt accent (front only)
    if dirn == "down":
        p.poly([(cx-4.6*s,sho_y+1*s),(cx+4.6*s,sho_y+1*s),(cx+2.6*s,hip_y-3*s),(cx-2.6*s,hip_y-3*s)], vest)
        p.poly([(cx-2.4*s,sho_y+1*s),(cx+2.4*s,sho_y+1*s),(cx,sho_y+9*s)], shade(skin,1.02))  # chest V
        # lapels
        p.poly([(cx-4.6*s,sho_y+1*s),(cx-8.6*s,sho_y+2*s),(cx-5.4*s,sho_y+13*s),(cx-2.8*s,sho_y+10*s)], shade(coat,1.34))
        p.poly([(cx+4.6*s,sho_y+1*s),(cx+8.6*s,sho_y+2*s),(cx+5.4*s,sho_y+13*s),(cx+2.8*s,sho_y+10*s)], shade(coat,0.86))
        # centre placket + brass buttons below belt
        p.line([(cx,hip_y-2*s),(cx,hem_y)], shade(coat,0.62), max(1,int(1.4*s)))
        for i in range(3): p.rect(cx-0.9*s, hip_y+(3+i*6)*s, 1.8*s, 1.8*s, accent)
        # pocket flaps
        for sg in (-1, 1):
            p.poly([(cx+sg*waist*0.62,hip_y+1*s),(cx+sg*(waist+2.6*s),hip_y+1*s),
                    (cx+sg*(waist+2.2*s),hip_y+4.6*s),(cx+sg*waist*0.66,hip_y+4.6*s)], shade(coat,0.82))
    elif side:
        # side: coat front edge + back tail, vest sliver at chest
        p.poly([(cx+f*tw*0.7,sho_y+1*s),(cx+f*(tw+1.6*s),sho_y+6*s),(cx+f*waist,hip_y),
                (cx+f*hem_w*0.8,hem_y)], shade(coat,1.18))
        p.poly([(cx-f*tw*0.8,sho_y+2*s),(cx-f*(hem_w+2.4*s),hem_y+3*s),(cx-f*hem_w*0.5,hem_y)], shade(coat,0.66))
        p.line([(cx+f*2*s,sho_y+3*s),(cx+f*3*s,hem_y-2*s)], shade(coat,0.6), max(1,int(1.3*s)))
        for i in range(3): p.rect(cx+f*2.6*s-0.8*s, sho_y+(12+i*8)*s, 1.7*s, 1.7*s, accent)
    else:  # back: centre seam, vent, belt back, diagonal strap for hero
        p.line([(cx,sho_y+2*s),(cx,hem_y)], shade(coat,0.6), max(1,int(1.4*s)))
        p.poly([(cx-1.8*s,hem_y),(cx+1.8*s,hem_y),(cx,hem_y-11*s)], shade(coat,0.55))  # vent
        if name == "hero":
            p.limb(cx-8*s, sho_y+2*s, cx+7.6*s, hip_y-2*s, max(2,int(2.6*s)), (70,46,28))
            p.limb(cx-6*s, sho_y, cx+9*s, hip_y-5*s, max(1,int(1.7*s)), IRON_D)
        if name == "wraith":
            p.limb(cx+8*s, sho_y-8*s, cx+10*s, hem_y, max(1,int(1.7*s)), (50,38,28))
    # belt + buckle + hem trim
    p.rect(cx-waist-0.6*s, hip_y-5.4*s, (waist+0.6*s)*2, 3.2*s, (34,27,20,255))
    if dirn == "down": p.rect(cx-2.2*s, hip_y-5.4*s, 4.4*s, 3.2*s, accent)
    p.line([(cx-hem_w,hem_y-1.2*s),(cx+hem_w,hem_y-1.2*s)], trim, max(1,int(1.5*s)))
    # grime clusters (deterministic)
    rng = random.Random(hash(name) % 9999)
    for _ in range(20):
        gx = cx+rng.uniform(-tw, tw)*0.92; gy = sho_y+rng.uniform(4, max(6,(hem_y-sho_y)/s-3))*s
        p.rect(gx, gy, rng.choice((1.2,2.0))*s, rng.choice((1.2,2.6))*s, shade(coat,0.6))
    if name == "prisoner":  # torn hem + patches + chest strap
        for i in range(5):
            hx2 = cx-hem_w+i*(hem_w*2/4)
            p.poly([(hx2,hem_y),(hx2+2.8*s,hem_y),(hx2+1.4*s,hem_y+3.6*s)], shade(coat,0.8))
        if dirn == "down":
            p.rect(cx-8.4*s, sho_y+14*s, 6*s, 5.4*s, BONE_D)
            p.line([(cx-tw,sho_y+5*s),(cx+tw,hip_y-7*s)], (58,46,32,255), max(2,int(2.6*s)))
    if name == "sipir" and dirn != "up":  # breastplate over coat
        p.poly([(cx-tw+1.6*s,sho_y+2*s),(cx+tw-1.6*s,sho_y+2*s),(cx+waist-0.6*s,hip_y-6*s),
                (cx-waist+0.6*s,hip_y-6*s)], IRON)
        p.poly([(cx-tw+1.6*s,sho_y+2*s),(cx,sho_y+2*s),(cx-1.6*s,hip_y-6*s),(cx-waist+0.6*s,hip_y-6*s)], shade(IRON,1.22))
        p.line([(cx-tw+2*s,sho_y+11*s),(cx+tw-2*s,sho_y+11*s)], IRON_D, max(1,int(1.4*s)))
    if name == "guard" and dirn == "down":  # epaulettes + chest badge + key ring (his right = screen left)
        for sg in (-1, 1):
            p.poly([(cx+sg*(tw-3.4*s),sho_y-0.6*s),(cx+sg*(tw+1.6*s),sho_y+0.8*s),
                    (cx+sg*(tw+1.2*s),sho_y+3.4*s),(cx+sg*(tw-3*s),sho_y+2.6*s)], accent)
        p.rect(cx+4.6*s, sho_y+6*s, 3.4*s, 4.4*s, IRON); p.rect(cx+5.6*s, sho_y+7*s, 1.4*s, 2.4*s, BLOOD)
        for i in range(3):
            kx = cx-waist-2.6*s+i*2.8*s
            p.line([(kx,hip_y-2*s),(kx,hip_y+3.4*s)], AMBER, 1)
            p.ell(kx-1.4*s, hip_y+3.4*s, 2.8*s, 2.8*s, AMBER_L)
    # ---- chest accent / brooch per identity (front)
    if dirn == "down":
        by = sho_y+10.5*s
        if name == "hero":      # lantern brooch
            p.rect(cx-2.2*s, by-2.6*s, 4.4*s, 5.6*s, IRON_D)
            p.rect(cx-1.3*s, by-1.4*s, 2.6*s, 3.4*s, AMBER_L)
            p.ell(cx-0.7*s, by-0.8*s, 1.4*s, 2*s, (255,242,205,255))
        elif name == "sela":    # crescent brooch
            p.ell(cx-2.6*s, by-2.6*s, 5.2*s, 5.2*s, AMBER_L)
            p.ell(cx-0.6*s, by-3.2*s, 4.6*s, 4.6*s, vest)
            p.rect(cx+2.6*s, by-3.4*s, 1.6*s, 1.6*s, AMBER_L)
        elif name == "cultist": # sun emblem
            p.ell(cx-2.8*s, by-2.8*s, 5.6*s, 5.6*s, AMBER)
            p.ell(cx-1.5*s, by-1.5*s, 3*s, 3*s, BLOOD)
            for a in range(8):
                x = cx+math.cos(a*math.pi/4)*4.4*s; y = by+math.sin(a*math.pi/4)*4.4*s
                p.rect(x-0.7*s, y-0.7*s, 1.4*s, 1.4*s, AMBER)
            p.line([(cx-waist,hip_y-9*s),(cx+waist,hip_y-9*s)], AMBER, max(1,int(1.6*s)))  # sash
        elif name == "boss":    # blood medallion on chain
            p.line([(cx-4.4*s,sho_y+2*s),(cx,by-2*s)], IRON, 1)
            p.line([(cx+4.4*s,sho_y+2*s),(cx,by-2*s)], IRON, 1)
            p.ell(cx-2.8*s, by-2.8*s, 5.6*s, 6.4*s, BLOOD_L)
            p.ell(cx-1.4*s, by-1.6*s, 2.8*s, 3.4*s, (214,92,80,255))
        elif name == "sipir":
            p.ell(cx-2.2*s, by-2.2*s, 4.4*s, 4.4*s, AMBER)
            p.ell(cx-1*s, by-1*s, 2*s, 2*s, BLOOD)
        elif name == "wraith":
            p.ell(cx-2*s, by-2*s, 4*s, 4*s, GHOST)
            p.rect(cx-0.8*s, by-0.8*s, 1.6*s, 1.6*s, AMBER_L)
        elif name == "sela_wraith":
            p.ell(cx-2*s, by-2*s, 4*s, 4*s, GHOST_D)
            p.line([(cx-waist,hip_y-8*s),(cx+waist,hip_y-8*s)], IRON_D, max(1,int(1.6*s)))
        if name == "sela":      # chain belt
            for i in range(7):
                x = cx-waist+1.4*s+i*(waist*2-2.8*s)/6
                p.ell(x-1.1*s, hip_y-4.8*s, 2.2*s, 2.2*s, IRON if i % 2 else IRON_D)

    # ---- arms: slim sleeves, trim cuffs, small hands
    wang = pose.get("weapon", 0.25); raise_amt = pose.get("raise_amt", 0)
    hands = {}
    for i, sg in enumerate((-1, 1)):
        right = (sg == 1)
        sho = (cx+sg*tw*0.94, sho_y+3.4*s)
        if right and pose.get("weapon") is not None:
            hx = sho[0]+math.sin(wang)*19*s*(f if side else 1); hy = sho[1]+math.cos(wang)*19*s
            elbow = ((sho[0]+hx)/2+sg*2.4*s, (sho[1]+hy)/2+2.6*s)
        elif raise_amt:
            hx = sho[0]+sg*12*s; hy = sho[1]-17*s*raise_amt; elbow = (sho[0]+sg*9.4*s, sho[1]-4*s)
        else:
            sw = (armsw if i == 0 else -armsw)
            hx = sho[0]+sg*5.4*s+(f*sw*7.4*s if side else sw*1.8*s)
            hy = hip_y+5*s-abs(sw)*2*s
            elbow = (sho[0]+sg*5*s, (sho[1]+hy)/2)
        p.limb(*sho, *elbow, max(2,int(4.6*s*bulk)), coat)
        p.limb(*elbow, hx, hy, max(2,int(3.9*s*bulk)), shade(coat,0.9))
        # cuff trim near wrist
        cu = (elbow[0]+(hx-elbow[0])*0.78, elbow[1]+(hy-elbow[1])*0.78)
        p.line([(cu[0]-2.2*s,cu[1]),(cu[0]+2.2*s,cu[1])], trim, max(1,int(1.8*s)))
        p.ell(hx-2*s, hy-2*s, 4*s, 4.6*s, skin)
        hands[sg] = (hx, hy)
        if name == "prisoner": p.ell(hx-2.4*s, hy-2.6*s, 4.8*s, 3*s, IRON_D)
        if name == "sipir" and sg == 1:  # chain in left hand (screen right)
            for j in range(4):
                q = (hx+math.sin(j*1.3)*1.8*s, hy+3*s+j*3*s)
                p.ell(q[0]-1.3*s, q[1]-1.3*s, 2.6*s, 2.6*s, IRON if j % 2 else IRON_D)
    if pose.get("weapon") is not None:
        if name == "sipir":
            hx, hy = hands[-1]; gear(p, name, hx, hy, 0.32, s, f if side else 1)
        else:
            hx, hy = hands[1]; gear(p, name, hx, hy, wang, s, f if side else 1)
    if name == "hero" and dirn != "up":  # lantern in left hand
        hx, hy = hands[-1]
        p.line([(hx,hy),(hx,hy+2.4*s)], INK, 1)
        p.poly([(hx-3.4*s,hy+2.4*s),(hx+3.4*s,hy+2.4*s),(hx+2.6*s,hy+5*s),(hx-2.6*s,hy+5*s)], IRON_D)
        p.rect(hx-2.8*s, hy+5*s, 5.6*s, 7.4*s, IRON_D)
        p.rect(hx-1.8*s, hy+6.2*s, 3.6*s, 5*s, AMBER_L)
        p.ell(hx-0.9*s, hy+7.2*s, 1.8*s, 3*s, (255,242,205,255))

    # ---- head: small, tapered jaw, identity headgear/hair
    hx = cx+(f*1.6*s if side else 0); hy = head_top
    p.rect(hx-2.2*s, hy+head_h-2.6*s, 4.4*s, 4.4*s, shade(skin,0.88))   # neck
    if dirn == "down":
        p.poly([(hx-head_w/2,hy+3*s),(hx+head_w/2,hy+3*s),(hx+head_w*0.36,hy+head_h),
                (hx-head_w*0.36,hy+head_h)], skin)
        p.poly([(hx-head_w/2,hy+3*s),(hx-1*s,hy+3*s),(hx-1.6*s,hy+head_h),(hx-head_w*0.36,hy+head_h)], shade(skin,1.1))
        p.ell(hx-head_w/2, hy, head_w, 6.4*s, skin)
    elif side:
        p.poly([(hx-head_w*0.42,hy+2.6*s),(hx+head_w*0.34*f,hy+2.6*s),
                (hx+head_w*0.52*f,hy+head_h*0.62),(hx+head_w*0.3*f,hy+head_h),
                (hx-head_w*0.36,hy+head_h)], skin)
        p.ell(hx-head_w*0.44, hy, head_w*0.88, 6.2*s, skin)
        p.poly([(hx+head_w*0.44*f,hy+head_h*0.52),(hx+head_w*0.58*f,hy+head_h*0.66),
                (hx+head_w*0.42*f,hy+head_h*0.74)], skin)  # nose
    else:
        p.ell(hx-head_w/2, hy, head_w, head_h*0.92, shade(skin,0.92))
    if dirn != "up" and name not in ("guard","sipir","boss","wraith","sela_wraith"):
        ey = hy+head_h*0.52
        for sg in ((-1, 1) if not side else (1,)):
            ex = hx+(f*2.6*s if side else sg*2.7*s)
            p.rect(ex-0.8*s, ey, 1.7*s, 2.2*s, INK)
            p.line([(ex-1.5*s,ey-1.9*s),(ex+1.5*s,ey-2.1*s)], INK, max(1,int(1.1*s)))
        if not side:
            p.line([(hx,ey+2.2*s),(hx,ey+3.6*s)], shade(skin,0.72), 1)
            p.line([(hx-1.7*s,hy+head_h*0.86),(hx+1.7*s,hy+head_h*0.86)], shade(skin,0.6), max(1,int(1.1*s)))
    # headgear / hair identity
    if name == "hero":  # narrow-brim hat, red band, red scarf with tail
        p.ell(hx-head_w*0.86, hy-0.6*s, head_w*1.72, 3.4*s, shade(hair,1.18))
        p.poly([(hx-head_w*0.44,hy+1.6*s),(hx-head_w*0.34,hy-4.6*s),(hx+head_w*0.34,hy-4.6*s),
                (hx+head_w*0.44,hy+1.6*s)], shade(hair,1.3))
        p.rect(hx-head_w*0.42, hy-0.8*s, head_w*0.84, 2.2*s, BLOOD)
        p.rect(hx+head_w*0.3, hy-0.8*s, 1.8*s, 2.2*s, AMBER)  # band pin
        if dirn == "down":
            p.poly([(hx-5.4*s,hy+head_h-1.6*s),(hx+5.4*s,hy+head_h-1.6*s),(hx+2.6*s,hy+head_h+6.4*s),
                    (hx-3.4*s,hy+head_h+5*s)], BLOOD)
            p.poly([(hx-5.4*s,hy+head_h-1.6*s),(hx,hy+head_h-1.6*s),(hx-1*s,hy+head_h+5.6*s)], BLOOD_L)
        elif dirn == "up":
            p.poly([(hx-4.6*s,hy+head_h-1.6*s),(hx+4.6*s,hy+head_h-1.6*s),(hx+6.4*s,hy+head_h+11*s),
                    (hx+1.6*s,hy+head_h+9*s)], BLOOD)
        else:
            p.poly([(hx-3.4*s,hy+head_h-1.6*s),(hx+3.6*s*f,hy+head_h-1.6*s),
                    (hx-5.4*s*f,hy+head_h+8*s),(hx-7*s*f,hy+head_h+3*s)], BLOOD)
        # dark hair under hat sides
        if dirn != "up":
            p.rect(hx-head_w/2, hy+2.4*s, 1.8*s, 5.4*s, hair)
            if not side: p.rect(hx+head_w/2-1.8*s, hy+2.4*s, 1.8*s, 5.4*s, hair)
    elif name in ("sela","cultist","sela_wraith"):  # pointed hood / veil
        hd = hair
        p.poly([(hx-head_w*0.72,hy+head_h+3.4*s),(hx-head_w*0.62,hy-2.4*s),(hx+1.2*s,hy-6.2*s),
                (hx+head_w*0.62,hy-2.4*s),(hx+head_w*0.72,hy+head_h+3.4*s),
                (hx+head_w*0.44,hy+head_h*0.42),(hx-head_w*0.44,hy+head_h*0.42)], hd)
        p.poly([(hx-head_w*0.72,hy+head_h+3.4*s),(hx-head_w*0.62,hy-2.4*s),(hx-1*s,hy-4.6*s),
                (hx-head_w*0.44,hy+head_h*0.42)], shade(hd,1.34))
        if dirn != "up":
            # face inside hood opening
            p.poly([(hx-head_w*0.4,hy+2.8*s),(hx+head_w*0.4,hy+2.8*s),(hx+head_w*0.3,hy+head_h),
                    (hx-head_w*0.3,hy+head_h)], skin)
            p.ell(hx-head_w*0.4, hy+0.8*s, head_w*0.8, 5*s, skin)
            ey = hy+head_h*0.52
            for sg in ((-1, 1) if not side else (1,)):
                ex = hx+(f*2.2*s if side else sg*2.3*s)
                p.rect(ex-0.8*s, ey, 1.7*s, 2.2*s, INK)
            if not side:
                p.line([(hx-1.5*s,hy+head_h*0.86),(hx+1.5*s,hy+head_h*0.86)], shade(skin,0.6), max(1,int(1.1*s)))
            if name == "sela":  # long hair strands over chest
                for sg in (-1, 1):
                    p.poly([(hx+sg*head_w*0.42,hy+3*s),(hx+sg*head_w*0.58,hy+3*s),
                            (hx+sg*head_w*0.5,hy+head_h+9*s),(hx+sg*head_w*0.34,hy+head_h+7*s)], (46,36,52,255))
                p.ell(hx-1.7*s, hy-5.6*s, 3.4*s, 3.4*s, AMBER)  # hood jewel
            if name == "sela_wraith":  # veil
                p.poly([(hx-head_w*0.44,hy+2.2*s),(hx+head_w*0.44,hy+2.2*s),
                        (hx+head_w*0.38,hy+head_h+1.6*s),(hx-head_w*0.38,hy+head_h+1.6*s)], (198,204,224,196))
                p.rect(hx-3.2*s, ey, 1.9*s, 2.4*s, (28,32,50,255))
                p.rect(hx+1.5*s, ey, 1.9*s, 2.4*s, (28,32,50,255))
            if name == "cultist":
                p.line([(hx-head_w*0.62,hy-1*s),(hx+head_w*0.62,hy-1*s)], AMBER, max(1,int(1.4*s)))
    elif name == "guard":  # visor helm + slim red crest
        p.ell(hx-head_w*0.62, hy-2.6*s, head_w*1.24, head_h*0.78, IRON_D)
        p.ell(hx-head_w*0.62, hy-2.6*s, head_w*0.66, head_h*0.78, shade(IRON_D,1.38))
        p.rect(hx-head_w*0.66, hy+head_h*0.34, head_w*1.32, 2.2*s, IRON)
        p.poly([(hx-1.1*s,hy-2.4*s),(hx+1.1*s,hy-2.4*s),(hx+0.8*s,hy-7.4*s),(hx-0.8*s,hy-7.4*s)], BLOOD)
        if dirn != "up":
            p.rect(hx-head_w*0.46, hy+head_h*0.48, head_w*0.92, 2.6*s, INK)
            p.rect(hx-0.7*s, hy+head_h*0.48, 1.4*s, 2.6*s, IRON)
            p.poly([(hx-head_w*0.4,hy+head_h*0.78),(hx+head_w*0.4,hy+head_h*0.78),
                    (hx+head_w*0.3,hy+head_h+1.4*s),(hx-head_w*0.3,hy+head_h+1.4*s)], shade(skin,0.9))  # jaw guard skin
    elif name == "sipir":  # great helm, breath holes, red band
        p.poly([(hx-head_w*0.56,hy-3*s),(hx+head_w*0.56,hy-3*s),(hx+head_w*0.5,hy+head_h+2*s),
                (hx-head_w*0.5,hy+head_h+2*s)], IRON)
        p.poly([(hx-head_w*0.56,hy-3*s),(hx-1.2*s,hy-3*s),(hx-1.6*s,hy+head_h+2*s),
                (hx-head_w*0.5,hy+head_h+2*s)], shade(IRON,1.24))
        p.rect(hx-head_w*0.56, hy-3*s, head_w*1.12, 2.4*s, BLOOD)
        if dirn != "up":
            p.rect(hx-head_w*0.42, hy+head_h*0.42, head_w*0.84, 2.4*s, INK)
            for i in range(4): p.rect(hx-3.4*s+i*2.3*s, hy+head_h*0.68, 1.3*s, 4*s, IRON_D)
    elif name == "boss":  # bone mask + crown spikes + hair mane
        for sg in (-1, 1):  # dark mane behind mask
            p.poly([(hx+sg*head_w*0.4,hy),(hx+sg*head_w*0.78,hy+4*s),
                    (hx+sg*head_w*0.66,hy+head_h+7*s),(hx+sg*head_w*0.34,hy+head_h+4*s)], (30,26,34,255))
        p.poly([(hx-head_w*0.52,hy+1*s),(hx+head_w*0.52,hy+1*s),(hx+head_w*0.38,hy+head_h+1.6*s),
                (hx-head_w*0.38,hy+head_h+1.6*s)], BONE)
        p.poly([(hx-head_w*0.52,hy+1*s),(hx-1*s,hy+1*s),(hx-1.6*s,hy+head_h+1.6*s),
                (hx-head_w*0.38,hy+head_h+1.6*s)], shade(BONE,1.1))
        p.ell(hx-head_w*0.52, hy-1.6*s, head_w*1.04, 5.6*s, BONE)
        if dirn != "up":
            p.ell(hx-4.4*s, hy+head_h*0.34, 3.6*s, 4.8*s, INK)
            p.ell(hx+1*s, hy+head_h*0.34, 3.6*s, 4.8*s, INK)
            p.rect(hx-3.4*s, hy+head_h*0.48, 1.6*s, 2*s, BLOOD_L)
            p.rect(hx+2*s, hy+head_h*0.48, 1.6*s, 2*s, BLOOD_L)
            for i in range(5):
                p.line([(hx-3.6*s+i*1.9*s,hy+head_h*0.8),(hx-3.6*s+i*1.9*s,hy+head_h*0.8+3*s)], INK, 1)
            p.line([(hx+head_w*0.34,hy+1*s),(hx+head_w*0.14,hy+head_h*0.62)], BLOOD, max(1,int(1.5*s)))
        for i, dx in enumerate((-5.4,-1.8,1.8,5.4)):
            p.poly([(hx+dx*s-1.2*s,hy-0.6*s),(hx+dx*s+1.2*s,hy-0.6*s),
                    (hx+dx*s,hy-(6.4 if i in (1,2) else 4.8)*s)], IRON_D)
    elif name == "prisoner":  # wild hair + long beard
        for i in range(7):
            dx = -head_w/2+i*(head_w/6)
            p.poly([(hx+dx-1.6*s,hy+3*s),(hx+dx+1.6*s,hy+3*s),
                    (hx+dx+(1.8 if i % 2 else -1.8)*s,hy-(3.4+(i % 3)*2.2)*s)], hair)
        p.ell(hx-head_w/2, hy, head_w, 5.6*s, hair)
        if dirn != "up":
            p.poly([(hx-head_w*0.42,hy+head_h*0.62),(hx+head_w*0.42,hy+head_h*0.62),
                    (hx+2.2*s,hy+head_h+7.4*s),(hx-2.2*s,hy+head_h+7.4*s)], shade(hair,1.14))
            p.line([(hx-1.6*s,hy+head_h*0.8),(hx+1.6*s,hy+head_h*0.8)], shade(skin,0.55), max(1,int(1.2*s)))
    elif name == "wraith":  # hollow hood, amber eyes
        p.poly([(hx-head_w*0.74,hy+head_h+4.4*s),(hx-head_w*0.64,hy-2.6*s),(hx+1.4*s,hy-6.6*s),
                (hx+head_w*0.64,hy-2.6*s),(hx+head_w*0.74,hy+head_h+4.4*s),
                (hx+head_w*0.46,hy+head_h*0.4),(hx-head_w*0.46,hy+head_h*0.4)], GHOST_D)
        p.poly([(hx-head_w*0.74,hy+head_h+4.4*s),(hx-head_w*0.64,hy-2.6*s),(hx-1*s,hy-5*s),
                (hx-head_w*0.46,hy+head_h*0.4)], shade(GHOST_D,1.34))
        if dirn != "up":
            p.ell(hx-head_w*0.44, hy+1.4*s, head_w*0.88, head_h*0.86, (14,16,26,255))
            p.rect(hx-3.4*s, hy+head_h*0.44, 2.2*s, 2.6*s, AMBER_L)
            p.rect(hx+1.4*s, hy+head_h*0.44, 2.2*s, 2.6*s, AMBER_L)
    if pose.get("hurt"):
        p.line([(hx+head_w*0.3,hy+2*s),(hx+head_w*0.46,hy+head_h*0.8)], BLOOD, max(1,int(1.8*s)))
    p.outline()
    dead = pose.get("dead", 0)
    if dead > 0:
        small = p.im.resize((int(w*0.84), int(h*0.84)), Image.NEAREST)
        canvas = Image.new("RGBA", (w, h), (0,0,0,0))
        canvas.alpha_composite(small, (int(w*0.08), int(h*0.16)))
        p.im = canvas.rotate(-dead*80, resample=Image.NEAREST, center=(w/2, h-4*s))
    return p.im

def dog(w, h, pose, dirn="side"):
    """Slimmer prison dog: long legs, ribcage, jaw + stinger tail."""
    p = Pen(w, h); s = h/86.0
    ground = h-2.5*s; crouch = pose.get("crouch", 0)*6*s
    body_y = ground-33*s+crouch; cx = w/2+5*s
    fur, fur_d, fur_l = (72,62,56,255), (44,38,34,255), (102,90,78,255)
    swing = pose.get("leg", 0)
    wag = pose.get("arm", 0)*4*s
    tx, ty = cx+29*s, body_y-5*s
    pts = [(tx, ty)]
    for i in range(5):
        a = -0.5-i*0.42
        pts.append((tx+math.cos(a)*8.6*s*(i+1)*0.62, ty+math.sin(a)*10.6*s*(i+1)*0.62+wag*i*0.25))
    for i in range(len(pts)-1):
        p.limb(*pts[i], *pts[i+1], max(2,int((5.4-i)*s)), fur_d if i % 2 else fur)
        p.ell(pts[i+1][0]-2.7*s, pts[i+1][1]-2.7*s, 5.4*s, 5.4*s, fur_l if i % 2 else fur)
    sx, sy = pts[-1]
    p.poly([(sx-2.8*s,sy),(sx+2.8*s,sy),(sx-5.6*s,sy-10.6*s)], BONE)
    p.poly([(sx-5.6*s,sy-10.6*s),(sx-1*s,sy-2*s),(sx-3.8*s,sy-1*s)], MOSS)
    for i, (lx, ph) in enumerate(((-23,1),(-14,-1),(19,-1),(27,1))):
        sw = swing*ph; foot = (cx+lx*s+sw*7.6*s, ground-abs(sw)*3*s)
        knee = (cx+lx*s+sw*3.8*s, (body_y+ground)/2+2.6*s)
        p.limb(cx+lx*s, body_y+5*s, *knee, max(2,int(4.4*s)), fur_d)
        p.limb(*knee, *foot, max(2,int(3.5*s)), fur)
        p.poly([(foot[0]-2.6*s,foot[1]-2.2*s),(foot[0]+3.6*s,foot[1]-1*s),
                (foot[0]+4.4*s,foot[1]),(foot[0]-2.6*s,foot[1])], INK)
    p.ell(cx-33*s, body_y-12*s, 66*s, 24*s, fur)
    p.ell(cx-33*s, body_y-12*s, 38*s, 24*s, fur_l)
    p.poly([(cx-33*s,body_y+7*s),(cx+33*s,body_y+7*s),(cx+25*s,body_y+13.4*s),(cx-25*s,body_y+13.4*s)], fur_d)
    for i in range(5):
        rx = cx+(-8+i*7.6)*s; p.line([(rx,body_y-8.4*s),(rx+2.8*s,body_y+8.4*s)], BONE_D, max(1,int(1.8*s)))
    for i in range(6):
        rx = cx+(-25+i*9.6)*s; p.poly([(rx-2.8*s,body_y-10.4*s),(rx+2.8*s,body_y-10.4*s),(rx,body_y-17.6*s)], fur_d)
    open_j = pose.get("jaw", 0.25)
    hx, hy = cx-39*s, body_y-13*s+pose.get("lean", 0)*4*s
    p.poly([(hx+13*s,hy-7.4*s),(hx-6*s,hy-9.4*s),(hx-15.4*s,hy-2.8*s),(hx-12.4*s,hy+2.8*s),(hx+11*s,hy+5.4*s)], fur)
    p.poly([(hx+13*s,hy-7.4*s),(hx-6*s,hy-9.4*s),(hx-9.4*s,hy-3.8*s),(hx+9.4*s,hy-1*s)], fur_l)
    jy = hy+3.8*s+open_j*7.6*s
    p.poly([(hx+9.4*s,jy-1.8*s),(hx-13.4*s,jy+1*s),(hx-10.4*s,jy+4.6*s),(hx+7.6*s,jy+4.6*s)], fur_d)
    for i in range(5):
        tx2 = hx-(11.4-i*4.8)*s
        p.poly([(tx2,hy+1.8*s),(tx2+2.4*s,hy+1.8*s),(tx2+1.1*s,hy+6.6*s)], BONE)
        p.poly([(tx2,jy+1*s),(tx2+2.2*s,jy+1*s),(tx2+1.1*s,jy-3.2*s)], BONE)
    p.ell(hx-2*s, hy-6.6*s, 4.6*s, 5.2*s, AMBER_L); p.rect(hx-0.6*s, hy-5.8*s, 1.5*s, 3.4*s, INK)
    p.poly([(hx+7.6*s,hy-7.4*s),(hx+14*s,hy-18*s),(hx+15*s,hy-5.6*s)], fur_d)
    p.ell(hx-16.4*s, hy-4.8*s, 4.8*s, 4.2*s, INK)
    p.line([(hx+11*s,hy+1.8*s),(hx+15*s,body_y+7.4*s)], BLOOD, max(2,int(2.8*s)))
    for i in range(4): p.rect(hx+(11+i*1.2)*s, hy+(3.8+i*2.1)*s, 1.9*s, 1.9*s, IRON)
    if pose.get("hurt"): p.line([(cx-6*s,body_y-11*s),(cx+2*s,body_y+7.4*s)], BLOOD, 3)
    p.outline()
    if pose.get("dead", 0) > 0:
        small = p.im.resize((int(w*0.86), int(h*0.86)), Image.NEAREST)
        canvas = Image.new("RGBA", (w, h), (0,0,0,0))
        canvas.alpha_composite(small, (int(w*0.07), int(h*0.14)))
        p.im = canvas.rotate(pose["dead"]*76, resample=Image.NEAREST, center=(w/2, h-4*s))
    return p.im

def portrait(name):
    """Bust portrait: head+torso fill frame, identity accent visible."""
    w, h = 144, 180; p = Pen(w, h)
    for y in range(h):
        t = y/h; p.rect(0, y, w, 1, (int(26+18*t), int(22+13*t), int(24+10*t), 255))
    for i in range(26, 0, -1):
        p.ell(w*0.72-i*2.2, h*0.30-i*2.2, i*4.4, i*4.4, (232,155,52,7))
    p.d.arc([8,6,w-8,h*0.86], 180, 360, fill=(150,132,100,255), width=3)
    p.rect(8, 10, 3, h-20, (120,104,78,255)); p.rect(w-11, 10, 3, h-20, (120,104,78,255))
    if name == "dog":
        fr = dog(150, 104, dict(jaw=0.55, arm=0.4))
        p.im.alpha_composite(fr.resize((168,116), Image.NEAREST), (-12, 46))
    else:
        fr = humanoid(name, 120, 160, dict(weapon=0.5, breathe=0.4), "down")
        big = fr.resize((180, 240), Image.NEAREST)
        p.im.alpha_composite(big, (-18, 10))   # bust crop: head/torso/accent large
    for i in range(14):
        p.d.rectangle([i,i,w-1-i,h-1-i], outline=(0,0,0,26))
    return p.im.resize((288, 360), Image.NEAREST)

def item_accent(name):
    """v14 item model + Tudor identity tag: amber diamond + trim ribbon."""
    im = v14.item(name).copy(); d = ImageDraw.Draw(im)
    d.polygon([(104,14),(114,24),(104,34),(94,24)], fill=AMBER)
    d.polygon([(104,19),(109,24),(104,29),(99,24)], fill=BLOOD)
    d.rectangle([10,112,118,117], fill=(34,27,20,255))
    d.rectangle([10,112,118,114], fill=AMBER)
    return im

def main():
    v14.humanoid = humanoid; v14.dog = dog
    meta = {}
    for name in v14.ACTORS:
        fw, fh = (96,72) if name == "dog" else (72,96)
        im, frames = v14.sheet(name, fw, fh, v14.EXPLORE_ROWS)
        im.save(os.path.join(ART, name+"_explore_sheet.png"), optimize=True)
        v14.save_piskel(name+"_explore", frames, 10)
        bw, bh = (160,120) if name == "dog" else (120,160)
        im2, frames2 = v14.sheet(name, bw, bh, v14.BATTLE_ROWS)
        im2.save(os.path.join(ART, name+"_battle_sheet.png"), optimize=True)
        v14.save_piskel(name+"_battle", frames2, 10)
        po = portrait(name); po.save(os.path.join(ART, name+"_portrait.png"), optimize=True)
        v14.save_piskel(name+"_portrait", [po], 1)
        meta[name] = {"explore_frames": len(frames), "battle_frames": len(frames2)}
        print(name, meta[name], im.size, im2.size)
    for n in v14.ITEMS:
        im = item_accent(n); im.save(os.path.join(ART, "item_"+n+".png"), optimize=True)
        v14.save_piskel("item_"+n, [im], 1)
    # QC contact: front/side/back idle+walk for every actor
    rows = []
    for name in v14.ACTORS:
        if name == "dog":
            fr = dog(96, 72, dict(leg=0.5, jaw=0.4)).resize((192,144), Image.NEAREST)
            rows.append(fr); continue
        cells = [humanoid(name,72,96,dict(weapon=0.3),"down"),
                 humanoid(name,72,96,dict(weapon=0.35,leg=0.8,arm=0.7),"right"),
                 humanoid(name,72,96,dict(weapon=0.3,leg=-0.8,arm=-0.7),"up"),
                 humanoid(name,120,160,dict(weapon=-0.6,lean=0.7,crouch=0.3),"right")]
        row = Image.new("RGBA", (72*3*2+240, 320), (24,22,26,255))
        for i, c in enumerate(cells[:3]):
            row.alpha_composite(c.resize((144,192), Image.NEAREST), (i*144, 110))
        row.alpha_composite(cells[3].resize((240,320), Image.NEAREST), (432, 0))
        rows.append(row)
    W = max(r.width for r in rows); H = sum(r.height for r in rows)
    contact = Image.new("RGBA", (W,H), (24,22,26,255)); y = 0
    for r in rows: contact.alpha_composite(r, (0,y)); y += r.height
    os.makedirs(os.path.join(ROOT,"build"), exist_ok=True)
    contact.save(os.path.join(ROOT,"build","sheet-v15-contact.png"), optimize=True)
    print("items", len(v14.ITEMS), "contact", contact.size)
    print(json.dumps(meta))

if __name__ == "__main__":
    main()
