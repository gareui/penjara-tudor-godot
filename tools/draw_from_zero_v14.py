#!/usr/bin/env python3
"""Penjara Tudor v14: ALL actor/portrait/item/prop pixel art drawn from zero.

No previous sprite is read, graded, or traced.  Every actor gets real
frame-by-frame sheets:
  explore sheet 6 cols x 7 rows: idle(4) walk_down(6) walk_up(6)
                 walk_side(6) attack(6) hurt(3) death(6)
  battle  sheet 6 cols x 5 rows: idle(4) attack(6) skill(6) hurt(3) death(6)
Frames are painted on a small pixel canvas and nearest-upscaled x2.
Piskel projects are written with every frame so Klein can edit them.
"""
import base64, io, json, math, os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, "assets", "art")
PISKEL = os.path.join(ROOT, "assets", "piskel")
os.makedirs(ART, exist_ok=True); os.makedirs(PISKEL, exist_ok=True)

# Tudor palette: black / stone grey / sepia / moss / bone cream / dull red / amber
INK=(12,10,14,255); BONE=(216,201,168,255); BONE_D=(158,143,112,255)
AMBER=(232,155,52,255); AMBER_L=(255,196,96,255); BLOOD=(122,32,34,255)
BLOOD_L=(168,54,50,255); MOSS=(86,102,64,255); STONE=(104,100,94,255)
STONE_D=(58,56,54,255); IRON=(126,130,136,255); IRON_D=(62,66,74,255)
SKIN=(198,154,116,255); SKIN_D=(148,108,78,255); SKIN_P=(206,188,164,255)
GHOST=(168,178,204,255); GHOST_D=(96,106,140,255)

SPECS = {
 #          coat        coat_d      trim     hair/hood    pants       skin    build  gear
 "hero":   dict(coat=(92,64,42),  coat_d=(54,38,26),  trim=BLOOD,   head=(70,48,30),  pants=(52,48,52),  skin=SKIN,   bulk=1.0,  gear="rifle"),
 "sela":   dict(coat=(74,58,84),  coat_d=(44,34,56),  trim=AMBER,   head=(38,30,48),  pants=(48,40,58),  skin=SKIN_P, bulk=0.9,  gear="chain"),
 "guard":  dict(coat=(70,72,78),  coat_d=(40,42,48),  trim=AMBER,   head=IRON_D,      pants=(44,44,50),  skin=SKIN_D, bulk=1.12, gear="club"),
 "prisoner":dict(coat=(112,100,82),coat_d=(74,66,52), trim=BONE_D,  head=(44,36,28),  pants=(84,74,60),  skin=SKIN_D, bulk=0.92, gear="shackle"),
 "cultist":dict(coat=(96,34,38),  coat_d=(56,20,24),  trim=AMBER,   head=(48,18,20),  pants=(40,24,26),  skin=SKIN_P, bulk=0.95, gear="candle"),
 "boss":   dict(coat=(52,46,58),  coat_d=(28,24,36),  trim=BLOOD_L, head=BONE,        pants=(36,32,42),  skin=SKIN_D, bulk=1.3,  gear="sword"),
 "sipir":  dict(coat=(88,92,100), coat_d=(50,54,62),  trim=IRON,    head=IRON,        pants=(46,48,56),  skin=SKIN_D, bulk=1.22, gear="shield"),
 "wraith": dict(coat=(70,78,104), coat_d=(38,44,68),  trim=GHOST,   head=GHOST_D,     pants=(40,46,70),  skin=GHOST,  bulk=1.05, gear="banner"),
 "sela_wraith":dict(coat=(96,102,132),coat_d=(54,60,88),trim=GHOST, head=(120,128,158),pants=(56,62,92), skin=GHOST,  bulk=0.92, gear="chain"),
}
ACTORS = list(SPECS) + ["dog"]

def C(c): return c if len(c)==4 else c+(255,)
def shade(c,f): return tuple(max(0,min(255,int(v*f))) for v in c[:3])+(255,)

class Pen:
    def __init__(self,w,h):
        self.im=Image.new("RGBA",(w,h),(0,0,0,0)); self.d=ImageDraw.Draw(self.im)
        self.w,self.h=w,h
    def poly(self,pts,c): self.d.polygon(pts,fill=C(c))
    def rect(self,x,y,w,h,c): self.d.rectangle([x,y,x+w-1,y+h-1],fill=C(c))
    def ell(self,x,y,w,h,c): self.d.ellipse([x,y,x+w-1,y+h-1],fill=C(c))
    def line(self,pts,c,w=1): self.d.line(pts,fill=C(c),width=w)
    def limb(self,x1,y1,x2,y2,w,c,cd=None):
        # thick tapered limb with dark outline + lit top edge
        self.line([(x1,y1),(x2,y2)],INK,w+2)
        self.line([(x1,y1),(x2,y2)],c,w)
        self.line([(x1,y1-1),(x2,y2-1)],shade(c,1.25),max(1,w//3))
    def outline(self):
        a=self.im.split()[3]; sil=Image.new("RGBA",self.im.size,(0,0,0,0))
        sil.paste(Image.new("RGBA",self.im.size,INK),(0,0),a)
        out=Image.new("RGBA",self.im.size,(0,0,0,0))
        for dx,dy in ((-1,0),(1,0),(0,-1),(0,1)):
            out.alpha_composite(sil,(dx,dy))
        out.alpha_composite(self.im); self.im=out

def gear(p,spec,hx,hy,ang,scale,dirn,pose):
    """Weapon/prop in the right hand. ang: radians, 0=down, + = raised fwd."""
    g=spec["gear"]; s=scale
    dx,dy=math.sin(ang)*dirn,math.cos(ang)
    def pt(t,side=0): return (hx+dx*t*s-dy*side*s*dirn, hy+dy*t*s+dx*side*s*dirn)
    if g=="rifle":
        p.limb(*pt(-6),*pt(16),max(2,int(3*s)),(66,44,28))
        p.limb(*pt(4),*pt(20),max(1,int(2*s)),IRON_D)
        p.rect(pt(18)[0]-1,pt(18)[1]-1,3,3,IRON)
        p.limb(*pt(-8,2),*pt(-2,2),max(2,int(3*s)),(92,62,36))
    elif g=="club":
        p.limb(*pt(-3),*pt(13),max(2,int(4*s)),(84,60,36))
        ex,ey=pt(15); p.ell(ex-4*s,ey-4*s,8*s,8*s,(104,76,44))
        for a in range(5):
            q=pt(13+ (a%2)*4, -3+a*1.5); p.rect(q[0],q[1],2,2,IRON)
    elif g=="sword":
        p.limb(*pt(-4),*pt(2),max(2,int(3*s)),(40,30,22))
        p.limb(*pt(2,-4),*pt(2,4),max(1,int(2*s)),AMBER)
        p.poly([pt(2,-2),pt(24,0),pt(2,2)],IRON)
        p.line([pt(3,0),pt(22,0)],(210,214,220,255),1)
    elif g=="candle":
        ex,ey=pt(7); p.rect(ex-3*s,ey-2*s,6*s,7*s,IRON_D)      # lantern cage (candle, not fire skill)
        p.rect(ex-1.5*s,ey,3*s,4*s,BONE)
        p.ell(ex-1.5*s,ey-4*s,3*s,4*s,AMBER_L); p.ell(ex-0.7*s,ey-3*s,1.4*s,2*s,(255,240,200,255))
        p.line([pt(0), (ex,ey-5*s)],INK,1)
    elif g=="chain":
        for i in range(6):
            q=pt(2+i*3.2, math.sin(i*1.4)*2.2); p.ell(q[0]-1.6*s,q[1]-1.6*s,3.2*s,3.2*s,IRON if i%2 else IRON_D)
        ex,ey=pt(22); p.ell(ex-3*s,ey-3*s,6*s,6*s,IRON_D); p.ell(ex-1.4*s,ey-1.4*s,2.8*s,2.8*s,INK)
    elif g=="shield":
        ex,ey=pt(8); p.poly([(ex-7*s,ey-10*s),(ex+7*s,ey-10*s),(ex+6*s,ey+4*s),(ex,ey+12*s),(ex-6*s,ey+4*s)],IRON_D)
        p.poly([(ex-5*s,ey-8*s),(ex+5*s,ey-8*s),(ex+4*s,ey+3*s),(ex,ey+9*s),(ex-4*s,ey+3*s)],IRON)
        p.ell(ex-2*s,ey-3*s,4*s,4*s,AMBER); p.line([(ex-5*s,ey-8*s),(ex+5*s,ey-8*s)],BLOOD,2)
    elif g=="banner":
        p.limb(*pt(-8),*pt(20),max(1,int(2*s)),(52,40,30))
        ex,ey=pt(18); p.poly([(ex,ey),(ex+13*s*dirn,ey+3*s),(ex+10*s*dirn,ey+13*s),(ex,ey+10*s)],BLOOD)
        p.ell(ex+4*s*dirn,ey+4*s,4*s,4*s,AMBER)
    elif g=="shackle":
        ex,ey=pt(5); p.ell(ex-3*s,ey-3*s,6*s,6*s,IRON_D); p.ell(ex-1.4*s,ey-1.4*s,2.8*s,2.8*s,INK)
        for i in range(4):
            q=pt(8+i*3,1); p.ell(q[0]-1.4*s,q[1]-1.4*s,2.8*s,2.8*s,IRON)

def humanoid(name,w,h,pose,dirn="down",detail=1):
    """One painted frame. pose keys: leg(-1..1 swing), arm, lean, crouch,
    weapon(ang), hurt, dead(0..1), breathe, raise (both arms up)."""
    spec=SPECS[name]; p=Pen(w,h); s=h/96.0; bulk=spec["bulk"]
    cx=w/2 + pose.get("lean",0)*6*s
    ground=h-3*s
    crouch=pose.get("crouch",0)*10*s
    hip_y=ground-34*s+crouch
    sho_y=hip_y-30*s
    head_r=9.5*s*(1.08 if name=="boss" else 1.0)
    head_cy=sho_y-head_r-2*s+pose.get("breathe",0)*1.2*s
    swing=pose.get("leg",0); armsw=pose.get("arm",0)
    side = dirn in ("left","right"); f = 1 if dirn!="left" else -1
    if side: cx += pose.get("lean",0)*4*s
    coat,coat_d,trim=C(spec["coat"]),C(spec["coat_d"]),C(spec["trim"])
    pants,skin=C(spec["pants"]),C(spec["skin"])
    ghost = name in ("wraith","sela_wraith")
    # ---- back gear: wraith wings + banner pole, boss cape
    if name=="wraith":
        flap=pose.get("flap",0)*4*s
        for sg in (-1,1):
            p.poly([(cx,sho_y),(cx+sg*30*s,sho_y-16*s-flap),(cx+sg*26*s,sho_y+2*s),
                    (cx+sg*32*s,sho_y+8*s),(cx+sg*14*s,sho_y+16*s)],GHOST_D)
            p.poly([(cx,sho_y+2*s),(cx+sg*24*s,sho_y-10*s-flap),(cx+sg*12*s,sho_y+12*s)],shade(GHOST_D,1.3))
    if name=="boss":
        sway=pose.get("arm",0)*3*s
        p.poly([(cx-13*s*bulk,sho_y-2*s),(cx+13*s*bulk,sho_y-2*s),(cx+17*s,ground-2*s+sway*0.2),
                (cx+6*s,ground-8*s),(cx-4*s,ground-1*s),(cx-16*s,ground-6*s)],(44,20,26,255))
    # ---- legs (drawn as two jointed limbs + boots); wraith = tattered tail
    if ghost:
        wave=pose.get("leg",0)*3*s
        pts=[(cx-11*s,hip_y),(cx+11*s,hip_y),(cx+9*s,ground-14*s)]
        for i in range(5):
            pts.append((cx+9*s-i*4.5*s, ground-(4 if i%2 else 12)*s+ (wave if i%2 else -wave)*0.4))
        pts.append((cx-9*s,ground-14*s)); p.poly(pts,coat_d)
        p.poly([(cx-11*s,hip_y),(cx,hip_y),(cx-2*s,ground-16*s),(cx-9*s,ground-14*s)],shade(coat_d,1.25))
    else:
        for i,sg in enumerate((-1,1)):
            sw = swing if i==0 else -swing
            if side:
                foot=(cx+f*sw*13*s, ground-(abs(sw)*3*s if sw>0 else 0))
                knee=(cx+f*sw*7*s+ (3*s*f if sw>0 else 0), (hip_y+ground)/2)
                hip=(cx,hip_y)
            else:
                foot=(cx+sg*7*s*bulk+sw*2*s, ground-abs(sw)*4*s)
                knee=(cx+sg*7.5*s*bulk, (hip_y+ground)/2)
                hip=(cx+sg*5*s*bulk,hip_y)
            p.limb(*hip,*knee,max(2,int(6*s*bulk)),pants)
            p.limb(*knee,*foot,max(2,int(5*s*bulk)),shade(pants,0.85))
            p.poly([(foot[0]-3.5*s,foot[1]-3*s),(foot[0]+4.5*s,foot[1]-3*s),
                    (foot[0]+5.5*s,foot[1]),(foot[0]-3.5*s,foot[1])],(38,30,24,255))  # boot
            if name=="prisoner": p.ell(foot[0]-3*s,foot[1]-6*s,6*s,3.5*s,IRON_D)     # ankle shackle
    # ---- torso coat (tapered, skirt flare, belt, trim, buttons)
    tw=13*s*bulk*(0.74 if side else 1.0); skirt=15*s*bulk*(0.8 if side else 1.0)
    p.poly([(cx-tw,sho_y),(cx+tw,sho_y),(cx+skirt,hip_y+9*s),(cx+8*s,hip_y+12*s),
            (cx-8*s,hip_y+12*s),(cx-skirt,hip_y+9*s)],coat)
    p.poly([(cx-tw,sho_y),(cx-2*s,sho_y),(cx-3*s,hip_y+11*s),(cx-skirt,hip_y+9*s)],shade(coat,1.22))  # lantern light left
    p.poly([(cx+tw*0.55,sho_y),(cx+tw,sho_y),(cx+skirt,hip_y+9*s),(cx+8*s,hip_y+12*s)],coat_d)
    p.rect(cx-tw,hip_y-3*s,tw*2,4*s,(36,28,20,255))                       # belt
    p.rect(cx-2.5*s,hip_y-3*s,5*s,4*s,AMBER)                              # buckle
    if dirn!="up":
        p.line([(cx,sho_y+2*s),(cx,hip_y-3*s)],trim,max(1,int(2*s)))     # front trim
        for i in range(3): p.rect(cx-1,sho_y+(6+i*7)*s,2,2,AMBER)
    else:
        p.line([(cx,sho_y+2*s),(cx,hip_y-3*s)],coat_d,max(1,int(2*s)))   # back seam
        if name=="hero":  # rifle slung on back
            p.limb(cx-9*s,sho_y,cx+8*s,hip_y,max(2,int(3*s)),(66,44,28))
    # grime, torn hem, scratches (deterministic per actor)
    import random as _r; _rng=_r.Random(hash(name)%9999)
    for _ in range(26):
        gx=cx+_rng.uniform(-tw,tw)*0.9; gy=sho_y+_rng.uniform(2,38)*s
        p.rect(gx,gy,_rng.choice((1.5,2.5))*s,_rng.choice((1.5,3))*s,shade(coat,0.62))
    for i in range(5):
        hx2=cx-tw+i*(tw*2/4); p.poly([(hx2,hip_y+11*s),(hx2+3*s,hip_y+11*s),(hx2+1.5*s,hip_y+15*s)],coat_d)
    if name=="sipir":  # breastplate
        p.poly([(cx-tw+2*s,sho_y+2*s),(cx+tw-2*s,sho_y+2*s),(cx+tw-4*s,hip_y-4*s),(cx-tw+4*s,hip_y-4*s)],IRON)
        p.poly([(cx-tw+2*s,sho_y+2*s),(cx,sho_y+2*s),(cx-2*s,hip_y-4*s),(cx-tw+4*s,hip_y-4*s)],shade(IRON,1.2))
        p.ell(cx-2.5*s,sho_y+9*s,5*s,5*s,AMBER)
    if name=="prisoner":  # torn patches + chest strap
        p.rect(cx-9*s,sho_y+12*s,7*s,6*s,BONE_D); p.rect(cx+4*s,hip_y-12*s,6*s,5*s,MOSS)
        p.line([(cx-tw,sho_y+4*s),(cx+tw,hip_y-6*s)],(60,48,34,255),max(2,int(3*s)))
    if name=="cultist": p.ell(cx-3*s,sho_y+10*s,6*s,6*s,AMBER)            # sun emblem
    if name=="guard":  # key ring at belt (special limb: gelang kunci)
        for i in range(3):
            kx=cx-tw-2*s+i*3*s; p.line([(kx,hip_y),(kx,hip_y+6*s)],AMBER,1)
            p.ell(kx-1.5*s,hip_y+6*s,3*s,3*s,AMBER_L)
    # ---- arms: shoulder->elbow->hand, weapon in right hand
    wang=pose.get("weapon",0.25)
    raise_amt=pose.get("raise_amt",0)
    hands={}
    for i,sg in enumerate((-1,1)):
        right = (sg==1)
        sho=(cx+sg*tw*0.92, sho_y+3*s)
        if right and pose.get("weapon") is not None:
            ang=wang
            hx=sho[0]+math.sin(ang)*17*s*(f if side else 1); hy=sho[1]+math.cos(ang)*17*s
            elbow=((sho[0]+hx)/2+sg*3*s,(sho[1]+hy)/2+3*s)
        elif raise_amt:
            hx=sho[0]+sg*13*s; hy=sho[1]-16*s*raise_amt; elbow=(sho[0]+sg*10*s,sho[1]-4*s)
        else:
            sw=(armsw if i==0 else -armsw)
            hx=sho[0]+sg*4*s+(f*sw*8*s if side else sw*2*s); hy=hip_y+4*s-abs(sw)*2*s
            elbow=(sho[0]+sg*6*s,(sho[1]+hy)/2)
        p.limb(*sho,*elbow,max(2,int(6*s*bulk)),coat)
        p.limb(*elbow,hx,hy,max(2,int(5*s*bulk)),shade(coat,0.9))
        p.ell(hx-2.6*s,hy-2.6*s,5.2*s,5.2*s,skin)                          # hand
        hands[sg]=(hx,hy)
        if name=="prisoner": p.ell(hx-3*s,hy-3*s,6*s,3.5*s,IRON_D)         # wrist shackle
    if pose.get("weapon") is not None:
        hx,hy=hands[1]; gear(p,spec,hx,hy,wang,s,f if side else 1,pose)
    if name=="hero" and dirn!="up":  # lantern in left hand
        hx,hy=hands[-1]
        p.rect(hx-4*s,hy+2*s,8*s,10*s,IRON_D); p.rect(hx-2.5*s,hy+4*s,5*s,6*s,AMBER_L)
        p.ell(hx-1.2*s,hy+5*s,2.4*s,3.4*s,(255,242,205,255)); p.line([(hx,hy),(hx,hy+2*s)],INK,1)
    # ---- head + identity headgear
    hx=cx+(f*2*s if side else 0); hy=head_cy
    p.rect(hx-3*s,hy+head_r-3*s,6*s,5*s,skin)                              # neck
    p.ell(hx-head_r,hy-head_r,head_r*2,head_r*2.1,skin)
    p.ell(hx-head_r,hy-head_r,head_r*1.1,head_r*2.1,shade(skin,1.12))      # lit side
    if dirn!="up":
        ex=hx+(f*3.5*s if side else 0)
        for sg in ((-1,1) if not side else (1,)):
            p.rect(ex+sg*4.2*s-1,hy-1*s,2.2*s,2.6*s,INK)                   # eyes
            p.line([(ex+sg*2.6*s,hy-3.4*s),(ex+sg*5.6*s,hy-3.8*s)],INK,max(1,int(1.4*s)))  # brow
        if side: p.poly([(hx+head_r*0.8,hy+1*s),(hx+head_r*1.25,hy+3.4*s),(hx+head_r*0.8,hy+4.6*s)],skin)  # nose
        p.line([(ex-2.4*s,hy+5.4*s),(ex+2.4*s,hy+5.4*s)],shade(skin,0.62),max(1,int(1.4*s)))  # mouth
        if pose.get("hurt"): p.line([(ex-2.4*s,hy+6.6*s),(ex+2.4*s,hy+4.6*s)],BLOOD,2)
    hd=C(spec["head"])
    if name=="hero":  # wide hat + red scarf
        p.ell(hx-head_r-6*s,hy-head_r-1*s,(head_r+6*s)*2,5*s,hd)
        p.poly([(hx-head_r*0.85,hy-head_r+2*s),(hx-head_r*0.6,hy-head_r-7*s),
                (hx+head_r*0.6,hy-head_r-7*s),(hx+head_r*0.85,hy-head_r+2*s)],shade(hd,1.15))
        p.rect(hx-head_r*0.8,hy-head_r-1*s,head_r*1.6,3*s,BLOOD)
        if dirn!="up": p.poly([(hx-7*s,hy+head_r-2*s),(hx+7*s,hy+head_r-2*s),(hx+3*s,hy+head_r+8*s),(hx-4*s,hy+head_r+6*s)],BLOOD)
        else: p.poly([(hx-6*s,hy+head_r-2*s),(hx+6*s,hy+head_r-2*s),(hx+8*s,hy+head_r+12*s),(hx+2*s,hy+head_r+10*s)],BLOOD)
    elif name in ("sela","cultist","sela_wraith"):  # hood / veil
        p.poly([(hx-head_r-3*s,hy+head_r+4*s),(hx-head_r-2*s,hy-head_r-4*s),(hx,hy-head_r-8*s),
                (hx+head_r+2*s,hy-head_r-4*s),(hx+head_r+3*s,hy+head_r+4*s),
                (hx+head_r*0.7,hy+head_r*0.4),(hx-head_r*0.7,hy+head_r*0.4)],hd)
        p.poly([(hx-head_r-3*s,hy+head_r+4*s),(hx-head_r-2*s,hy-head_r-4*s),(hx-2*s,hy-head_r-6*s),
                (hx-head_r*0.7,hy+head_r*0.4)],shade(hd,1.3))
        if name=="sela_wraith" and dirn!="up":  # veil over face
            p.poly([(hx-head_r*0.75,hy-head_r*0.5),(hx+head_r*0.75,hy-head_r*0.5),
                    (hx+head_r*0.6,hy+head_r*0.9),(hx-head_r*0.6,hy+head_r*0.9)],(196,202,222,190))
            p.rect(hx-4.5*s,hy-1*s,2.4*s,2.8*s,(30,34,52,255)); p.rect(hx+2.4*s,hy-1*s,2.4*s,2.8*s,(30,34,52,255))
        if name=="sela": p.ell(hx-2*s,hy-head_r-6*s,4*s,4*s,AMBER)          # hood jewel
        if dirn!="up" and name!="sela_wraith":  # face inside hood opening
            p.ell(hx-head_r*0.68,hy-head_r*0.72,head_r*1.36,head_r*1.62,skin)
            p.ell(hx-head_r*0.68,hy-head_r*0.72,head_r*0.7,head_r*1.62,shade(skin,1.12))
            ex2=hx+(f*3*s if side else 0)
            for sg in ((-1,1) if not side else (1,)):
                p.rect(ex2+sg*3.6*s-1,hy-0.6*s,2.2*s,2.6*s,INK)
            p.line([(ex2-2.2*s,hy+5*s),(ex2+2.2*s,hy+5*s)],shade(skin,0.62),max(1,int(1.4*s)))
            if name=="sela":  # hair strands framing face
                p.line([(hx-head_r*0.66,hy-head_r*0.6),(hx-head_r*0.6,hy+head_r*0.9)],(52,40,54,255),max(2,int(2.4*s)))
                p.line([(hx+head_r*0.66,hy-head_r*0.6),(hx+head_r*0.6,hy+head_r*0.9)],(52,40,54,255),max(2,int(2.4*s)))
    elif name=="guard":  # helmet + visor slit
        p.ell(hx-head_r-1.5*s,hy-head_r-3*s,(head_r+1.5*s)*2,head_r*1.7,IRON_D)
        p.ell(hx-head_r-1.5*s,hy-head_r-3*s,head_r*1.2,head_r*1.7,shade(IRON_D,1.35))
        p.rect(hx-head_r-2*s,hy-head_r+6*s,(head_r+2*s)*2,3*s,IRON)
        if dirn!="up":
            p.rect(hx-head_r*0.8,hy-2.5*s,head_r*1.6,3.4*s,INK)            # visor
            p.rect(hx-1,hy-2.5*s,2,3.4*s,IRON)
        p.poly([(hx-1.5*s,hy-head_r-3*s),(hx+1.5*s,hy-head_r-3*s),(hx+1*s,hy-head_r-9*s),(hx-1*s,hy-head_r-9*s)],BLOOD)  # crest
    elif name=="sipir":  # full great helm
        p.poly([(hx-head_r,hy-head_r-4*s),(hx+head_r,hy-head_r-4*s),(hx+head_r,hy+head_r+2*s),(hx-head_r,hy+head_r+2*s)],IRON)
        p.poly([(hx-head_r,hy-head_r-4*s),(hx-2*s,hy-head_r-4*s),(hx-2*s,hy+head_r+2*s),(hx-head_r,hy+head_r+2*s)],shade(IRON,1.22))
        if dirn!="up":
            p.rect(hx-head_r*0.75,hy-2*s,head_r*1.5,3*s,INK)
            for i in range(4): p.rect(hx-4.5*s+i*3*s,hy+3.5*s,1.6*s,5*s,IRON_D)  # breath holes
        p.rect(hx-head_r,hy-head_r-4*s,head_r*2,3*s,BLOOD)
    elif name=="boss":  # bone mask (special limb) + crown spikes
        p.ell(hx-head_r,hy-head_r,head_r*2,head_r*2.15,BONE)
        p.ell(hx-head_r,hy-head_r,head_r*1.05,head_r*2.15,shade(BONE,1.1))
        if dirn!="up":
            p.ell(hx-6.5*s,hy-4*s,5*s,6.5*s,INK); p.ell(hx+1.8*s,hy-4*s,5*s,6.5*s,INK)
            p.rect(hx-5.4*s,hy-2.6*s,2*s,2.6*s,BLOOD_L); p.rect(hx+3*s,hy-2.6*s,2*s,2.6*s,BLOOD_L)
            for i in range(5): p.line([(hx-5*s+i*2.6*s,hy+5*s),(hx-5*s+i*2.6*s,hy+9*s)],INK,1)  # teeth
            p.line([(hx+head_r*0.55,hy-head_r*0.8),(hx+head_r*0.2,hy+head_r*0.4)],BLOOD,2)      # crack
        for i,dx in enumerate((-8,-3,3,8)):
            p.poly([(hx+dx*s-1.6*s,hy-head_r+1*s),(hx+dx*s+1.6*s,hy-head_r+1*s),(hx+dx*s,hy-head_r-(8 if i in (1,2) else 6)*s)],IRON_D)
    elif name=="prisoner":  # wild hair + beard
        for i in range(7):
            dx=-head_r+i*(head_r*2/6)
            p.poly([(hx+dx-2*s,hy-head_r+3*s),(hx+dx+2*s,hy-head_r+3*s),(hx+dx+(2 if i%2 else -2)*s,hy-head_r-(4+(i%3)*2.5)*s)],hd)
        if dirn!="up": p.poly([(hx-head_r*0.8,hy+2*s),(hx+head_r*0.8,hy+2*s),(hx+3*s,hy+head_r+7*s),(hx-3*s,hy+head_r+7*s)],shade(hd,1.1))
    elif name=="wraith":  # hollow hood, glowing eyes
        p.poly([(hx-head_r-3*s,hy+head_r+6*s),(hx-head_r-2*s,hy-head_r-5*s),(hx,hy-head_r-9*s),
                (hx+head_r+2*s,hy-head_r-5*s),(hx+head_r+3*s,hy+head_r+6*s),
                (hx+head_r*0.72,hy+head_r*0.3),(hx-head_r*0.72,hy+head_r*0.3)],GHOST_D)
        if dirn!="up":
            p.ell(hx-head_r*0.72,hy-head_r*0.55,head_r*1.44,head_r*1.5,(16,18,28,255))
            p.rect(hx-5*s,hy-2*s,3*s,3.4*s,AMBER_L); p.rect(hx+2.4*s,hy-2*s,3*s,3.4*s,AMBER_L)
    if pose.get("hurt"):  # blood streak
        p.line([(hx+head_r*0.5,hy-head_r*0.6),(hx+head_r*0.75,hy+head_r*0.7)],BLOOD,max(2,int(2.4*s)))
    p.outline()
    dead=pose.get("dead",0)
    if dead>0:  # fall frame: shrink toward centre then rotate, stays in frame
        small=p.im.resize((int(w*0.84),int(h*0.84)),Image.NEAREST)
        canvas=Image.new("RGBA",(w,h),(0,0,0,0)); canvas.alpha_composite(small,(int(w*0.08),int(h*0.16)))
        p.im=canvas.rotate(-dead*80,resample=Image.NEAREST,center=(w/2,h-4*s))
    return p.im

def dog(w,h,pose,dirn="side"):
    p=Pen(w,h); s=h/86.0; f=1
    ground=h-3*s; crouch=pose.get("crouch",0)*7*s
    body_y=ground-30*s+crouch; cx=w/2+6*s
    fur=(74,64,58,255); fur_d=(46,40,36,255); fur_l=(104,92,80,255)
    swing=pose.get("leg",0)
    # stinger tail (special limb): segmented scorpion tail over the back
    wag=pose.get("arm",0)*4*s
    tx,ty=cx+30*s,body_y-4*s
    pts=[(tx,ty)]
    for i in range(5):
        a=-0.5-i*0.42; pts.append((tx+math.cos(a)*9*s*(i+1)*0.62, ty+math.sin(a)*11*s*(i+1)*0.62+wag*i*0.25))
    for i in range(len(pts)-1):
        p.limb(*pts[i],*pts[i+1],max(2,int((6-i)*s)),fur_d if i%2 else fur)
        p.ell(pts[i+1][0]-3*s,pts[i+1][1]-3*s,6*s,6*s,fur_l if i%2 else fur)
    sx,sy=pts[-1]
    p.poly([(sx-3*s,sy),(sx+3*s,sy),(sx-6*s,sy-11*s)],BONE)                 # stinger
    p.poly([(sx-6*s,sy-11*s),(sx-1*s,sy-2*s),(sx-4*s,sy-1*s)],MOSS)         # venom tip
    # legs x4
    for i,(lx,ph) in enumerate(((-24,1),(-15,-1),(20,-1),(28,1))):
        sw=swing*ph; foot=(cx+lx*s+f*sw*8*s,ground-abs(sw)*3*s)
        knee=(cx+lx*s+f*sw*4*s,(body_y+ground)/2+3*s)
        p.limb(cx+lx*s,body_y+6*s,*knee,max(2,int(5*s)),fur_d)
        p.limb(*knee,*foot,max(2,int(4*s)),fur)
        p.rect(foot[0]-3*s,foot[1]-2.5*s,7*s,2.5*s,INK)
    # body: ribcage visible
    p.ell(cx-34*s,body_y-13*s,68*s,27*s,fur)
    p.ell(cx-34*s,body_y-13*s,40*s,27*s,fur_l)
    p.poly([(cx-34*s,body_y+8*s),(cx+34*s,body_y+8*s),(cx+26*s,body_y+15*s),(cx-26*s,body_y+15*s)],fur_d)
    for i in range(5):  # ribs
        rx=cx+(-8+i*8)*s; p.line([(rx,body_y-9*s),(rx+3*s,body_y+9*s)],BONE_D,max(1,int(2*s)))
    for i in range(6):  # spine spikes
        rx=cx+(-26+i*10)*s; p.poly([(rx-3*s,body_y-11*s),(rx+3*s,body_y-11*s),(rx,body_y-19*s)],fur_d)
    # head + jaw (special limb rahang): lunge opens jaw
    open_j=pose.get("jaw",0.25)
    hx,hy=cx-40*s,body_y-12*s+pose.get("lean",0)*4*s
    p.poly([(hx+14*s,hy-8*s),(hx-6*s,hy-10*s),(hx-16*s,hy-3*s),(hx-13*s,hy+3*s),(hx+12*s,hy+6*s)],fur)
    p.poly([(hx+14*s,hy-8*s),(hx-6*s,hy-10*s),(hx-10*s,hy-4*s),(hx+10*s,hy-1*s)],fur_l)
    jy=hy+4*s+open_j*8*s
    p.poly([(hx+10*s,jy-2*s),(hx-14*s,jy+1*s),(hx-11*s,jy+5*s),(hx+8*s,jy+5*s)],fur_d)  # lower jaw
    for i in range(5):  # fangs upper + lower
        tx2=hx-(12-i*5)*s; p.poly([(tx2,hy+2*s),(tx2+2.6*s,hy+2*s),(tx2+1.2*s,hy+7*s)],BONE)
        p.poly([(tx2,jy+1*s),(tx2+2.4*s,jy+1*s),(tx2+1.2*s,jy-3.5*s)],BONE)
    p.ell(hx-2*s,hy-7*s,5*s,5.5*s,AMBER_L); p.rect(hx-0.6*s,hy-6*s,1.6*s,3.6*s,INK)  # eye
    p.poly([(hx+8*s,hy-8*s),(hx+15*s,hy-19*s),(hx+16*s,hy-6*s)],fur_d)      # ear
    p.ell(hx-17*s,hy-5*s,5*s,4.5*s,INK)                                     # nose
    p.line([(hx+12*s,hy+2*s),(hx+16*s,body_y+8*s)],BLOOD,max(2,int(3*s)))   # collar
    for i in range(4): p.rect(hx+(12+i*1.2)*s,hy+(4+i*2.2)*s,2,2,IRON)
    if pose.get("hurt"): p.line([(cx-6*s,body_y-12*s),(cx+2*s,body_y+8*s)],BLOOD,3)
    p.outline()
    if pose.get("dead",0)>0:
        small=p.im.resize((int(w*0.86),int(h*0.86)),Image.NEAREST)
        canvas=Image.new("RGBA",(w,h),(0,0,0,0)); canvas.alpha_composite(small,(int(w*0.07),int(h*0.14)))
        p.im=canvas.rotate(pose["dead"]*76,resample=Image.NEAREST,center=(w/2,h-4*s))
    return p.im

# ---------- pose tables: every frame painted separately ----------
def poses(kind):
    if kind=="idle":
        return [dict(breathe=math.sin(i*math.pi/2),arm=0.06*math.sin(i*math.pi/2),weapon=0.3,jaw=0.2) for i in range(4)]
    if kind.startswith("walk"):
        out=[]
        for i in range(6):
            ph=i/6*math.tau
            out.append(dict(leg=math.sin(ph),arm=math.sin(ph)*0.9,lean=0.35,
                            crouch=0.12+0.1*abs(math.cos(ph)),weapon=0.35+0.12*math.sin(ph),
                            jaw=0.25+0.15*math.sin(ph*2),flap=math.sin(ph)))
        return out
    if kind=="attack":  # windup -> strike -> follow -> recover
        return [dict(lean=-0.4,crouch=0.35,weapon=-2.5,leg=-0.4,jaw=0.3),
                dict(lean=-0.55,crouch=0.45,weapon=-2.9,leg=-0.55,jaw=0.45),
                dict(lean=0.7,crouch=0.3,weapon=-0.6,leg=0.7,jaw=0.9),
                dict(lean=1.0,crouch=0.45,weapon=0.55,leg=0.9,jaw=1.0),
                dict(lean=0.75,crouch=0.35,weapon=0.9,leg=0.6,jaw=0.7),
                dict(lean=0.25,crouch=0.15,weapon=0.45,leg=0.25,jaw=0.4)]
    if kind=="skill":   # raise -> channel -> unleash
        return [dict(raise_amt=0.4,weapon=-1.2,crouch=0.2,jaw=0.3),
                dict(raise_amt=0.85,weapon=-2.2,crouch=0.3,jaw=0.4),
                dict(raise_amt=1.0,weapon=-2.8,crouch=0.15,lean=-0.3,jaw=0.6,flap=1),
                dict(raise_amt=1.0,weapon=-1.4,lean=0.5,jaw=0.9,flap=0.5),
                dict(raise_amt=0.6,weapon=-0.2,lean=0.7,crouch=0.3,jaw=0.7),
                dict(raise_amt=0.2,weapon=0.3,lean=0.2,jaw=0.35)]
    if kind=="hurt":
        return [dict(lean=-0.8,crouch=0.4,weapon=0.9,hurt=1,jaw=0.8,arm=-0.7),
                dict(lean=-0.55,crouch=0.5,weapon=0.7,hurt=1,jaw=0.6,arm=-0.4),
                dict(lean=-0.2,crouch=0.25,weapon=0.45,hurt=1,jaw=0.4)]
    if kind=="death":
        return [dict(lean=-0.5,crouch=0.5,weapon=0.8,hurt=1,dead=0.0,jaw=0.7),
                dict(lean=-0.7,crouch=0.75,weapon=1.0,hurt=1,dead=0.22,jaw=0.8),
                dict(crouch=0.9,weapon=1.2,hurt=1,dead=0.45,jaw=0.9),
                dict(crouch=1.0,weapon=1.3,hurt=1,dead=0.68,jaw=1.0),
                dict(crouch=1.0,weapon=1.3,hurt=1,dead=0.88,jaw=1.0),
                dict(crouch=1.0,weapon=1.3,hurt=1,dead=1.0,jaw=1.0)]
    raise ValueError(kind)

EXPLORE_ROWS=[("idle","down"),("walk","down"),("walk","up"),("walk","right"),
              ("attack","right"),("hurt","right"),("death","right")]
BATTLE_ROWS=[("idle","down"),("attack","right"),("skill","right"),("hurt","right"),("death","right")]
ROW_FRAMES={"idle":4,"walk":6,"attack":6,"skill":6,"hurt":3,"death":6}

def frame(name,w,h,kind,dirn,pose):
    if name=="dog":
        pp=dict(pose)
        if kind=="idle": pp["jaw"]=0.2
        return dog(w,h,pp)
    return humanoid(name,w,h,pose,dirn)

def sheet(name,fw,fh,rows):
    cols=6
    im=Image.new("RGBA",(fw*cols*2,fh*len(rows)*2),(0,0,0,0))
    frames=[]
    for r,(kind,dirn) in enumerate(rows):
        ps=poses(kind)
        for c in range(cols):
            pose=ps[min(c,len(ps)-1)]
            fr=frame(name,fw,fh,kind,dirn,pose)
            fr=Image.eval(fr,lambda v:int(v*0.88)) if False else fr
            big=fr.resize((fw*2,fh*2),Image.NEAREST)
            im.alpha_composite(big,(c*fw*2,r*fh*2))
            if c<ROW_FRAMES[kind]: frames.append(big)
    return im,frames

def portrait(name):
    w,h=144,180; p=Pen(w,h)
    # dark stone backdrop + amber lantern glow + arch
    for y in range(h):
        t=y/h; p.rect(0,y,w,1,(int(26+18*t),int(22+13*t),int(24+10*t),255))
    for i in range(26,0,-1):
        p.ell(w*0.72-i*2.2,h*0.30-i*2.2,i*4.4,i*4.4,(232,155,52,7))
    p.d.arc([8,6,w-8,h*0.86],180,360,fill=(150,132,100,255),width=3)
    p.rect(8,10,3,h-20,(120,104,78,255)); p.rect(w-11,10,3,h-20,(120,104,78,255))
    if name=="dog":
        fr=dog(150,104,dict(jaw=0.55,arm=0.4))
        p.im.alpha_composite(fr,(-4,52))
    else:
        fr=humanoid(name,120,160,dict(weapon=0.5,breathe=0.4), "down")
        p.im.alpha_composite(fr.resize((144,192),Image.NEAREST),(0,26))
    # vignette
    for i in range(14):
        p.d.rectangle([i,i,w-1-i,h-1-i],outline=(0,0,0,26))
    return p.im.resize((288,360),Image.NEAREST)

# ---------- items drawn from zero (64x64 -> 128) ----------
def item(name):
    p=Pen(64,64); cx=32
    p.ell(10,50,44,9,(0,0,0,90))
    if name=="roti":
        p.ell(10,24,44,26,(176,124,70,255)); p.ell(10,24,34,20,(206,156,92,255))
        for i in range(3): p.line([(20+i*11,29),(26+i*11,38)],(140,92,48,255),3)
    elif name=="penenang":
        p.rect(26,8,12,10,(70,52,34,255)); p.poly([(24,18),(40,18),(46,30),(46,54),(18,54),(18,30)],(52,86,74,255))
        p.poly([(24,18),(32,18),(32,54),(18,54),(18,30)],(74,116,100,255))
        p.rect(23,34,18,13,BONE); p.line([(27,40),(37,40)],MOSS,2); p.ell(28,24,5,7,(190,230,205,160))
    elif name=="kain":
        for i in range(4): p.rect(14,20+i*8,36,7,shade(BONE,0.92-i*0.09))
        p.line([(14,24),(50,24)],BLOOD,3); p.line([(20,20),(20,52)],BONE_D,2)
    elif name=="minyak":
        p.rect(27,6,10,9,(70,52,34,255)); p.poly([(25,15),(39,15),(44,28),(44,55),(20,55),(20,28)],(120,84,30,255))
        p.poly([(25,15),(32,15),(32,55),(20,55),(20,28)],(158,112,42,255))
        p.ell(25,30,14,16,AMBER_L); p.ell(29,34,6,8,(255,242,205,255))
    elif name=="daging":
        p.ell(12,22,38,28,(150,52,52,255)); p.ell(12,22,28,20,(184,78,72,255))
        p.ell(20,29,14,10,(216,140,128,255)); p.rect(44,38,12,7,BONE); p.ell(52,34,9,9,BONE); p.ell(52,42,9,9,BONE)
    elif name=="peluru":
        for i,x in enumerate((18,30,42)):
            p.rect(x,26,8,26,AMBER if i!=1 else AMBER_L); p.poly([(x,26),(x+8,26),(x+4,12)],IRON)
            p.rect(x,44,8,4,BLOOD)
    elif name=="perak":
        for i,(x,y) in enumerate(((16,38),(30,44),(24,28))):
            p.ell(x,y,20,20,(196,200,206,255)); p.ell(x+2,y+2,15,15,(226,230,236,255))
            p.d.arc([x+4,y+4,x+16,y+16],0,360,fill=IRON_D,width=2)
    elif name=="kunci":
        p.d.arc([12,10,34,32],0,360,fill=AMBER,width=6); p.line([(28,26),(50,48)],AMBER,6)
        p.line([(42,40),(50,36)],AMBER,5); p.line([(47,45),(55,41)],AMBER,5)
        p.d.arc([12,10,34,32],180,320,fill=AMBER_L,width=3)
    elif name=="characteristic":
        p.poly([(32,6),(46,26),(40,52),(24,52),(18,26)],(150,44,48,255))
        p.poly([(32,6),(38,26),(32,52),(24,52),(18,26)],(196,74,70,255))
        p.poly([(32,14),(39,27),(32,44),(25,27)],(255,150,110,255))
        for a in range(6):
            x=32+math.cos(a)*22; y=30+math.sin(a)*22; p.rect(x-1.5,y-1.5,3,3,AMBER_L)
    elif name=="senapan":
        p.limb(8,48,44,24,6,(92,62,36,255)); p.limb(30,34,58,16,4,IRON_D)
        p.limb(44,24,60,14,3,IRON); p.poly([(8,48),(20,40),(24,48),(14,56)],(70,46,28,255))
        p.rect(34,32,5,8,IRON_D)
    elif name=="perangkap":
        p.d.arc([10,18,54,58],180,360,fill=IRON,width=5)
        for i in range(7):
            x=13+i*6.4; p.poly([(x,34-abs(i-3)*2),(x+4,34-abs(i-3)*2),(x+2,22-abs(i-3)*2)],IRON)
        p.ell(24,40,16,10,IRON_D); p.line([(32,50),(32,58)],IRON,3)
    elif name=="panji":
        p.limb(16,6,16,58,4,(52,40,30,255))
        p.poly([(16,8),(52,14),(46,30),(52,42),(16,38)],BLOOD)
        p.poly([(16,8),(34,11),(30,36),(16,38)],BLOOD_L)
        p.ell(28,18,11,11,AMBER); p.ell(31,21,5,5,(60,30,20,255))
        p.poly([(16,6),(24,2),(24,10)],AMBER)
    elif name=="artefak":
        p.poly([(32,4),(50,22),(44,52),(20,52),(14,22)],(70,64,92,255))
        p.poly([(32,4),(40,22),(32,52),(20,52),(14,22)],(104,96,140,255))
        p.ell(25,22,14,14,GHOST); p.rect(29,27,3,5,INK); p.rect(34,27,3,5,INK)
        for a in range(8):
            x=32+math.cos(a*math.pi/4)*24; y=30+math.sin(a*math.pi/4)*24; p.rect(x-1,y-1,2.5,2.5,AMBER)
    p.outline()
    return p.im.resize((128,128),Image.NEAREST)

ITEMS=["roti","penenang","kain","minyak","daging","peluru","perak","kunci",
       "characteristic","senapan","perangkap","panji","artefak"]

# ---------- props drawn from zero (48x48 -> 96) ----------
def prop(name):
    p=Pen(48,48)
    if name=="altar":
        p.rect(6,26,36,16,STONE_D); p.rect(4,22,40,6,STONE); p.rect(10,30,6,10,STONE)
        p.rect(32,30,6,10,STONE); p.rect(20,34,8,8,(30,28,30,255))
        for x in (12,24,36):
            p.rect(x-2,14,4,9,BONE); p.ell(x-2,8,4,6,AMBER_L); p.ell(x-0.8,10,1.6,3,(255,242,205,255))
        p.line([(8,25),(40,25)],BLOOD,2)
    elif name=="barrel":
        p.poly([(12,6),(36,6),(40,24),(36,44),(12,44),(8,24)],(96,68,42,255))
        p.poly([(12,6),(22,6),(20,44),(12,44),(8,24)],(126,92,56,255))
        for y in (12,24,38): p.line([(9,y),(39,y)],IRON_D,3)
        p.ell(12,3,24,7,(140,104,64,255))
    elif name=="crate":
        p.rect(7,10,34,32,(104,78,48,255)); p.rect(7,10,17,32,(132,100,62,255))
        p.line([(7,10),(41,42)],(74,54,32,255),4); p.line([(41,10),(7,42)],(74,54,32,255),4)
        p.d.rectangle([7,10,40,41],outline=(60,44,26,255),width=3)
    elif name=="bed":
        p.rect(4,26,40,10,(70,54,38,255)); p.rect(4,14,5,26,(56,42,28,255)); p.rect(39,20,5,20,(56,42,28,255))
        p.rect(8,22,34,8,BONE_D); p.rect(8,22,12,8,BONE)
        p.poly([(20,24),(42,24),(42,34),(24,34)],(110,52,50,255))
        p.line([(24,28),(40,28)],BLOOD,2)
    elif name=="bones":
        p.ell(14,12,20,18,BONE); p.ell(14,12,12,18,shade(BONE,1.08))
        p.ell(19,19,5,6,INK); p.ell(27,19,5,6,INK); p.poly([(24,25),(27,25),(25.5,29)],INK)
        for i in range(4): p.line([(20+i*3.4,31),(20+i*3.4,35)],BONE_D,2)
        p.limb(8,42,26,38,4,BONE); p.limb(40,42,24,37,4,BONE_D)
        p.ell(5,39,7,7,BONE); p.ell(38,39,7,7,BONE)
    elif name=="chains":
        for i in range(7):
            x=24+math.sin(i*1.2)*3; y=3+i*6.4
            p.d.ellipse([x-4,y,x+4,y+8],outline=IRON if i%2 else IRON_D,width=3)
        p.poly([(18,44),(30,44),(24,36)],IRON_D)
    elif name=="torch":
        p.limb(24,44,24,22,5,(66,48,30,255)); p.rect(18,16,12,8,IRON_D)
        p.poly([(24,2),(30,12),(27,18),(21,18),(18,12)],(232,120,36,255))
        p.poly([(24,6),(27.5,13),(24,17),(20.5,13)],AMBER_L)
        p.ell(22.6,11,2.8,4,(255,242,205,255))
    p.outline()
    return p.im.resize((96,96),Image.NEAREST)

PROPS=["altar","barrel","crate","bed","bones","chains","torch"]

def save_piskel(name,frames,fps=10):
    """frames: list of PIL images same size. Chunk layout like Piskel export."""
    w,h=frames[0].size
    # Piskel stores one chunk image: frames side by side, layout indexes them
    chunk=Image.new("RGBA",(w*len(frames),h),(0,0,0,0))
    for i,fr in enumerate(frames): chunk.alpha_composite(fr,(i*w,0))
    buf=io.BytesIO(); chunk.save(buf,"PNG")
    layer={"name":"Layer 1","opacity":1,"frameCount":len(frames),
           "chunks":[{"layout":[[i] for i in range(len(frames))],
                      "base64PNG":"data:image/png;base64,"+base64.b64encode(buf.getvalue()).decode()}]}
    doc={"modelVersion":2,"piskel":{"name":name,"description":"Penjara Tudor v14 dari nol, frame by frame",
         "fps":fps,"height":h,"width":w,"layers":[json.dumps(layer)]}}
    with open(os.path.join(PISKEL,name+".piskel"),"w") as fh: json.dump(doc,fh)

def main():
    meta={}
    for name in ACTORS:
        fw,fh=(96,72) if name=="dog" else (72,96)
        im,frames=sheet(name,fw,fh,EXPLORE_ROWS)
        im.save(os.path.join(ART,name+"_explore_sheet.png"),optimize=True)
        save_piskel(name+"_explore",frames,10)
        bw,bh=(160,120) if name=="dog" else (120,160)
        im2,frames2=sheet(name,bw,bh,BATTLE_ROWS)
        im2.save(os.path.join(ART,name+"_battle_sheet.png"),optimize=True)
        save_piskel(name+"_battle",frames2,10)
        po=portrait(name); po.save(os.path.join(ART,name+"_portrait.png"),optimize=True)
        save_piskel(name+"_portrait",[po],1)
        meta[name]={"explore_frames":len(frames),"battle_frames":len(frames2)}
        print(name,meta[name],im.size,im2.size)
    for n in ITEMS:
        im=item(n); im.save(os.path.join(ART,"item_"+n+".png"),optimize=True)
        save_piskel("item_"+n,[im],1)
    for n in PROPS:
        im=prop(n); im.save(os.path.join(ART,n+".png"),optimize=True)
        save_piskel(n,[im],1)
    # contact sheet for QC / screenshot
    rows=[]
    for name in ACTORS:
        rows.append(Image.open(os.path.join(ART,name+"_explore_sheet.png")).resize((864//2,1344//2),Image.NEAREST)
                    if name!="dog" else Image.open(os.path.join(ART,name+"_explore_sheet.png")).resize((576,504),Image.NEAREST))
    W=max(r.width for r in rows); H=sum(r.height for r in rows)
    contact=Image.new("RGBA",(W,H),(24,22,26,255)); y=0
    for r in rows: contact.alpha_composite(r,(0,y)); y+=r.height
    contact.save(os.path.join(ROOT,"build","sheet-v14-contact.png"),optimize=True)
    print("items",len(ITEMS),"props",len(PROPS),"contact",contact.size)
    print(json.dumps(meta))

if __name__=="__main__":
    main()
