#!/usr/bin/env python3
"""Penjara Tudor v145: sheet kombo party 52 frame (idle samping nyata 36-39, battle multi-frame windup/windup2/contact/contact2/recover/recover2/hit/hit2/death/death2/death3, stance napas 48-51) + sheet baru musuh/boss/NPC 28 frame 96x128 mature gore ekspresi volume siku kepalan props fisika.
PixelForge SpriteDocument + gait Pixelcore (MIT). Menulis assets/art/*_kombo_sheet.png + *_v145_sheet.png + qc/v145-after/."""
import sys, os, json, math, random
sys.path.insert(0, os.path.expanduser("~/workspace/custom-skills/pixel-art"))
from PIL import Image, ImageDraw, ImageFont
from engine import SpriteDocument
from engine.exporters import export_aseprite, export_spritesheet, export_gif, export_godot_spriteframes
from engine.qa import audit_image

OUT=os.path.expanduser("~/workspace/proactivity/pixelforge-pixelcore-kombo-props")
W,H=80,112
INK="#100C16"; BLOOD="#7E1420"; BLOOD_D="#420810"; BLOOD_B="#B42330"; BONE="#D9CFB4"
GOLD="#C9922A"; GOLD_L="#E8B84B"; AMBER="#FFC85E"; STEEL="#9AA2AE"; STEEL_D="#4A505E"

CH={
 "hero":dict(skin="#C79A6E",skin_d="#875E3E",skin_l="#EBC79C",coat="#4A3520",coat_d="#281A0E",coat_l="#7A5A34",shirt="#B3A180",accent="#7E1F24",pants="#30261A",boots="#1A120B",cuff="#8A7A5C",sh=15,waist=10,hem=15,hip=12),
 "sela":dict(skin="#D8B9A4",skin_d="#96755F",skin_l="#F2DCC8",coat="#241A42",coat_d="#120C26",coat_l="#3E2C6E",shirt="#1E153C",accent="#6E1420",pants="#1C1434",boots="#100A20",cuff="#463078",sh=11,waist=8,hem=14,hip=10),
 "bram":dict(skin="#B9855A",skin_d="#75502E",skin_l="#DCA978",coat="#3B2C18",coat_d="#1E1408",coat_l="#63502A",shirt="#6B5A3E",accent="#8E1620",pants="#291E12",boots="#150D05",cuff="#55462E",sh=19,waist=14,hem=16,hip=15),
 "garam":dict(skin="#C2A684",skin_d="#7E6A4A",skin_l="#E2CEAA",coat="#414137",coat_d="#23231C",coat_l="#67675A",shirt="#303028",accent="#7E1420",pants="#2B2B24",boots="#161611",cuff="#4C4C40",sh=14,waist=10,hem=15,hip=12),
}
def P(d,l,pts,c): d.layer(l).polygon(pts,c)
def C(d,l,x0,y0,x1,y1,r0,r1,c): d.layer(l).capsule(x0,y0,x1,y1,r0,r1,c)
def R(d,l,x0,y0,x1,y1,c): d.layer(l).rect(x0,y0,x1,y1,c)
def LN(d,l,x0,y0,x1,y1,c): d.layer(l).line(x0,y0,x1,y1,c)
def PX(d,l,x,y,c): d.layer(l).px(int(x),int(y),c)
def EL(d,l,x0,y0,x1,y1,c): d.layer(l).ellipse(x0,y0,x1,y1,c)

def drips(d,x,y,n=3,long=8):
 for i in range(n):
  dx=x+(i-(n-1)/2)*2.4; ln=long-abs(i-(n-1)/2)*2
  LN(d,"gore",dx,y,dx,y+ln,BLOOD_D); PX(d,"gore",dx,y+ln+1,BLOOD)
def splat(d,cx,cy,seed=1,s=1):
 pts=[(0,0),(3,-1),(-3,1),(2,2),(-2,-2),(4,1),(-4,0),(0,4),(1,-3)]
 for i,(dx,dy) in enumerate(pts):
  if (i+seed)%3: PX(d,"gore",cx+dx*s,cy+dy*s,BLOOD if i%2 else BLOOD_D)
 R(d,"gore",cx-1,cy-1,cx+1,cy,BLOOD_D)

def head_front(d,name,c,cx,top,variant):
 # neck
 R(d,"head",cx-3,top+15,cx+3,top+21,c["skin_d"])
 # gaunt skull: broad brow, hollow cheeks, narrow jaw/chin
 P(d,"head",[(cx-7,top+3),(cx+7,top+3),(cx+6,top+10),(cx+4,top+15),(cx+1,top+19),(cx-2,top+19),(cx-5,top+15),(cx-6,top+10)],c["skin"])
 P(d,"head",[(cx+2,top+3),(cx+7,top+3),(cx+6,top+10),(cx+4,top+15),(cx+1,top+19)],c["skin_d"])
 P(d,"head",[(cx-7,top+3),(cx-5,top+3),(cx-5,top+14),(cx-6,top+10)],c["skin_l"])
 # deep eye sockets
 R(d,"head",cx-5,top+8,cx-2,top+10,"#1E130C"); R(d,"head",cx+2,top+8,cx+5,top+10,"#1E130C")
 PX(d,"head",cx-3,top+9,"#EADFC6"); PX(d,"head",cx+3,top+9,"#C9B892")
 LN(d,"head",cx-6,top+7,cx-1,top+6,INK); LN(d,"head",cx+1,top+6,cx+6,top+7,INK)
 LN(d,"head",cx,top+10,cx-1,top+13,c["skin_d"]); PX(d,"head",cx+1,top+13,c["skin_d"])
 LN(d,"head",cx-3,top+16,cx+2,top+16,"#3E241A")
 LN(d,"head",cx-5,top+12,cx-3,top+15,c["skin_d"]); LN(d,"head",cx+5,top+12,cx+3,top+15,c["skin_d"])
 if name=="hero":
  for x in range(cx-4,cx+5,2): PX(d,"head",x,top+18,"#33220F")
  LN(d,"head",cx+5,top+9,cx+6,top+14,"#A97854") # scar
  # hair under hat sides
  P(d,"hair_front",[(cx-7,top+3),(cx-5,top+3),(cx-6,top+12),(cx-7,top+10)],"#33220F")
 if name=="sela":
  # long desaturated violet hair, centre part, strands over shoulders
  P(d,"hair_back",[(cx-9,top-1),(cx+9,top-1),(cx+11,top+18),(cx+9,top+46),(cx+5,top+40),(cx+6,top+12),(cx-6,top+12),(cx-5,top+40),(cx-9,top+46),(cx-11,top+18)],"#2A1D4A")
  P(d,"hair_back",[(cx-9,top-1),(cx-6,top-1),(cx-6,top+42),(cx-9,top+46),(cx-11,top+18)],"#463078")
  P(d,"hair_front",[(cx-8,top-2),(cx+8,top-2),(cx+7,top+5),(cx+2,top+1),(cx,top+4),(cx-3,top+1),(cx-7,top+6)],"#38265E")
  for dx in (-7,-5,6,8): LN(d,"hair_front",cx+dx,top+6,cx+dx+(1 if dx>0 else -1),top+34,"#5A4496" if dx<0 else "#241842")
  LN(d,"head",cx-2,top+16,cx+2,top+16,"#5E2A30")
 if name=="bram":
  # massive forked beard to chest, grey streaks
  P(d,"hair_front",[(cx-8,top+9),(cx+8,top+9),(cx+7,top+22),(cx+3,top+19),(cx,top+29),(cx-3,top+19),(cx-7,top+22)],"#2E2114")
  P(d,"hair_front",[(cx-7,top+10),(cx-4,top+10),(cx-4,top+23),(cx-6,top+24)],"#57432A")
  for dx in (-4,-1,3): LN(d,"hair_front",cx+dx,top+13,cx+dx,top+21,"#7A6A50")
  R(d,"head",cx-3,top+13,cx+3,top+15,"#1E130C")
  R(d,"head",cx-5,top+8,cx-2,top+10,"#140C06"); R(d,"head",cx+2,top+8,cx+5,top+10,"#140C06")
  PX(d,"head",cx-3,top+9,"#FFE2A0"); PX(d,"head",cx+3,top+9,"#D8B878")
 if name=="garam":
  # tall pointed hood, deep shadow, cracked pale half-mask
  P(d,"headgear",[(cx+1,top-8),(cx+10,top+3),(cx+9,top+20),(cx+6,top+13),(cx+6,top+3),(cx-6,top+3),(cx-6,top+13),(cx-9,top+20),(cx-10,top+3)],"#2E2E26")
  P(d,"headgear",[(cx+1,top-8),(cx-10,top+3),(cx-9,top+20),(cx-6,top+13),(cx-6,top+3)],"#4C4C40")
  LN(d,"headgear",cx-8,top+5,cx-7,top+17,"#7A7A66")
  P(d,"head",[(cx-6,top+11),(cx+6,top+11),(cx+4,top+18),(cx,top+20),(cx-4,top+18)],"#B4AA92")
  P(d,"head",[(cx+1,top+11),(cx+6,top+11),(cx+4,top+18),(cx,top+20)],"#8A8068")
  LN(d,"head",cx-4,top+13,cx+4,top+13,"#5E5644")
  for x in (cx-2,cx+1): LN(d,"head",x,top+14,x,top+17,"#423C30")
  LN(d,"head",cx+3,top+11,cx+1,top+15,"#6B6350")
 if name in ("hero","bram"):
  # worn wide-brim hat, bent brim, tall crown
  P(d,"headgear",[(cx-14,top+4),(cx-8,top+2),(cx+8,top+2),(cx+14,top+4),(cx+11,top+6),(cx-11,top+6)],c["coat_d"])
  P(d,"headgear",[(cx-8,top+3),(cx-7,top-6),(cx-3,top-8),(cx+6,top-7),(cx+8,top+3)],c["coat"])
  P(d,"headgear",[(cx-8,top+3),(cx-7,top-6),(cx-3,top-8),(cx-3,top+3)],c["coat_l"])
  R(d,"headgear",cx-8,top,cx+8,top+3,c["accent"] if name=="bram" else "#2E2012")
  if name=="bram": R(d,"headgear",cx+4,top,cx+7,top+2,GOLD_L)
  PX(d,"headgear",cx+13,top+5,INK); PX(d,"headgear",cx-12,top+4,c["coat_l"])

def prop_front(d,name,hl,hr):
 if name=="hero":
  x,y=hl
  LN(d,"weapon",x,y,x,y+4,"#241812")
  P(d,"weapon",[(x-4,y+4),(x+4,y+4),(x+3,y+6),(x-3,y+6)],"#241812")
  R(d,"weapon",x-4,y+6,x+4,y+15,"#6E4816"); R(d,"weapon",x-3,y+7,x+3,y+14,AMBER); R(d,"weapon",x-1,y+8,x+1,y+12,"#FFF0BC")
  R(d,"weapon",x-4,y+15,x+4,y+17,"#241812"); LN(d,"weapon",x-4,y+6,x-4,y+15,"#3A2A12"); LN(d,"weapon",x+4,y+6,x+4,y+15,"#3A2A12")
  x,y=hr # revolver
  R(d,"weapon",x-1,y,x+2,y+5,"#33333C"); R(d,"weapon",x,y-4,x+2,y,"#5A5A66"); PX(d,"weapon",x+1,y-5,STEEL)
  EL(d,"weapon",x-2,y+1,x+2,y+5,"#45454F")
 elif name=="sela":
  x,y=hl
  pts=[(x+5*math.cos(i/20*2*math.pi),y+7+7*math.sin(i/20*2*math.pi)) for i in range(21)]
  for i in range(20): C(d,"weapon",pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],1,1,STEEL if i%2 else STEEL_D)
  LN(d,"weapon",x,y-2,x,y+1,STEEL)
  # dangling chain tail
  for i in range(5): C(d,"weapon",x+5,y+11+i*2,x+5,y+13+i*2,1,1,STEEL if i%2 else STEEL_D)
 elif name=="bram":
  x,y=hl # huge key ring + two keys
  pts=[(x+6*math.cos(i/24*2*math.pi),y+5+6*math.sin(i/24*2*math.pi)) for i in range(25)]
  for i in range(24): C(d,"weapon",pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],1,1,GOLD_L if i%2 else GOLD)
  R(d,"weapon",x-1,y+11,x+1,y+27,GOLD); R(d,"weapon",x+2,y+20,x+6,y+22,GOLD); R(d,"weapon",x+2,y+24,x+5,y+26,"#A87A1E")
  R(d,"weapon",x+7,y+10,x+9,y+23,"#9A6E1E"); R(d,"weapon",x+10,y+18,x+12,y+20,"#9A6E1E")
  LN(d,"weapon",x,y+11,x,y+27,GOLD_L)
 elif name=="garam":
  x,y=hr # reverse-grip bloody dagger, blade down
  R(d,"weapon",x-1,y-3,x+2,y+2,"#22221C"); R(d,"weapon",x-3,y+2,x+4,y+4,"#5E5644")
  P(d,"weapon",[(x-2,y+4),(x+3,y+4),(x+2,y+18),(x,y+21),(x-1,y+18)],"#C2C7CE")
  LN(d,"weapon",x,y+5,x,y+19,BLOOD); LN(d,"weapon",x+2,y+5,x+1,y+16,STEEL)
  drips(d,x,y+20,1,5)

def fist(d,layer,x,y,side,skin,skin_d,grip=False):
 # Kepalan terbaca: punggung tangan, baris knuckle, jari melengkung
 # bersegmen garis gelap, ibu jari melintang. Grip: jari membungkus
 # gagang vertikal di depan, knuckle menonjol ke arah jalan.
 if grip:
  # telapak belakang gagang
  P(d,layer,[(x-4,y-3),(x+2,y-4),(x+4,y-1),(x+3,y+5),(x-2,y+6),(x-4,y+2)],skin_d)
  # 4 jari membungkus gagang: segmen horizontal bertumpuk, ujung knuckle terang
  for i in range(4):
   fy=y-2+i*2
   C(d,layer,x-2,fy,x+4,fy,1,1,skin if i%2==0 else skin_d)
   PX(d,layer,x+4,fy,skin); PX(d,layer,x+1,fy,INK)  # ruas jari
  # ibu jari melintang diagonal mengunci genggaman
  C(d,layer,x-3,y+4,x+3,y-1,1,1,skin)
  # knuckle atas menonjol
  for dx in (-2,0,2): PX(d,layer,x+dx,y-4,skin)
 else:
  # kepalan ayun: knuckle di depan (arah side), jari melengkung ke dalam
  P(d,layer,[(x-3,y-3),(x+3,y-3),(x+4,y+1),(x+2,y+5),(x-2,y+5),(x-4,y+1)],skin if side<0 else skin_d)
  for i in range(3):  # baris knuckle + celah antar jari
   kx=x-2+i*2
   PX(d,layer,kx,y-3,skin); LN(d,layer,kx+1,y-2,kx+1,y+2,INK)
   LN(d,layer,kx,y+2,kx,y+4,skin_d)  # jari melengkung
  # ibu jari di sisi dalam melintang telapak
  C(d,layer,x-side*3,y+1,x+side*1,y+4,1,1,skin if side>0 else skin_d)
  LN(d,layer,x-3,y+5,x+2,y+5,INK)


def arm(d,c,side,shoulder,elbow,hand,layer,skin=True):
 # Poles2: lengan harus terbaca dari mantel — celah bayangan di sisi dalam,
 # garis terang di tepi luar, manset kontras, tangan jelas berjari.
 # celah gelap antara lengan dan torso (digambar dulu, sedikit ke dalam)
 C(d,layer,shoulder[0]-side*4,shoulder[1]+2,elbow[0]-side*4,elbow[1],2,2,"#0B0710")
 C(d,layer,elbow[0]-side*3,elbow[1],hand[0]-side*3,hand[1]-2,2,1,"#0B0710")
 # lengan atas + bawah: nada beda dari torso di belakangnya
 C(d,layer,shoulder[0],shoulder[1],elbow[0],elbow[1],5,4,c["coat_l"] if side<0 else c["coat"])
 C(d,layer,elbow[0],elbow[1],hand[0],hand[1]-2,4,3,c["coat"] if side<0 else c["coat_d"])
 # highlight tepi luar sepanjang lengan (sumber lentera kiri lebih terang)
 LN(d,layer,shoulder[0]+side*4,shoulder[1]+1,elbow[0]+side*4,elbow[1]-1,c["coat_l"])
 LN(d,layer,elbow[0]+side*3,elbow[1]+1,hand[0]+side*3,hand[1]-4,c["coat_l"] if side<0 else c["coat"])
 # lipatan siku
 LN(d,layer,elbow[0]-3,elbow[1],elbow[0]+3,elbow[1]+1,c["coat_d"])
 # manset kontras di pergelangan
 C(d,layer,hand[0],hand[1]-5,hand[0],hand[1]-2,3,3,c["cuff"])
 LN(d,layer,hand[0]-3,hand[1]-3,hand[0]+3,hand[1]-3,INK)
 fist(d,layer,hand[0],hand[1]+1,side,c["skin"],c["skin_d"])

def front(d,name,variant="idle"):
 c=CH[name]; cx=40; sh,wa,hem=c["sh"],c["waist"],c["hem"]
 hunch=3 if name=="garam" else (1 if variant=="wounded" else 0)
 top=10+hunch; sy=34+hunch
 EL(d,"shadow",cx-19,102,cx+19,108,"#0D0A13")
 if variant!="idle":
  EL(d,"shadow",cx-8,103,cx+17,107,BLOOD_D); EL(d,"shadow",cx+1,104,cx+13,106,BLOOD)
 # back cloak / hair mass
 if name!="sela":
  P(d,"cape_back",[(cx-sh,sy),(cx+sh,sy),(cx+hem+3,92),(cx+8,88),(cx,94),(cx-9,88),(cx-hem-3,92)],c["coat_d"])
 # Poles2 kaki: celana nada beda dari mantel + celah gelap antar kaki +
 # highlight lutut/tulang kering + sepatu berujung & sol jelas.
 pants_l={"hero":"#4A3A28","sela":"#2E2152","bram":"#423218","garam":"#3E3E34"}[name]
 C(d,"leg_far",cx-6,70,cx-8,96,5,4,c["pants"]); C(d,"leg_near",cx+6,70,cx+9,96,5,4,pants_l)
 R(d,"leg_near",cx-1,74,cx+1,98,"#0B0710") # celah antar kaki
 LN(d,"leg_far",cx-9,76,cx-10,93,pants_l); LN(d,"leg_near",cx+7,76,cx+9,93,c["coat_l"])
 LN(d,"leg_far",cx-11,84,cx-5,85,"#0B0710"); LN(d,"leg_near",cx+5,84,cx+12,85,"#0B0710") # lipatan lutut
 P(d,"leg_far",[(cx-13,95),(cx-4,95),(cx-3,102),(cx-15,102)],c["boots"])
 P(d,"leg_near",[(cx+4,95),(cx+13,95),(cx+16,102),(cx+3,102)],c["boots"])
 LN(d,"leg_far",cx-12,96,cx-6,96,c["coat_l"]); LN(d,"leg_near",cx+6,96,cx+12,96,c["coat_l"])
 R(d,"leg_far",cx-15,102,cx-3,104,"#0B0710"); R(d,"leg_near",cx+3,102,cx+16,104,"#0B0710") # sol
 R(d,"leg_far",cx-12,91,cx-4,95,c["coat_d"]); R(d,"leg_near",cx+5,91,cx+13,95,c["coat_d"]) # lipatan celana di atas sepatu
 LN(d,"leg_far",cx-12,91,cx-4,91,pants_l); LN(d,"leg_near",cx+5,91,cx+13,91,pants_l)
 # Poles2 siluet mantel beda per karakter (bukan kotak seragam):
 # hero duster panjang asimetris, sela ramping mengembang halus,
 # bram pendek berat (kaki lebih terlihat), garam compang-camping miring.
 if name=="hero":
  hempts=[(cx-hem,93),(cx-hem+5,86),(cx-5,92),(cx-1,80),(cx+4,89),(cx+hem-5,83),(cx+hem,88)]
  shl,shr=sy+2,sy+4
 elif name=="sela":
  hempts=[(cx-hem,91),(cx-hem+4,85),(cx-5,90),(cx,85),(cx+5,90),(cx+hem-4,85),(cx+hem,91)]
  shl,shr=sy+4,sy+4
 elif name=="bram":
  hempts=[(cx-hem,84),(cx-hem+5,80),(cx-5,85),(cx-1,78),(cx+4,85),(cx+hem-5,80),(cx+hem,84)]
  shl,shr=sy+1,sy+1
 else:
  hempts=[(cx-hem,94),(cx-hem+4,85),(cx-6,92),(cx-2,84),(cx+3,90),(cx+hem-6,82),(cx+hem,87)]
  shl,shr=sy-1,sy+5
 P(d,"torso",[(cx-sh,shl+2),(cx-sh+3,shl-2),(cx+sh-3,shr-2),(cx+sh,shr+2),(cx+wa+2,58),(cx+hem-2,76)]+list(reversed(hempts))+[(cx-hem+2,76),(cx-wa-2,58)],c["coat"])
 # light/shadow planes (lantern left)
 P(d,"torso",[(cx-sh,sy+3),(cx-4,sy-1),(cx-5,88),(cx-hem+5,84),(cx-hem+2,76),(cx-wa-2,58)],c["coat_l"])
 P(d,"torso",[(cx+6,sy-1),(cx+sh,sy+3),(cx+wa+2,58),(cx+hem-2,76),(cx+hem-5,84),(cx+6,89)],c["coat_d"])
 # chest: shirt V, lapels, straps/pouches per identity
 P(d,"torso",[(cx-6,sy),(cx+6,sy),(cx,54)],c["shirt"])
 P(d,"torso",[(cx-10,sy),(cx-3,sy),(cx-1,52),(cx-8,46)],c["coat_d"])
 P(d,"torso",[(cx+10,sy),(cx+3,sy),(cx+1,52),(cx+8,46)],c["coat_d"])
 if name=="hero":
  R(d,"torso",cx-8,sy-3,cx+8,sy+1,c["accent"])
  P(d,"torso",[(cx+4,sy+1),(cx+9,sy+1),(cx+8,50),(cx+5,45),(cx+4,52)],"#5E161C") # scarf tail
  LN(d,"torso",cx-9,44,cx+9,60,"#2E2012") # bandolier
  for i in range(4): PX(d,"torso",cx-6+i*4,47+i*3,GOLD)
 if name=="sela":
  P(d,"torso",[(cx-5,sy),(cx+5,sy),(cx,48)],"#140D2A"); PX(d,"torso",cx,sy+7,GOLD_L); PX(d,"torso",cx,sy+9,GOLD)
  LN(d,"torso",cx-wa,58,cx-hem+3,86,c["coat_l"])
 if name=="bram":
  # broad chest, double buttons, key pouch
  for y in (42,49,56):
   PX(d,"torso",cx-8,y,GOLD_L); PX(d,"torso",cx+8,y,GOLD)
  R(d,"torso",cx+7,62,cx+14,70,"#2A1C0E"); R(d,"torso",cx+7,62,cx+14,64,c["coat_l"]); PX(d,"torso",cx+10,66,GOLD)
 if name=="garam":
  LN(d,"torso",cx-10,42,cx+10,58,"#1E1E18")
  for i in range(3): LN(d,"torso",cx-6+i*6,46+i*4,cx-4+i*6,50+i*4,STEEL) # throwing knives on strap
 # folds + tears + stitches
 for dx in (-11,-5,6,11):
  if abs(dx)<hem: LN(d,"torso",cx+dx,62,cx+dx+(1 if dx>0 else -1),84,c["coat_d"])
 LN(d,"torso",cx-hem+4,78,cx-hem+8,84,c["coat_d"])
 for i in range(3): PX(d,"torso",cx+9,70+i*3,c["shirt"])
 # Poles2 sabuk beda identitas per karakter
 if name=="hero": # kulit cokelat, gesper kuningan kecil + loop peluru + kantong
  R(d,"torso",cx-wa-2,60,cx+wa+2,64,"#2E1E10"); LN(d,"torso",cx-wa-2,60,cx+wa+2,60,"#5A3E22")
  R(d,"torso",cx-3,60,cx+3,64,GOLD); R(d,"torso",cx-1,61,cx+1,63,"#2E1E10")
  for dx in (-9,-6,6,9): R(d,"torso",cx+dx,60,cx+dx+1,63,GOLD_L)
  R(d,"torso",cx+wa-1,64,cx+wa+3,70,"#241812"); LN(d,"torso",cx+wa-1,64,cx+wa+3,64,"#5A3E22")
 elif name=="sela": # tali pinggang ungu tipis, cincin perak, ujung tali menjuntai
  R(d,"torso",cx-wa-2,61,cx+wa+2,63,"#17102E"); LN(d,"torso",cx-wa-2,61,cx+wa+2,61,"#5A4496")
  EL(d,"torso",cx-3,59,cx+3,65,STEEL); EL(d,"torso",cx-1,61,cx+1,63,"#17102E")
  LN(d,"torso",cx+3,63,cx+5,72,"#463078"); LN(d,"torso",cx+5,63,cx+8,70,"#38265E")
  PX(d,"torso",cx+5,73,STEEL); PX(d,"torso",cx+8,71,STEEL_D)
 elif name=="bram": # sabuk lebar berat, gesper besi besar, rivet
  R(d,"torso",cx-wa-2,59,cx+wa+2,65,"#140C05"); LN(d,"torso",cx-wa-2,59,cx+wa+2,59,"#63502A")
  R(d,"torso",cx-5,59,cx+5,65,STEEL_D); R(d,"torso",cx-3,60,cx+3,64,"#140C05"); PX(d,"torso",cx,62,STEEL)
  for dx in (-13,-9,9,13): PX(d,"torso",cx+dx,62,GOLD_L)
 else: # garam: ikat kain abu, simpul di sisi kiri, ujung menjuntai, tanpa logam
  R(d,"torso",cx-wa-2,60,cx+wa+2,64,"#2B2B24")
  for dx in range(-wa,wa,3): LN(d,"torso",cx+dx,60,cx+dx+1,64,"#4C4C40")
  EL(d,"torso",cx-wa-4,59,cx-wa+1,65,"#414137"); LN(d,"torso",cx-wa-2,64,cx-wa-3,73,"#414137"); LN(d,"torso",cx-wa,64,cx-wa+2,71,"#2B2B24")
 # arms by identity / variant
 severed_side={"hero":-1,"sela":1,"bram":-1,"garam":1}[name] if variant=="severed" else 0
 hands={}
 for side in (-1,1):
  layer="arm_far" if side<0 else "arm_near"
  shoulder=(cx+side*(sh-1),sy+4)
  if name in ("bram","garam") and not (variant=="severed" and side==severed_side):
   elbow=(cx+side*(sh+10),52); hand=(cx+side*(wa+4),64) # akimbo, strong silhouette
   if name=="bram" and side<0: hand=(cx-sh-4,72); elbow=(cx-sh-6,54) # key arm hangs
   if name=="garam" and side>0: hand=(cx+sh+4,72); elbow=(cx+sh+6,54)
  elif name=="sela" and side>0:
   elbow=(cx+sh+7,52); hand=(cx+sh+5,68)
  else:
   elbow=(cx+side*(sh+6),54); hand=(cx+side*(sh+5),72)
  hands[side]=hand
  if variant=="severed" and side==severed_side:
   # Poles2 stump: lengan atas berakhir sobekan lengan baju, daging
   # menonjol tak beraturan, tulang kecil miring di sisi dalam, kulit
   # flap menjuntai, darah menetes dari tepi bawah. BUKAN lingkaran target.
   C(d,layer,shoulder[0],shoulder[1],elbow[0],elbow[1]-2,5,4,c["coat"] if side<0 else c["coat_d"])
   LN(d,layer,shoulder[0]+side*4,shoulder[1]+1,elbow[0]+side*4,elbow[1]-3,c["coat_l"])
   sx,sy2=elbow
   # sobekan manset/lengan: poligon compang-camping warna mantel
   P(d,"gore",[(sx-5,sy2-4),(sx+5,sy2-4),(sx+5,sy2+1),(sx+2,sy2-1),(sx+1,sy2+3),(sx-2,sy2),(sx-4,sy2+3),(sx-5,sy2)],c["coat_d"])
   LN(d,"gore",sx-5,sy2-4,sx+5,sy2-4,c["coat_l"])
   # massa daging tak beraturan menjorok ke bawah sobekan
   P(d,"gore",[(sx-4,sy2),(sx+1,sy2-1),(sx+4,sy2+1),(sx+3,sy2+5),(sx,sy2+7),(sx-3,sy2+6),(sx-5,sy2+3)],BLOOD_D)
   P(d,"gore",[(sx-3,sy2+1),(sx+2,sy2+1),(sx+3,sy2+4),(sx,sy2+6),(sx-3,sy2+5)],BLOOD)
   # serat otot miring + tulang kecil di sisi dalam (tidak di tengah)
   LN(d,"gore",sx-3,sy2+2,sx+1,sy2+5,BLOOD_B); LN(d,"gore",sx+3,sy2+2,sx,sy2+5,"#5E0E18")
   bx=sx-side*2
   P(d,"gore",[(bx,sy2+3),(bx+1,sy2+3),(bx+1,sy2+6),(bx,sy2+6)],"#9A8A68")
   PX(d,"gore",bx,sy2+4,BLOOD) # tulang sebagian tertutup darah, bukan titik putih
   # flap kulit menjuntai di sisi luar
   P(d,"gore",[(sx+side*4,sy2+1),(sx+side*6,sy2+3),(sx+side*5,sy2+9),(sx+side*3,sy2+6)],c["skin_d"])
   LN(d,"gore",sx+side*5,sy2+3,sx+side*5,sy2+8,BLOOD)
   drips(d,sx,sy2+7,3,11)
   # Poles2 anggota terpotong di lantai: lengan bawah bersleeve + manset
   # sobek + tangan berjari jelas, ujung potong daging, genangan di ujung itu.
   fx=cx+side*18; fy=100
   EL(d,"gore",fx-side*16,fy+1,fx-side*2,fy+5,BLOOD_D) # genangan hanya di ujung potong
   # sleeve lengan bawah, sedikit miring, lipatan kain
   P(d,"gore",[(fx-side*11,fy-3),(fx+side*3,fy-4),(fx+side*5,fy),(fx+side*3,fy+3),(fx-side*10,fy+3)],c["coat"])
   LN(d,"gore",fx-side*8,fy-3,fx-side*7,fy+3,c["coat_d"]); LN(d,"gore",fx-side*3,fy-4,fx-side*2,fy+3,c["coat_d"])
   LN(d,"gore",fx-side*10,fy-3,fx+side*3,fy-4,c["coat_l"])
   # ujung potong: daging compang-camping, bukan lingkaran
   P(d,"gore",[(fx-side*11,fy-3),(fx-side*14,fy-2),(fx-side*15,fy+1),(fx-side*12,fy+3),(fx-side*10,fy+3)],BLOOD_D)
   P(d,"gore",[(fx-side*12,fy-1),(fx-side*14,fy),(fx-side*12,fy+2)],BLOOD)
   PX(d,"gore",fx-side*13,fy,BONE)
   # manset sobek + tangan: telapak, ibu jari, jari melengkung
   hx2=fx+side*5
   P(d,"gore",[(hx2-side*1,fy-4),(hx2+side*2,fy-3),(hx2+side*1,fy),(hx2+side*3,fy+2),(hx2-side*1,fy+3)],c["cuff"])
   EL(d,"gore",hx2+side*1,fy-3,hx2+side*7,fy+3,c["skin_d"])
   for i in range(3):
    LN(d,"gore",hx2+side*6,fy-2+i*2,hx2+side*10,fy-1+i*2,c["skin_d"])
    PX(d,"gore",hx2+side*8,fy-1+i*2,INK)
   LN(d,"gore",hx2+side*3,fy+3,hx2+side*7,fy+5,c["skin_d"]) # ibu jari
  else:
   arm(d,c,side,shoulder,elbow,hand,layer)
 if name in ("bram","garam"):
  LN(d,"torso",cx-sh,sy+3,cx-sh-6,50,"#A87A2E"); LN(d,"torso",cx+sh,sy+3,cx+sh+7,50,"#8A6428")
 if name=="sela":
  LN(d,"torso",cx-wa,64,cx-3,88,c["coat_d"]); LN(d,"torso",cx+wa,64,cx+4,88,"#0E0820")
  R(d,"torso",cx-wa,64,cx+wa,67,"#3E2C6E")
 # old grime, restrained
 splat(d,cx-hem+6,80,seed=len(name)); splat(d,cx+7,76,seed=2)
 if variant=="wounded":
  if name=="hero": # chest slash
   for i in range(17): x=cx-9+i; y=42+i//2; PX(d,"gore",x,y,BLOOD_B); PX(d,"gore",x,y+1,BLOOD); PX(d,"gore",x,y+2,BLOOD_D)
   drips(d,cx,52,3,9)
  elif name=="sela": # throat/shoulder cut, blood down hair
   for i in range(9): PX(d,"gore",cx-6+i,36+i//3,BLOOD_B); PX(d,"gore",cx-6+i,37+i//3,BLOOD_D)
   drips(d,cx-4,40,2,14); LN(d,"gore",cx-8,20,cx-8,44,BLOOD_D)
  elif name=="bram": # belly stab
   EL(d,"gore",cx+3,54,cx+11,62,BLOOD_D); EL(d,"gore",cx+5,56,cx+9,60,BLOOD)
   LN(d,"gore",cx+7,50,cx+7,58,BLOOD_B); drips(d,cx+7,62,3,10)
  else: # mask crack + face blood
   LN(d,"gore",cx+4,20,cx+1,30,BLOOD_B); LN(d,"gore",cx+1,30,cx+3,38,BLOOD_D)
   drips(d,cx+2,32,2,8); splat(d,cx-6,50,seed=4)
  splat(d,cx,50,seed=3)
 head_front(d,name,c,cx,top,variant)
 if variant=="wounded":
  LN(d,"gore",cx+5,top+9,cx+5,top+16,BLOOD); PX(d,"gore",cx+5,top+17,BLOOD_B)
 # props (skip severed prop hand; floor prop instead)
 if variant!="severed": prop_front(d,name,hands[-1],hands[1])
 else:
  if name=="hero":
   R(d,"weapon",cx-24,94,cx-16,96,"#241812"); R(d,"weapon",cx-24,96,cx-16,104,AMBER); R(d,"weapon",cx-22,97,cx-18,102,"#FFF0BC")
   prop_front(d,name,(0,0),hands[1]) if False else None
   x,y=hands[1]; R(d,"weapon",x-1,y,x+2,y+5,"#33333C"); R(d,"weapon",x,y-4,x+2,y,"#5A5A66")
  elif name=="sela": prop_front(d,name,hands[-1],(0,0))
  elif name=="bram":
   x,y=cx+21,101
   for i in range(12):
    a=i/12*2*math.pi; PX(d,"weapon",int(x+5*math.cos(a)),int(y+3*math.sin(a)),GOLD)
   R(d,"weapon",x+5,y-1,x+16,y+1,GOLD)
  elif name=="garam":
   LN(d,"weapon",cx+12,101,cx+24,104,"#C2C7CE"); LN(d,"weapon",cx+14,102,cx+22,104,BLOOD)
 # warm rim left, cold rim right
 d.layer("outline").selout(INK,light_dir=(-1,-1),composite_mode=True)


# --- Pixelcore gait (port footCycle/bipedBob, MIT xikhar/pixelcore) ---
def foot_cycle(t,stance=0.62,half=13,lift=7,kick=0.35):
 t%=1.0
 if t<stance:
  u=t/stance; return half*(1-2*u),0.0,True,u
 u=(t-stance)/(1-stance)
 x=-half+2*half*(u*u*(3-2*u))
 y=-(lift*math.sin(math.pi*u)+kick*lift*math.sin(math.pi*min(u*2,1))*(1-u))
 return x,y,False,u
def biped_bob(ph,amp=1.6): return amp*math.cos(4*math.pi*(ph-0.08))


def solve_elbow(sh,hand,l1,l2,pole=(-0.55,1.0)):
 # IK dua segmen: siku hasil geometri bahu-tangan, jadi sudutnya berubah
 # tiap frame mengikuti ayunan (menekuk saat tangan maju/naik, melurus
 # saat tangan mundur/turun). Pole mengarahkan siku ke bawah-belakang.
 dx,dy=hand[0]-sh[0],hand[1]-sh[1]; dist=max(4.0,min(math.hypot(dx,dy),l1+l2-0.5))
 ux,uy=dx/math.hypot(dx,dy),dy/math.hypot(dx,dy)
 a=(l1*l1-l2*l2+dist*dist)/(2*dist); h=math.sqrt(max(l1*l1-a*a,0.0))
 px,py=-uy,ux
 if px*pole[0]+py*pole[1]<0: px,py=-px,-py
 return (sh[0]+ux*a+px*h, sh[1]+uy*a+py*h)

def seg_highlight(d,layer,p,q,off,c):
 dx,dy=q[0]-p[0],q[1]-p[1]; n=max(math.hypot(dx,dy),1)
 LN(d,layer,p[0]-dy/n*off,p[1]+dx/n*off,q[0]-dy/n*off,q[1]+dx/n*off,c)

def side(d,name,phase,idle=-1):
 # Konsisten: satu siluet terhubung kepala-rambut/topi/hood-leher-bahu; tidak ada bagian melayang/putus.
 # v145 idle>=0: idle samping NYATA profil, kaki tertanam stagger, napas+prop pendulum lambat.
 c=CH[name]; cx=40
 if idle>=0:
  t=idle/4.0; bob=round(math.sin(t*2*math.pi)*1.2); sw=math.sin(t*2*math.pi)*0.28; lag=math.sin((t-0.09)*2*math.pi)*0.8
 else:
  t=phase/12; bob=round(biped_bob(t)); sw=math.sin(t*2*math.pi); lag=math.sin((t-0.07)*2*math.pi)
 top=10+bob+(2 if name=="garam" else 0); sy=34+bob
 EL(d,"shadow",cx-18,102,cx+18,108,"#0D0A13")
 # --- massa belakang menyatu ke bahu: rambut Sela / ekor mantel+hood ---
 if name=="sela":
  # rambut panjang: mahkota -> punggung -> pinggang, satu poligon utuh, ujung berlapis
  P(d,"hair_back",[(cx+7+round(lag*2),top+1),(cx+2,top-3),(cx-6,top-2),(cx-11,top+6),(cx-12,top+26),(cx-13,top+50),(cx-9,top+58),(cx-6,top+50),(cx-3,top+56),(cx-2,top+30),(cx-1,top+12),(cx+3,top+4)],"#2A1D4A")
  P(d,"hair_back",[(cx-11,top+6),(cx-7,top+2),(cx-6,top+30),(cx-8,top+54),(cx-12,top+50),(cx-12,top+26)],"#463078")
  for dx in (-9,-6,-3): LN(d,"hair_back",cx+dx,top+10,cx+dx-1,top+50,"#5A4496" if dx==-6 else "#1C1236")
 elif name=="garam":
  # hood menyatu cape punggung sampai hem
  P(d,"cape_back",[(cx-2,top-6),(cx-11,top+4),(cx-13,top+24),(cx-18,sy+22),(cx-20,88),(cx-11,92),(cx-5,66),(cx-4,top+16)],"#23231C")
  P(d,"cape_back",[(cx-11,top+4),(cx-7,top+2),(cx-8,top+30),(cx-13,86),(cx-18,sy+22),(cx-13,top+24)],"#414137")
 else:
  P(d,"cape_back",[(cx-4,sy-4),(cx-16,sy+14),(cx-20,88),(cx-11,92),(cx-5,66)],c["coat_d"])
  LN(d,"cape_back",cx-15,sy+18,cx-17,84,c["coat_l"])
 # --- kaki: pinggul tertutup hem mantel ---
 pants_l={"hero":"#4A3A28","sela":"#2E2152","bram":"#423218","garam":"#3E3E34"}[name]
 for sgn,layer in ((-1,"leg_far"),(1,"leg_near")):
  fx0,fy0,planted,uu=((-7,0,True,0.5) if sgn<0 else (8,0,True,0.5)) if idle>=0 else foot_cycle(t+(0 if sgn>0 else 0.5))
  fx=cx+round(fx0); fy=103+round(fy0)
  bend=(2 if sgn>0 else 1) if idle>=0 else (0 if planted else round(6*math.sin(math.pi*uu)))
  kx=cx+round(fx0*0.45)+3+bend; ky=82-round(bend*0.7)+(1 if planted and uu>0.8 else 0)
  # Poles2: kaki dekat terang beda mantel + garis tepi, kaki jauh gelap
  # tapi ber-rim supaya tidak hilang ke cape belakang
  C(d,layer,cx,68,kx,ky,6,4,pants_l if sgn>0 else c["pants"])
  C(d,layer,kx,ky,fx,fy-4,4,3,pants_l if sgn>0 else c["pants"])
  LN(d,layer,cx+3,72,kx+3,ky,c["coat_l"] if sgn>0 else pants_l)
  LN(d,layer,kx+3,ky,fx+2,fy-6,c["coat_l"] if sgn>0 else pants_l)
  LN(d,layer,kx-3,ky,kx+3,ky+1,"#0B0710") # lutut
  heel=3 if planted and uu>0.75 else (2 if not planted and uu<0.3 else 0)
  P(d,layer,[(fx-4,fy-5-heel),(fx+6,fy-5),(fx+8,fy),(fx-5,fy-heel)],c["boots"])
  LN(d,layer,fx-3,fy-4,fx+5,fy-4,c["coat_l"]); R(d,layer,fx-5,fy,fx+8,fy+1,"#0B0710")
 # --- torso profil menyatu leher-bahu-hem ---
 lean=4 if name=="garam" else 2
 # Poles2 hem samping: panel depan lebih tinggi + belahan, ekor belakang
 # panjang — paha/langkah kaki terlihat, tidak tertutup mantel kotak.
 hem_f=80 if name=="bram" else 84
 P(d,"torso",[(cx-8,sy-3),(cx+6+lean,sy-1),(cx+9,58),(cx+12,hem_f),(cx+5,hem_f-3),(cx+1,90),(cx-4,86),(cx-10,90),(cx-9,58)],c["coat"])
 P(d,"torso",[(cx+2,sy-2),(cx+6+lean,sy-1),(cx+9,58),(cx+12,hem_f),(cx+6,hem_f-2),(cx+3,58)],c["coat_l"])
 LN(d,"torso",cx+5,hem_f-3,cx+1,90,"#0B0710") # garis belahan
 # sabuk samping mengikuti identitas depan
 if name=="sela":
  R(d,"torso",cx-9,61,cx+9,63,"#17102E"); EL(d,"torso",cx+4,60,cx+8,64,STEEL); EL(d,"torso",cx+5,61,cx+7,63,"#17102E")
 elif name=="bram":
  R(d,"torso",cx-9,59,cx+9,65,"#140C05"); R(d,"torso",cx+3,59,cx+8,65,STEEL_D); PX(d,"torso",cx+5,62,STEEL)
 elif name=="garam":
  R(d,"torso",cx-9,60,cx+9,64,"#2B2B24")
  for dx in range(-8,9,3): LN(d,"torso",cx+dx,60,cx+dx+1,64,"#4C4C40")
 else:
  R(d,"torso",cx-9,60,cx+9,64,"#2E1E10"); R(d,"torso",cx+3,60,cx+7,64,GOLD); R(d,"torso",cx+4,61,cx+6,63,"#2E1E10")
 LN(d,"torso",cx-3,66,cx-5,86,c["coat_d"]); LN(d,"torso",cx+6,66,cx+8,86,c["coat_d"])
 splat(d,cx+5,80,seed=phase)
 if name=="hero":
  R(d,"torso",cx-5,sy-4,cx+8,sy,c["accent"])
  P(d,"torso",[(cx-4,sy),(cx+2,sy),(cx-6+round(4*lag),sy+20),(cx-11+round(5*lag),sy+16)],"#5E161C") # syal lag pendulum
 if name=="sela":
  # untaian rambut depan di atas dada, terhubung dari kepala
  P(d,"hair_front",[(cx-1,top+10),(cx+3,top+14),(cx+3,sy+22),(cx,sy+28),(cx-2,sy+10)],"#38265E")
  LN(d,"hair_front",cx+1,top+16,cx+1,sy+24,"#5A4496")
  PX(d,"torso",cx+6,sy+6,GOLD_L)
 if name=="garam":
  LN(d,"torso",cx-6,42,cx+8,56,"#1E1E18")
  for i in range(3): LN(d,"torso",cx-3+i*5,45+i*4,cx-1+i*5,49+i*4,STEEL)
 # --- lengan jauh: IK dua segmen, siku menekuk/melurus mengikuti gait ---
 # tangan counter-swing penuh; saat maju siku menekuk (lengan bawah naik),
 # saat mundur siku melurus. Elbow dari solve_elbow, bukan titik tetap.
 ax=cx+round(-sw*12); ay=63+bob-round(max(0,-sw)*5)+round(max(0,sw)*2)
 sh_f=(cx-1,sy+3); el_f=solve_elbow(sh_f,(ax,ay),15,16)
 C(d,"arm_far",sh_f[0],sh_f[1],el_f[0],el_f[1],5,4,c["coat_d"])
 C(d,"arm_far",el_f[0],el_f[1],ax,ay,4,3,c["coat_d"])
 EL(d,"arm_far",el_f[0]-3,el_f[1]-3,el_f[0]+3,el_f[1]+3,c["coat_d"]) # sendi siku
 seg_highlight(d,"arm_far",sh_f,el_f,4,c["coat"])
 seg_highlight(d,"arm_far",el_f,(ax,ay),3,c["coat"])
 LN(d,"arm_far",el_f[0]-3,el_f[1]-1,el_f[0]+3,el_f[1]+2,"#0B0710") # lipatan siku
 C(d,"arm_far",ax,ay-4,ax,ay-2,3,3,c["cuff"])
 fist(d,"arm_far",ax,ay+1,-1,c["skin_d"],c["skin_d"])
 # --- lengan dekat ke prop: bahu menempel torso, tapi terbaca ---
 # lengan prop: ayun lebih kecil, tapi siku tetap hidup — menekuk lebih
 # dalam saat prop terangkat maju, melurus saat prop turun mundur.
 hx=cx+14+round(sw*6); hy=64+bob-round(max(0,sw)*4)+round(max(0,-sw)*2)
 sh_n=(cx+4,sy+3); el_n=solve_elbow(sh_n,(hx,hy-2),15,16)
 C(d,"arm_near",cx+1,sy+4,el_n[0]-3,el_n[1],2,2,"#0B0710") # celah bayangan dari torso
 C(d,"arm_near",sh_n[0],sh_n[1],el_n[0],el_n[1],6,4,c["coat"])
 C(d,"arm_near",el_n[0],el_n[1],hx,hy-2,4,3,c["coat_d"])
 EL(d,"arm_near",el_n[0]-3,el_n[1]-3,el_n[0]+3,el_n[1]+3,c["coat"]) # sendi siku
 seg_highlight(d,"arm_near",sh_n,el_n,-4,c["coat_l"])
 seg_highlight(d,"arm_near",el_n,(hx,hy-2),-3,c["coat_l"])
 LN(d,"arm_near",el_n[0]-3,el_n[1]-1,el_n[0]+3,el_n[1]+2,c["coat_d"]) # lipatan siku
 C(d,"arm_near",hx,hy-5,hx,hy-2,3,3,c["cuff"]) # manset kontras
 fist(d,"arm_near",hx,hy+1,1,c["skin"],c["skin_d"],grip=True)
 # --- kepala profil: leher dulu, menyatu bahu ---
 R(d,"head",cx-3,top+14,cx+4,sy+1,c["skin_d"])
 if name=="sela":
  # Poles2 profil manusia: dahi maju, alis, mata cekung, hidung kecil
  # tumpul (ujung sejajar massa rambut, bukan paruh), bibir, dagu mundur.
  P(d,"head",[(cx-2,top+3),(cx+4,top+3),(cx+6,top+6),(cx+5,top+9),(cx+6,top+10),(cx+7,top+12),(cx+7,top+13),(cx+5,top+14),(cx+6,top+15),(cx+5,top+16),(cx+6,top+18),(cx+3,top+20),(cx-2,top+17),(cx-2,top+6)],c["skin"])
  P(d,"head",[(cx-2,top+6),(cx+1,top+8),(cx+1,top+16),(cx-2,top+17)],c["skin_d"]) # bayangan sisi belakang wajah
  P(d,"head",[(cx+2,top+14),(cx+5,top+15),(cx+6,top+18),(cx+3,top+20),(cx+1,top+16)],c["skin_d"])
  PX(d,"head",cx+5,top+13,c["skin_d"]) # lubang hidung
  # poni + belahan: rambut menutup mahkota & dahi atas, menyatu massa belakang
  P(d,"hair_front",[(cx-7,top-2),(cx+3,top-3),(cx+8,top+1),(cx+7,top+5),(cx+4,top+4),(cx+2,top+7),(cx+1,top+18),(cx-1,top+22),(cx-3,top+12),(cx-6,top+6)],"#38265E")
  LN(d,"hair_front",cx-4,top+1,cx+5,top+4,"#5A4496")
  LN(d,"hair_front",cx-1,top+8,cx-1,top+20,"#463078")
  LN(d,"hair_front",cx-5,top+8,cx-6,top+30,"#463078")
  R(d,"head",cx+3,top+9,cx+5,top+11,"#1E130C"); PX(d,"head",cx+4,top+10,"#EADFC6")
  LN(d,"head",cx+2,top+8,cx+6,top+8,INK); LN(d,"head",cx+4,top+16,cx+6,top+16,"#5E2A30")
 elif name=="garam":
  # wajah+masker menempel di dalam hood, hood terhubung cape
  P(d,"head",[(cx-1,top+2),(cx+5,top+4),(cx+6,top+7),(cx+5,top+9),(cx+7,top+11),(cx+7,top+17),(cx+2,top+20),(cx-2,top+15)],c["skin"])
  # masker mengikuti profil: tonjolan hidung kecil tumpul, dagu mundur
  P(d,"head",[(cx-1,top+10),(cx+6,top+10),(cx+8,top+12),(cx+8,top+13),(cx+6,top+14),(cx+6,top+17),(cx+2,top+21),(cx-2,top+15)],"#B4AA92")
  LN(d,"head",cx+1,top+14,cx+7,top+14,"#5E5644"); LN(d,"head",cx+4,top+11,cx+3,top+17,"#6B6350")
  R(d,"head",cx+3,top+8,cx+5,top+10,"#1E130C"); PX(d,"head",cx+4,top+9,"#EADFC6")
  # hood: puncak -> dahi -> sisi wajah -> bahu, satu poligon
  P(d,"headgear",[(cx-3,top-7),(cx+6,top-2),(cx+10,top+6),(cx+9,top+16),(cx+6,top+12),(cx+7,top+5),(cx+1,top+1),(cx-4,top+8),(cx-5,top+20),(cx-9,top+24),(cx-11,top+6)],"#2E2E26")
  P(d,"headgear",[(cx-3,top-7),(cx-11,top+6),(cx-9,top+24),(cx-5,top+20),(cx-4,top+8)],"#4C4C40")
  LN(d,"headgear",cx-8,top+6,cx-7,top+20,"#7A7A66")
 else:
  # Poles2 hero/bram: profil manusia — dahi maju di bawah brim, hidung
  # kecil tumpul, cekungan bawah hidung, bibir & dagu mundur (bukan paruh)
  P(d,"head",[(cx-4,top+2),(cx+4,top+3),(cx+6,top+6),(cx+5,top+9),(cx+6,top+10),(cx+8,top+12),(cx+8,top+13),(cx+5,top+14),(cx+6,top+15),(cx+5,top+16),(cx+6,top+18),(cx+3,top+20),(cx-3,top+15)],c["skin"])
  PX(d,"head",cx+6,top+13,c["skin_d"]) # lubang hidung
  R(d,"head",cx+3,top+9,cx+5,top+11,"#1E130C"); PX(d,"head",cx+4,top+10,"#EADFC6")
  LN(d,"head",cx+2,top+8,cx+6,top+8,INK); LN(d,"head",cx+4,top+16,cx+6,top+16,"#3E241A")
  if name=="hero":
   # rambut belakang bawah topi turun ke leher/syal
   P(d,"hair_front",[(cx-6,top+3),(cx-1,top+3),(cx-2,top+16),(cx-5,top+20),(cx-7,top+12)],"#33220F")
   for x in range(cx+1,cx+6,2): PX(d,"head",x,top+18,"#33220F")
  else:
   # janggut Bram: cambang bawah topi -> dagu -> dada bercabang, satu massa
   P(d,"hair_front",[(cx-6,top+5),(cx-1,top+10),(cx+2,top+12),(cx+6,top+13),(cx+7,top+16),(cx+7,top+20),(cx+4,top+30),(cx+1,top+24),(cx-2,top+32),(cx-5,top+22),(cx-7,top+12)],"#2E2114")
   LN(d,"hair_front",cx+3,top+14,cx+6,top+14,"#57432A") # kumis tepat di bawah hidung
   P(d,"hair_front",[(cx-6,top+6),(cx-2,top+10),(cx-2,top+26),(cx-5,top+22)],"#57432A")
   for dx in (0,3): LN(d,"hair_front",cx+dx,top+14,cx+dx,top+24,"#7A6A50")
   R(d,"head",cx+3,top+9,cx+5,top+11,"#140C06"); PX(d,"head",cx+4,top+10,"#FFE2A0")
  # topi: crown+band+brim menyatu, brim depan-belakang sejajar kepala
  P(d,"headgear",[(cx-13,top+5),(cx-7,top+2),(cx+9,top+2),(cx+15,top+5),(cx+12,top+7),(cx-10,top+7)],c["coat_d"])
  P(d,"headgear",[(cx-7,top+3),(cx-6,top-6),(cx-2,top-8),(cx+6,top-7),(cx+8,top+3)],c["coat"])
  P(d,"headgear",[(cx-7,top+3),(cx-6,top-6),(cx-2,top-8),(cx-2,top+3)],c["coat_l"])
  R(d,"headgear",cx-7,top,cx+8,top+3,c["accent"] if name=="bram" else "#2E2012")
  if name=="bram": R(d,"headgear",cx+4,top,cx+7,top+2,GOLD_L)
 # --- props berfisika sekunder: pendulum lag dari titik genggaman ---
 # Fase lag: prop tertinggal di belakang gerak tangan/badan, ujung bebas
 # berayun lebih besar dari pangkal (segmen makin ke ujung makin lag).
 lag1=math.sin((t-0.10)*2*math.pi); lag2=math.sin((t-0.18)*2*math.pi)
 if name=="hero":
  # lentera pendulum dari gagang di kepalan: sudut ayun lag, badan lentera
  # miring mengikuti sudut, api di dalam bergeser berlawanan ayunan
  ang=0.38*lag1
  gx,gy=hx+round(9*math.sin(ang)),hy+6+round(9*math.cos(ang))-9
  LN(d,"weapon",hx,hy+2,gx,gy+4,"#241812") # gagang miring
  LN(d,"weapon",hx,hy+3,gx,gy+5,"#4A3520")
  def rot(dx,dy):
   return (gx+round(dx*math.cos(ang)-dy*math.sin(ang)),gy+round(dx*math.sin(ang)+dy*math.cos(ang)))
  P(d,"weapon",[rot(-5,4),rot(5,4),rot(5,6),rot(-5,6)],"#241812")
  P(d,"weapon",[rot(-5,6),rot(5,6),rot(5,16),rot(-5,16)],"#6E4816")
  P(d,"weapon",[rot(-4,7),rot(4,7),rot(4,15),rot(-4,15)],AMBER)
  fx,fy=rot(round(-2*lag2),10) # api tertinggal ayunan
  P(d,"weapon",[(fx-1,fy+3),(fx,fy-2),(fx+1,fy+3)],"#FFF0BC")
  P(d,"weapon",[rot(-5,16),rot(5,16),rot(5,18),rot(-5,18)],"#241812")
  LN(d,"weapon",*rot(-4,6),*rot(-4,15),"#3A2A12"); LN(d,"weapon",*rot(4,6),*rot(4,15),"#3A2A12")
  # jari membungkus gagang di atas garis gagang
  fist(d,"weapon",hx,hy+1,1,c["skin"],c["skin_d"],grip=True)
 elif name=="sela":
  # rantai: loop genggaman + ekor pendulum bersegmen. Tiap mata rantai
  # sudutnya lag makin besar ke ujung -> gelombang ayun, bukan kaku.
  # loop tergantung dari kepalan, dasar loop bergeser lag
  sway=round(4*lag1)
  pts=[]
  for i in range(21):
   a=i/20*2*math.pi
   pts.append((hx+sway*math.sin(a)*0.6+5*math.cos(a),hy+9+7*math.sin(a)+round(2*lag2*max(0,math.sin(a)))))
  for i in range(20):
   C(d,"weapon",pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],1,1,STEEL if i%2 else STEEL_D)
   if i%2==0: PX(d,"weapon",pts[i][0],pts[i][1],STEEL) # mata rantai terang bergantian
  # ekor rantai pendulum 7 segmen dari dasar loop
  px,py=hx+sway,hy+16
  for i in range(7):
   seg_ang=0.55*math.sin((t-0.08-i*0.045)*2*math.pi)  # lag bertambah per segmen
   nx,ny=px+3.2*math.sin(seg_ang),py+3.2*math.cos(seg_ang)
   C(d,"weapon",px,py,nx,ny,1,1,STEEL if i%2 else STEEL_D)
   EL(d,"weapon",nx-1,ny-1,nx+1,ny+1,STEEL if i%2==0 else STEEL_D) # mata rantai
   px,py=nx,ny
  PX(d,"weapon",px,py+2,STEEL) # ujung pemberat rantai
  fist(d,"weapon",hx,hy+1,1,c["skin"],c["skin_d"],grip=True)
 elif name=="bram":
  # cincin kunci berayun pendulum kecil + berputar; dua kunci lag beda fase
  ang=0.30*lag1; gx=hx+round(7*math.sin(ang)); gy=hy+7
  LN(d,"weapon",hx,hy+2,gx,gy-5,GOLD) # pengait dari kepalan
  pts=[(gx+6*math.cos(i/24*2*math.pi+0.25*lag2),gy+6*math.sin(i/24*2*math.pi+0.25*lag2)) for i in range(25)]
  for i in range(24): C(d,"weapon",pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],1,1,GOLD_L if i%2 else GOLD)
  for k,(klag,klen,kcol) in enumerate(((0.10,16,GOLD),(0.16,13,"#9A6E1E"))):
   kang=0.42*math.sin((t-klag)*2*math.pi)
   kx0,ky0=gx+(2 if k else -2),gy+5
   kx1,ky1=kx0+round(klen*math.sin(kang)),ky0+round(klen*math.cos(kang))
   C(d,"weapon",kx0,ky0,kx1,ky1,1,1,kcol)
   # gigi kunci di ujung, orientasi mengikuti sudut ayun
   tx,ty=round(4*math.cos(kang)),round(-4*math.sin(kang))
   LN(d,"weapon",kx1,ky1,kx1+tx,ky1+ty,kcol)
   mx,my=kx0+round((klen-4)*math.sin(kang)),ky0+round((klen-4)*math.cos(kang))
   LN(d,"weapon",mx,my,mx+round(3*math.cos(kang)),my-round(3*math.sin(kang)),kcol)
  fist(d,"weapon",hx,hy+1,1,c["skin"],c["skin_d"],grip=True)
 else:
  # belati stabil rigid di genggaman: sudut tetap relatif kepalan,
  # hanya ikut bob tangan (tidak berayun bebas seperti rantai)
  R(d,"weapon",hx-1,hy+2,hx+3,hy+6,"#22221C")
  P(d,"weapon",[(hx+1,hy+5),(hx+5,hy+5),(hx+13,hy+14),(hx+14,hy+17),(hx+5,hy+10)],"#C2C7CE")
  LN(d,"weapon",hx+5,hy+8,hx+11,hy+14,BLOOD)
  fist(d,"weapon",hx,hy+1,1,c["skin"],c["skin_d"],grip=True)
 d.layer("outline").selout(INK,light_dir=(1,-1),composite_mode=True)

# --- v144: arah bawah/atas + pose battle (konsisten rambut/topi/hood) ---
def head_back(d,name,c,cx,top):
 # Tampak belakang: TIDAK ada wajah. Rambut/topi/hood massa utuh
 # menyatu ke bahu; Sela tidak botak dari belakang/samping-atas.
 if name=="sela":
  # mahkota -> punggung -> pinggang, ujung berlapis bergelombang
  P(d,"hair_back",[(cx-9,top+2),(cx-6,top-3),(cx+6,top-3),(cx+9,top+2),(cx+11,top+20),(cx+10,top+48),(cx+6,top+42),(cx+3,top+52),(cx,top+44),(cx-3,top+52),(cx-6,top+42),(cx-10,top+48),(cx-11,top+20)],"#2A1D4A")
  P(d,"hair_back",[(cx-9,top+2),(cx-6,top-3),(cx-4,top-3),(cx-5,top+44),(cx-10,top+48),(cx-11,top+20)],"#463078")
  P(d,"hair_back",[(cx+5,top-3),(cx+9,top+2),(cx+11,top+20),(cx+10,top+48),(cx+6,top+42),(cx+5,top+10)],"#1C1236")
  LN(d,"hair_back",cx,top-2,cx,top+40,"#17102E")  # belahan tengah belakang
  for dx in (-7,-4,4,7):
   LN(d,"hair_back",cx+dx,top+4,cx+dx+(1 if dx>0 else -1),top+40,"#5A4496" if dx<0 else "#38265E")
  LN(d,"hair_back",cx-8,top+1,cx+8,top+1,"#5A4496")  # rim mahkota
 elif name=="garam":
  # hood runcing belakang menyatu cape; tali masker di sisi, tanpa wajah
  P(d,"headgear",[(cx+1,top-9),(cx+10,top+3),(cx+11,top+22),(cx+7,top+30),(cx-7,top+30),(cx-11,top+22),(cx-10,top+3)],"#2E2E26")
  P(d,"headgear",[(cx+1,top-9),(cx-10,top+3),(cx-11,top+22),(cx-7,top+30),(cx-3,top+8)],"#4C4C40")
  LN(d,"headgear",cx-8,top+5,cx-8,top+24,"#7A7A66")
  LN(d,"headgear",cx+1,top-8,cx+2,top+26,"#1E1E18")  # jahitan tengah hood
  LN(d,"headgear",cx-6,top+12,cx-4,top+26,"#23231C"); LN(d,"headgear",cx+7,top+12,cx+5,top+26,"#23231C")
  R(d,"head",cx-9,top+14,cx-7,top+17,"#5E5644"); R(d,"head",cx+7,top+14,cx+9,top+17,"#5E5644")  # tali masker
 else:
  # topi belakang: crown+band+brim sama seperti depan, rambut/janggut
  # turun di bawah brim ke leher (tidak botak, tidak ada wajah)
  hair="#33220F" if name=="hero" else "#2E2114"
  P(d,"hair_back",[(cx-8,top+4),(cx+8,top+4),(cx+7,top+18),(cx+4,top+23),(cx-4,top+23),(cx-7,top+18)],hair)
  P(d,"hair_back",[(cx-8,top+4),(cx-5,top+4),(cx-5,top+20),(cx-7,top+18)],"#57432A" if name=="bram" else "#4A3520")
  for dx in (-4,-1,3):
   LN(d,"hair_back",cx+dx,top+7,cx+dx,top+19,"#7A6A50" if name=="bram" and dx!=3 else hair)
  if name=="bram":  # cambang/janggut membungkus sisi rahang dari belakang
   P(d,"hair_front",[(cx-9,top+8),(cx-6,top+8),(cx-6,top+26),(cx-9,top+22)],"#2E2114")
   P(d,"hair_front",[(cx+6,top+8),(cx+9,top+8),(cx+9,top+22),(cx+6,top+26)],"#241A0E")
  R(d,"head",cx-3,top+19,cx+3,top+24,c["skin_d"])  # tengkuk
  P(d,"headgear",[(cx-14,top+4),(cx-8,top+2),(cx+8,top+2),(cx+14,top+4),(cx+11,top+6),(cx-11,top+6)],c["coat_d"])
  P(d,"headgear",[(cx-8,top+3),(cx-7,top-6),(cx-3,top-8),(cx+6,top-7),(cx+8,top+3)],c["coat"])
  P(d,"headgear",[(cx-8,top+3),(cx-7,top-6),(cx-3,top-8),(cx-3,top+3)],c["coat_l"])
  R(d,"headgear",cx-8,top,cx+8,top+3,c["accent"] if name=="bram" else "#2E2012")
  if name=="bram": R(d,"headgear",cx+4,top,cx+7,top+2,GOLD_L)
  LN(d,"headgear",cx-3,top-7,cx-3,top,"#1E1408")  # jahitan crown belakang

def dir_body(d,name,mode,phase=-1,pose=""):
 # mode down/up jalan 8 frame; pose battle: windup/contact/hit/death.
 # Siku menekuk mengikuti ayunan tangan, kepalan+prop lag pendulum,
 # hem mantel tertinggal, kaki kontak/angkat bergantian.
 c=CH[name]; cx=40; sh,wa,hem=c["sh"],c["waist"],c["hem"]
 back=(mode=="up")
 moving=phase>=0 and pose==""
 t=(phase/8.0) if moving else 0.0
 bob=round(biped_bob(t)) if moving else (2 if pose in ("hit","hit2") else (1 if pose in ("recover","stance1","stance3") else (0 if pose not in ("stance2",) else -1)))
 sway=round(math.sin(t*2*math.pi)*2) if moving else (4 if pose=="contact2" else (3 if pose=="contact" else (-4 if pose=="windup2" else (-3 if pose=="windup" else (-2 if pose in ("hit","hit2","death2") else (2 if pose=="recover" else (1 if pose in ("stance","stance1","stance2","stance3") else 0)))))))
 hunch=3 if name=="garam" else (6 if pose in ("hit2","windup2") else (4 if pose in ("hit","death","death2","death3") else (2 if pose in ("stance","stance1","stance2","stance3","recover") else 0)))
 top=10+hunch+bob; sy=34+hunch+bob
 if pose=="death": top+=14; sy+=14
 if pose=="death2": top+=24; sy+=24
 if pose=="death3": top+=38; sy+=38
 EL(d,"shadow",cx-19,102,cx+19,108,"#0D0A13")
 if pose in ("death","death2","death3"):
  EL(d,"shadow",cx-24,100,cx+24,109,BLOOD_D); EL(d,"shadow",cx-12,103,cx+18,108,BLOOD); drips(d,cx+10,96,3,7)
 # massa belakang / cape
 if name=="sela" and not back:
  P(d,"hair_back",[(cx-9,top-1),(cx+9,top-1),(cx+11,top+18),(cx+9,top+46),(cx+5,top+40),(cx+6,top+12),(cx-6,top+12),(cx-5,top+40),(cx-9,top+46),(cx-11,top+18)],"#2A1D4A")
 elif name!="sela":
  laghem=round(math.sin((t-0.08)*2*math.pi)*3) if moving else 0
  P(d,"cape_back",[(cx-sh,sy),(cx+sh,sy),(cx+hem+3+laghem,92),(cx+8,88),(cx,94),(cx-9,88),(cx-hem-3+laghem,92)],c["coat_d"])
 pants_l={"hero":"#4A3A28","sela":"#2E2152","bram":"#423218","garam":"#3E3E34"}[name]
 # kaki: depan (bawah) ujung sepatu ke kamera; belakang tumit+sol
 legs=[]
 for side in (-1,1):
  if pose in ("death","death2","death3"):
   fx=cx+side*(13 if pose=="death" else (19 if pose=="death2" else 25)); fy=102; kx=cx+side*(9 if pose=="death" else 14); ky=94 if pose=="death" else 99
  elif pose in ("contact","contact2","stance","stance1","stance2","stance3","recover","recover2","windup","windup2"):
   fx=cx+(16 if side>0 else -11); fy=103 if side>0 else 99; kx=cx+side*9; ky=87
  elif moving:
   s=math.sin(t*2*math.pi+(0 if side>0 else math.pi))
   fwd=(s+1)/2
   fx=cx+side*(10-round(fwd*5)); fy=94+round(fwd*9)
   kx=cx+side*(8-round(fwd*2)); ky=85-round(max(0.0,-s)*7)
  else:
   fx=cx+side*8; fy=102; kx=cx+side*7; ky=85
  legs.append((fy,side,fx,kx,ky))
 for fy,side,fx,kx,ky in sorted(legs):
  layer="leg_far" if fy<100 else "leg_near"
  col=pants_l if side>0 else c["pants"]
  hipy=92 if pose in ("death","death2","death3") else 70
  C(d,layer,cx+side*5,hipy,kx,ky,5,4,col)
  C(d,layer,kx,ky,fx,fy-5,4,3,col)
  LN(d,layer,cx+side*5+2,hipy+4,kx+2,ky,c["coat_l"] if side>0 else pants_l)
  LN(d,layer,kx-3,ky,kx+3,ky+1,"#0B0710")
  if back:  # tumit belakang: sepatu sempit, sol+hak terbaca
   P(d,layer,[(fx-4,fy-6),(fx+4,fy-6),(fx+5,fy-1),(fx-5,fy-1)],c["boots"])
   R(d,layer,fx-5,fy-1,fx+5,fy+1,"#0B0710"); LN(d,layer,fx-3,fy-5,fx+3,fy-5,c["coat_l"])
  else:  # ujung sepatu ke kamera: lebar, kilap ujung
   P(d,layer,[(fx-5,fy-6),(fx+5,fy-6),(fx+7,fy),(fx-7,fy)],c["boots"])
   LN(d,layer,fx-4,fy-5,fx+4,fy-5,c["coat_l"]); R(d,layer,fx-7,fy,fx+7,fy+2,"#0B0710")
 R(d,"leg_near",cx-1,74,cx+1,98,"#0B0710")
 # torso (depan: lapel/dada; belakang: jahitan punggung, tanpa dada)
 hempts=[(cx-hem,92),(cx-hem+5,85),(cx-5,91),(cx,86),(cx+5,91),(cx+hem-5,85),(cx+hem,92)]
 P(d,"torso",[(cx-sh+sway,sy+4),(cx-sh+3+sway,sy-2),(cx+sh-3+sway,sy-2),(cx+sh+sway,sy+4),(cx+wa+2,58+bob),(cx+hem-2,76)]+list(reversed(hempts))+[(cx-hem+2,76),(cx-wa-2,58+bob)],c["coat"])
 P(d,"torso",[(cx-sh+sway,sy+3),(cx-4+sway,sy-1),(cx-5,88),(cx-hem+5,84),(cx-hem+2,76),(cx-wa-2,58+bob)],c["coat_l"])
 P(d,"torso",[(cx+6+sway,sy-1),(cx+sh+sway,sy+3),(cx+wa+2,58+bob),(cx+hem-2,76),(cx+hem-5,84),(cx+6,89)],c["coat_d"])
 if back:
  LN(d,"torso",cx+sway,sy+2,cx,86,c["coat_d"])  # jahitan tengah punggung
  LN(d,"torso",cx-wa,sy+10,cx-3,72,c["coat_d"]); LN(d,"torso",cx+wa,sy+10,cx+3,72,c["coat_d"])  # belikat
  if name=="hero":  # ekor syal merah lag di punggung
   lag1=math.sin((t-0.10)*2*math.pi) if moving else 0.3
   P(d,"torso",[(cx-5,sy-3),(cx+5,sy-3),(cx+3+round(4*lag1),sy+20),(cx-2+round(5*lag1),sy+24),(cx-5,sy+8)],"#5E161C")
   R(d,"torso",cx-8,sy-4,cx+8,sy,c["accent"])
  if name=="bram": R(d,"torso",cx-6,sy+8,cx+6,sy+20,c["coat_d"]); LN(d,"torso",cx-6,sy+8,cx+6,sy+8,c["coat_l"])  # panel punggung
  if name=="garam":
   for i in range(3): LN(d,"torso",cx-6+i*6,46+bob+i*2,cx-4+i*6,52+bob+i*2,STEEL)
 else:
  P(d,"torso",[(cx-6+sway,sy),(cx+6+sway,sy),(cx+sway,54+bob)],c["shirt"])
  P(d,"torso",[(cx-10+sway,sy),(cx-3+sway,sy),(cx-1+sway,52+bob),(cx-8+sway,46+bob)],c["coat_d"])
  P(d,"torso",[(cx+10+sway,sy),(cx+3+sway,sy),(cx+1+sway,52+bob),(cx+8+sway,46+bob)],c["coat_d"])
  if name=="hero":
   R(d,"torso",cx-8+sway,sy-3,cx+8+sway,sy+1,c["accent"])
   LN(d,"torso",cx-9+sway,44+bob,cx+9+sway,60+bob,"#2E2012")
   for i in range(4): PX(d,"torso",cx-6+sway+i*4,47+bob+i*3,GOLD)
  if name=="sela": PX(d,"torso",cx+sway,sy+7,GOLD_L)
  if name=="bram":
   for y in (42,49,56):
    PX(d,"torso",cx-8+sway,y+bob,GOLD_L); PX(d,"torso",cx+8+sway,y+bob,GOLD)
  if name=="garam":
   LN(d,"torso",cx-10+sway,42+bob,cx+10+sway,58+bob,"#1E1E18")
   for i in range(3): LN(d,"torso",cx-6+sway+i*6,46+bob+i*4,cx-4+sway+i*6,50+bob+i*4,STEEL)
 for dx in (-11,-5,6,11):
  if abs(dx)<hem: LN(d,"torso",cx+dx,62+bob,cx+dx+(1 if dx>0 else -1),84,c["coat_d"])
 # sabuk identitas (sama depan/belakang)
 R(d,"torso",cx-wa-2,60+bob,cx+wa+2,64+bob,"#17102E" if name=="sela" else "#140C05")
 if not back:
  if name=="sela": EL(d,"torso",cx-3,59+bob,cx+3,65+bob,STEEL)
  elif name=="bram": R(d,"torso",cx-5,59+bob,cx+5,65+bob,STEEL_D)
  elif name=="hero": R(d,"torso",cx-3,60+bob,cx+3,64+bob,GOLD)
 splat(d,cx-hem+6,80,seed=len(name)+phase); splat(d,cx+7,76,seed=2+phase)
 if pose in ("hit","hit2","death","death2","death3"):
  for i in range(15): PX(d,"gore",cx-7+i,42+bob+i//2,BLOOD_B); PX(d,"gore",cx-7+i,45+bob+i//2,BLOOD_D)
  drips(d,cx,52+bob,4,12 if pose!="hit" else 10); splat(d,cx+8,66+bob,seed=5,s=2)
 # lengan: ayunan berlawanan kaki, siku dari geometri bahu-tangan
 hands={}
 prop_side={"hero":-1,"sela":-1,"bram":-1,"garam":1}[name]
 for side in (-1,1):
  layer="arm_far" if side<0 else "arm_near"
  shoulder=(cx+side*(sh-1)+sway,sy+4)
  if pose in ("death","death2","death3"):
   elbow=(cx+side*(sh+9),sy+22); hand=(cx+side*(sh+13),101)
  elif pose=="contact" and side==1:
   elbow=(cx+side*(sh+12),sy+16); hand=(cx+side*(sh+20),sy+26)
  elif pose=="contact2" and side==1:  # follow-through menyapu turun
   elbow=(cx+side*(sh+13),sy+24); hand=(cx+side*(sh+17),sy+38)
  elif pose in ("windup","windup2") and side==prop_side:
   elbow=(cx+side*(sh+10),sy+(2 if pose=="windup2" else 6)); hand=(cx+side*(sh+(3 if pose=="windup2" else 6)),sy-(12 if pose=="windup2" else 6))
  elif pose in ("recover","recover2") and side==1:
   elbow=(cx+side*(sh+9),sy+20); hand=(cx+side*(sh+(13 if pose=="recover" else 8)),sy+(30 if pose=="recover" else 34))
  elif pose in ("stance","stance1","stance2","stance3"):
   br={"stance":0,"stance1":1,"stance2":2,"stance3":1}[pose]
   elbow=(cx+side*(sh+7),sy+16+br); hand=(cx+side*(sh+(10 if side==prop_side else 6)),sy+(20-br if side==prop_side else 28))
  elif pose in ("hit","hit2"):
   elbow=(cx+side*(sh+11),sy+12); hand=(cx+side*(sh+(16 if pose=="hit2" else 13)),sy+(-4 if pose=="hit2" else 2))
  elif moving:
   s=math.sin(t*2*math.pi+(math.pi if side>0 else 0))
   hand=(cx+side*(sh+4+round(s*3)),69+bob+round(s*7))
   elbow=solve_elbow(shoulder,(hand[0],hand[1]-2),16,17,pole=(side*0.35,1.0))
   elbow=(round(elbow[0]),round(elbow[1]))
  else:
   elbow=(cx+side*(sh+6),54+bob); hand=(cx+side*(sh+5),72+bob)
  hands[side]=hand
  arm(d,c,side,shoulder,elbow,hand,layer)
 # kepala
 if back: head_back(d,name,c,cx+sway,top)
 else: head_front(d,name,c,cx+sway,top,"idle")
 if pose in ("hit","hit2") and not back:
  LN(d,"gore",cx+5+sway,top+9,cx+5+sway,top+17,BLOOD)
 # prop berfisika: lag terhadap ayunan (offset pendulum kecil)
 if pose not in ("death","death2","death3"):
  lagp=round(math.sin((t-0.12)*2*math.pi)*2) if moving else (3 if pose=="recover" else (-3 if pose=="contact2" else 0))
  hl=(hands[-1][0]+lagp,hands[-1][1]); hr=(hands[1][0]+lagp,hands[1][1])
  prop_front(d,name,hl,hr)
 else:
  # prop terlepas di lantai dekat tangan
  if name=="hero":
   R(d,"weapon",cx-26,96,cx-18,98,"#241812"); R(d,"weapon",cx-26,98,cx-18,106,AMBER)
  elif name=="sela":
   for i in range(8):
    a=i/8*2*math.pi; PX(d,"weapon",int(cx-20+6*math.cos(a)),int(102+3*math.sin(a)),STEEL)
  elif name=="bram":
   for i in range(10):
    a=i/10*2*math.pi; PX(d,"weapon",int(cx+20+5*math.cos(a)),int(102+3*math.sin(a)),GOLD)
   R(d,"weapon",cx+25,101,cx+34,103,GOLD)
  else:
   LN(d,"weapon",cx+12,102,cx+26,105,"#C2C7CE"); LN(d,"weapon",cx+14,103,cx+24,105,BLOOD)
 d.layer("outline").selout(INK,light_dir=(-1,-1),composite_mode=True)


LAYERS=["shadow","cape_back","hair_back","leg_far","arm_far","torso","leg_near","head","hair_front","headgear","arm_near","weapon","gore","outline"]
NAMES=["hero","sela","bram","garam"]; store={}; qa={}
REPO=os.path.expanduser("~/workspace/game-dev/penjara-tudor-godot")

# v145 ARTSTYLE Klein: horror dark retro dithered, palet terbatas
# hitam / hijau kekuningan busuk / merah darah / krem tulang.
# Orisinal: kuantisasi palet + Bayer dither pada luminansi.
PAL145=[(11,13,8),(24,30,18),(38,48,28),(74,84,40),(122,132,62),(168,170,96),(217,207,180),(236,226,196),(66,8,16),(126,20,32),(180,35,48),(201,168,58),(176,138,94),(92,74,52),(52,58,44),(140,150,110)]
BAYER=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
def dither145(im):
 im=im.convert("RGBA"); px=im.load(); w,h=im.size
 for y in range(h):
  for x in range(w):
   r,g,b,a=px[x,y]
   if a<128: continue
   lum=(r*0.35+g*0.45+b*0.20)
   dith=(BAYER[y%4][x%4]/16.0-0.5)*36.0
   # geser hue ke hijau busuk: hijau naik, biru turun, merah dipertahankan untuk darah
   rr=min(255,max(0,r*0.92+dith*0.4)); gg=min(255,max(0,g*1.02+lum*0.06+dith*0.4)); bb=min(255,max(0,b*0.62+dith*0.3))
   best=min(PAL145,key=lambda c:(c[0]-rr)**2+(c[1]-gg)**2*1.15+(c[2]-bb)**2)
   px[x,y]=best+(255,)
 return im
# v145 sheet party 52 frame 80x112: 0-35 sama v144, 36-39 idle
# samping nyata napas, 40 recover, 41 recover2, 42 hit2, 43 death2,
# 44 death3, 45 contact2, 46 windup2, 47 idle samping luka,
# 48-51 stance battle napas.
for name in NAMES:
 doc=SpriteDocument(W,H,default_fps=8); doc.ensure_rig_layers(LAYERS)
 front(doc,name,"idle")
 for ph in range(12): doc.add_frame(copy=False); side(doc,name,ph)
 doc.add_frame(copy=False); front(doc,name,"wounded")
 doc.add_frame(copy=False); front(doc,name,"severed")
 for ph in range(8): doc.add_frame(copy=False); dir_body(doc,name,"down",ph)
 doc.add_frame(copy=False); dir_body(doc,name,"up",-1)
 for ph in range(8): doc.add_frame(copy=False); dir_body(doc,name,"up",ph)
 for pose in ("windup","contact","hit","death"):
  doc.add_frame(copy=False); dir_body(doc,name,"down",-1,pose)
 for k in range(4): doc.add_frame(copy=False); side(doc,name,0,idle=k)
 for pose in ("recover","recover2","hit2","death2","death3","contact2","windup2"):
  doc.add_frame(copy=False); dir_body(doc,name,"down",-1,pose)
 doc.add_frame(copy=False); side(doc,name,0,idle=1); splat(doc,46,58,seed=7,s=2); drips(doc,46,64,4,12)
 for pose in ("stance","stance1","stance2","stance3"):
  doc.add_frame(copy=False); dir_body(doc,name,"down",-1,pose)
 frames=[dither145(doc.composite(i+1)) for i in range(52)]; store[name]=frames
 sheet=Image.new("RGBA",(W*52,H),(0,0,0,0))
 for i2,f in enumerate(frames): sheet.paste(f,(i2*W,0),f)
 sheet.save(os.path.join(REPO,"assets/art",f"{name}_kombo_sheet.png"))
 for label,idx in (("idle",0),("idle_samping",37),("walk",4),("windup2",46),("contact2",45),("recover",40),("hit2",42),("death3",44),("stance",49)):
  r=audit_image(frames[idx])
  qa[f"{name}_{label}"]={"status":r["status"],"colors":r["palette"].get("unique_colors"),
   "semi":r["antialiasing"].get("semi_transparent_pixels"),"orphans":r["orphan_pixels"].get("orphan_count")}
 print(name,"52 frame ok")

# ===== v145 sheet BARU musuh/boss/NPC 28 frame 96x128 =====
# 0 idle-bawah 1-4 idle samping napas 5-8 walk samping 9 idle-atas
# 10-13 walk atas 14-17 walk bawah 18 stance 19 windup 20 windup2
# 21 contact 22 contact2 23 recover 24 hit 25 hit2 26 death 27 death3
# Mature: kepala kecil relatif bahu lebar, rahang tegas, mata cekung,
# ekspresi per pose, volume cahaya kiri/bayang kanan, siku+kepalan
# genggam, prop pendulum lag per frame, gore luka/hit/death.
FW,FH=96,128
FOE={
 "guard":dict(skin="#C79A6E",coat="#3E4652",coat_d="#22262E",coat_l="#5E6A7A",accent="#7E1F24",pants="#2A2E36",sh=19,gear="helm",prop="spear"),
 "cultist":dict(skin="#D8B9A4",coat="#33244E",coat_d="#1C1230",coat_l="#4E3870",accent="#6E1420",pants="#241A3E",sh=15,gear="hood",prop="lantern",mask=True),
 "boss":dict(skin="#B9855A",coat="#3A1418",coat_d="#1E0A0C",coat_l="#5E2228",accent="#C9922A",pants="#241014",sh=24,gear="crown",prop="chain"),
 "wraith":dict(skin="#CFC4B0",coat="#2A2E3E",coat_d="#14161F",coat_l="#454C66",accent="#7E1420",pants="#1C1F2A",sh=16,gear="hood",prop="claws",mask=True,float=True),
 "sela_wraith":dict(skin="#D8B9A4",coat="#241A42",coat_d="#120C26",coat_l="#3E2C6E",accent="#6E1420",pants="#1C1434",sh=14,gear="hair",prop="chain",float=True),
 "sipir":dict(skin="#C79A6E",coat="#2E3A2E",coat_d="#18221A",coat_l="#46584A",accent="#C9922A",pants="#222A22",sh=19,gear="cap",prop="keys"),
 "sipir_isolasi":dict(skin="#B8A888",coat="#37402E",coat_d="#1E2618",coat_l="#55624A",accent="#9AB87A",pants="#2A3224",sh=18,gear="hood",prop="chain"),
 "sipir_sumur":dict(skin="#A8B0A4",coat="#24383E",coat_d="#122024",coat_l="#3A565E",accent="#7E1F24",pants="#1A2A2E",sh=20,gear="cap",prop="lantern"),
 "penakar":dict(skin="#C2A684",coat="#46351C",coat_d="#281C0E",coat_l="#6B532C",accent="#C9922A",pants="#332612",sh=17,gear="hat",prop="scale"),
 "prisoner":dict(skin="#B9855A",coat="#5A5044",coat_d="#36302A",coat_l="#7A6E5E",accent="#7E1420",pants="#403830",sh=16,gear="hair",prop="shackle"),
 "petugas":dict(skin="#C79A6E",coat="#2E3448",coat_d="#1A1E2C",coat_l="#46506E",accent="#C9922A",pants="#242838",sh=16,gear="cap",prop="book"),
 "pemuja":dict(skin="#D8B9A4",coat="#4A2E3E",coat_d="#2A1A24",coat_l="#6B4658",accent="#E8B84B",pants="#38242E",sh=14,gear="hood",prop="candle"),
 "tahanan2":dict(skin="#C2A684",coat="#6B5A44",coat_d="#40362A",coat_l="#8A7658",accent="#7E1420",pants="#4A3E30",sh=15,gear="bandage",prop="knife"),
 "pendengar":dict(skin="#D8B9A4",coat="#2E4038",coat_d="#18261F",coat_l="#465E52",accent="#C9922A",pants="#22302A",sh=15,gear="hood",prop="trumpet"),
}
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))+(255,)
def seg(d,a,b,w,c): d.line([a,b],fill=hx(c),width=w); d.ellipse([a[0]-w/2,a[1]-w/2,a[0]+w/2,a[1]+w/2],fill=hx(c)); d.ellipse([b[0]-w/2,b[1]-w/2,b[0]+w/2,b[1]+w/2],fill=hx(c))
def fist2(d,x,y,skin,sd):
 d.ellipse([x-5,y-4,x+5,y+5],fill=hx(skin),outline=hx(INK))
 for i in range(3): d.line([x-3+i*3,y-3,x-3+i*3,y+2],fill=hx(sd),width=1)
 d.ellipse([x-4,y-4,x,y],fill=hx("#EBC79C"))
def blood(d,cx,cy,n=8,seed=1,spread=14):
 rnd=random.Random(seed)
 for i in range(n):
  x=cx+rnd.randint(-spread,spread); y=cy+rnd.randint(-8,10)
  d.ellipse([x-2,y-1,x+2,y+2],fill=hx(BLOOD if i%2 else BLOOD_D))
 d.line([cx-8,cy-6,cx+9,cy+4],fill=hx(BLOOD_B),width=2); d.line([cx-8,cy-3,cx+9,cy+7],fill=hx(BLOOD_D),width=2)
 for dx in (-6,0,7): d.line([cx+dx,cy+6,cx+dx,cy+16],fill=hx(BLOOD_D),width=2); d.point((cx+dx,cy+18),fill=hx(BLOOD))
def prop_draw(d,kind,c,hand,ang,pose,drop=False):
 x,y=hand; pr=c["prop"]
 if drop: y=118; x=x+14
 tip=(x+round(26*math.sin(ang)),y+round(26*math.cos(ang)))
 if pr=="spear":
  a2=ang-0.5 if pose not in ("windup","windup2") else ang+0.9
  seg(d,(x-round(20*math.sin(a2)),y+round(20*math.cos(a2))),(x+round(34*math.sin(a2)),y-round(34*math.cos(a2))),4,"#4A3520")
  tx,ty=x+round(40*math.sin(a2)),y-round(40*math.cos(a2)); d.polygon([(tx-4,ty+6),(tx+4,ty+6),(tx,ty-8)],fill=hx(STEEL),outline=hx(INK))
 elif pr in ("lantern","candle"):
  seg(d,(x,y),tip,2,"#241812")
  d.rectangle([tip[0]-6,tip[1],tip[0]+6,tip[1]+15],fill=hx("#241812"),outline=hx(INK))
  d.rectangle([tip[0]-4,tip[1]+3,tip[0]+4,tip[1]+12],fill=hx(AMBER))
  fx=tip[0]-round(3*math.sin(ang)); d.polygon([(fx-2,tip[1]+11),(fx,tip[1]+4),(fx+2,tip[1]+11)],fill=hx("#FFF0BC"))
 elif pr in ("chain","shackle"):
  px,py=x,y
  for i in range(8):
   sa=ang+0.35*math.sin(i*0.9+ang*3)
   nx,ny=px+round(5*math.sin(sa)),py+round(5*math.cos(sa))
   d.ellipse([nx-3,ny-3,nx+3,ny+3],outline=hx(STEEL if i%2 else STEEL_D),width=2); px,py=nx,ny
  d.ellipse([px-4,py-2,px+4,py+6],fill=hx(STEEL_D),outline=hx(INK))
 elif pr=="keys":
  seg(d,(x,y),tip,2,GOLD)
  d.ellipse([tip[0]-7,tip[1]-2,tip[0]+7,tip[1]+12],outline=hx(GOLD_L),width=3)
  for k,ka in enumerate((ang-0.4,ang+0.35)):
   kx,ky=tip[0]+(4 if k else -4),tip[1]+10
   ex,ey=kx+round(14*math.sin(ka)),ky+round(14*math.cos(ka)); seg(d,(kx,ky),(ex,ey),3,GOLD if k else "#9A6E1E")
   d.line([ex,ey,ex+5,ey-2],fill=hx(GOLD_L),width=3)
 elif pr=="knife":
  d.rectangle([x-2,y-2,x+3,y+6],fill=hx("#22221C"))
  d.polygon([(x+1,y+5),(x+6,y+5),(x+16,y+16),(x+17,y+20),(x+6,y+12)],fill=hx("#C2C7CE"),outline=hx(INK))
  d.line([x+6,y+9,x+13,y+16],fill=hx(BLOOD),width=2)
 elif pr=="book":
  d.polygon([(x-3,y-2),(x+15,y-6),(x+17,y+12),(x-1,y+16)],fill=hx("#5E2228"),outline=hx(INK))
  d.polygon([(x+1,y),(x+13,y-3),(x+14,y+10),(x+2,y+13)],fill=hx("#E4D8B8"))
  for i in range(3): d.line([x+3,y+2+i*4,x+12,y+i*4],fill=hx("#5A6A7A"),width=1)
 elif pr=="scale":
  seg(d,(x,y),(x,y-22),3,STEEL_D); seg(d,(x-18,y-22+round(4*math.sin(ang))),(x+18,y-22-round(4*math.sin(ang))),3,GOLD)
  for sx in (-18,18):
   py2=y-22+(round(4*math.sin(ang)) if sx<0 else -round(4*math.sin(ang)))
   d.line([x+sx,py2,x+sx,py2+10],fill=hx(STEEL),width=2)
   d.pieslice([x+sx-9,py2+6,x+sx+9,py2+18],0,180,fill=hx(GOLD),outline=hx(INK))
 elif pr=="claws":
  for i in range(3):
   d.polygon([(x-4+i*4,y+2),(x+i*4,y+2),(x-2+i*5,y+18)],fill=hx("#D9CFB4"),outline=hx(INK))
 elif pr=="trumpet":
  d.polygon([(x,y),(x+20,y-10),(x+24,y+8),(x+4,y+8)],fill=hx(GOLD),outline=hx(INK))
  d.ellipse([x+16,y-11,x+27,y+9],fill=hx(GOLD_L),outline=hx(INK))
def head_draw(d,kind,c,cx,top,view,pose):
 skin=c["skin"]; sd="#8A6A4A"
 if view=="back":
  d.ellipse([cx-9,top,cx+9,top+20],fill=hx("#33261A" if c["gear"]!="hood" else c["coat_d"]),outline=hx(INK))
  if c["gear"]=="hair": d.polygon([(cx-10,top),(cx+10,top),(cx+12,top+44),(cx+5,top+38),(cx,top+46),(cx-6,top+38),(cx-12,top+44)],fill=hx("#2A1D4A"))
  if c["gear"] in ("helm","crown","cap","hat"):
   d.rectangle([cx-11,top+2,cx+11,top+8],fill=hx(c["coat_d"]),outline=hx(INK))
  return
 if view=="side":
  d.polygon([(cx-6,top+2),(cx+5,top+2),(cx+8,top+7),(cx+7,top+10),(cx+10,top+13),(cx+10,top+15),(cx+7,top+16),(cx+8,top+19),(cx+4,top+22),(cx-4,top+18)],fill=hx(skin),outline=hx(INK))
  d.polygon([(cx-6,top+4),(cx-1,top+6),(cx-1,top+17),(cx-4,top+18)],fill=hx(sd))
  if pose in ("hit","hit2","death","death3"):
   d.line([cx+3,top+9,cx+7,top+13],fill=hx(INK),width=2); d.line([cx+7,top+9,cx+3,top+13],fill=hx(INK),width=2)
  else:
   d.rectangle([cx+3,top+9,cx+7,top+12],fill=hx("#1E130C")); d.point((cx+5,top+10),fill=hx("#EADFC6"))
   brow=3 if pose in ("windup","windup2","contact","contact2","stance") else 0
   d.line([cx+2,top+8-brow,cx+8,top+8+brow],fill=hx(INK),width=2)
  d.line([cx+4,top+18,cx+8,top+17 if pose in ("windup","contact") else top+18],fill=hx("#3E241A"),width=2)
 else:
  d.polygon([(cx-9,top+2),(cx+9,top+2),(cx+8,top+12),(cx+5,top+19),(cx+1,top+22),(cx-3,top+22),(cx-6,top+19),(cx-8,top+12)],fill=hx(skin),outline=hx(INK))
  d.polygon([(cx+3,top+2),(cx+9,top+2),(cx+8,top+12),(cx+5,top+19),(cx+1,top+22)],fill=hx(sd))
  d.polygon([(cx-9,top+2),(cx-6,top+2),(cx-6,top+16),(cx-8,top+12)],fill=hx("#EBC79C"))
  for sx in (-1,1):
   ex=cx+sx*5
   if pose in ("hit","hit2","death","death3"):
    d.line([ex-2,top+9,ex+2,top+13],fill=hx(INK),width=2); d.line([ex+2,top+9,ex-2,top+13],fill=hx(INK),width=2)
   else:
    d.rectangle([ex-3,top+9,ex+2,top+12],fill=hx("#1E130C")); d.point((ex,top+10),fill=hx("#EADFC6"))
    brow=2 if pose in ("windup","windup2","contact","contact2","stance") else (-1 if pose=="recover" else 0)
    d.line([ex-3,top+7-brow*sx,ex+3,top+7+brow*sx],fill=hx(INK),width=2)
  d.line([cx,top+12,cx-1,top+16],fill=hx(sd),width=2)
  if pose in ("windup","windup2","contact","hit","hit2"):
   d.rectangle([cx-3,top+18,cx+3,top+21],fill=hx("#2A140E")); d.line([cx-3,top+19,cx+3,top+19],fill=hx(BONE),width=1)
  else: d.line([cx-3,top+19,cx+3,top+19],fill=hx("#3E241A"),width=2)
  if kind=="boss": d.line([cx+6,top+8,cx+8,top+16],fill=hx("#A97854"),width=2)
 g=c["gear"]
 if g=="hood":
  d.polygon([(cx,top-8),(cx+13,top+4),(cx+12,top+24),(cx+8,top+14),(cx+8,top+2),(cx-8,top+2),(cx-8,top+14),(cx-12,top+24),(cx-13,top+4)],fill=hx(c["coat_d"]),outline=hx(INK))
  d.polygon([(cx,top-8),(cx-13,top+4),(cx-12,top+24),(cx-8,top+14),(cx-8,top+2)],fill=hx(c["coat_l"]))
 elif g=="helm":
  d.pieslice([cx-11,top-6,cx+11,top+14],180,360,fill=hx(STEEL_D),outline=hx(INK))
  d.rectangle([cx-12,top+3,cx+12,top+7],fill=hx(STEEL),outline=hx(INK)); d.rectangle([cx-2,top-8,cx+2,top+4],fill=hx(c["accent"]))
 elif g=="crown":
  d.polygon([(cx-12,top+6),(cx-12,top-6),(cx-6,top+1),(cx,top-9),(cx+6,top+1),(cx+12,top-6),(cx+12,top+6)],fill=hx("#3A2E1A"),outline=hx(INK))
  for dx in (-7,0,7): d.point((cx+dx,top+3),fill=hx(BLOOD_B))
 elif g=="cap":
  d.pieslice([cx-10,top-4,cx+10,top+12],180,360,fill=hx(c["coat"]),outline=hx(INK))
  d.rectangle([cx-13,top+4,cx+13,top+8],fill=hx(c["coat_d"]),outline=hx(INK)); d.point((cx,top+1),fill=hx(GOLD_L))
 elif g=="hat":
  d.rectangle([cx-14,top+4,cx+14,top+8],fill=hx(c["coat_d"]),outline=hx(INK))
  d.rectangle([cx-8,top-7,cx+8,top+5],fill=hx(c["coat"]),outline=hx(INK)); d.rectangle([cx-8,top+1,cx+8,top+5],fill=hx(c["accent"]))
 elif g=="bandage":
  d.rectangle([cx-9,top+1,cx+9,top+7],fill=hx("#D9CFB4"),outline=hx(INK))
  d.line([cx-9,top+4,cx+9,top+4],fill=hx(BLOOD),width=2)
 elif g=="hair":
  hc="#2A1D4A" if kind=="sela_wraith" else "#33261A"; hl="#463078" if kind=="sela_wraith" else "#57432A"
  d.polygon([(cx-10,top-1),(cx+10,top-1),(cx+12,top+20),(cx+10,top+46),(cx+5,top+40),(cx+6,top+12),(cx-6,top+12),(cx-5,top+40),(cx-10,top+46),(cx-12,top+20)],fill=hx(hc))
  d.polygon([(cx-10,top-1),(cx-6,top-1),(cx-6,top+40),(cx-10,top+46),(cx-12,top+20)],fill=hx(hl))
 if c.get("mask") and view!="back":
  d.polygon([(cx-7,top+13),(cx+7,top+13),(cx+5,top+21),(cx,top+23),(cx-5,top+21)],fill=hx("#B4AA92"),outline=hx(INK))
  d.line([cx-5,top+16,cx+5,top+16],fill=hx("#5E5644"),width=1)
def foe_frame(kind,idx):
 c=FOE[kind]; im=Image.new("RGBA",(FW,FH),(0,0,0,0)); d=ImageDraw.Draw(im)
 view="side" if 1<=idx<=8 else ("back" if 9<=idx<=13 else "front")
 pose={18:"stance",19:"windup",20:"windup2",21:"contact",22:"contact2",23:"recover",24:"hit",25:"hit2",26:"death",27:"death3"}.get(idx,"idle")
 ph=(idx%4)/4.0; breath=round(math.sin(ph*2*math.pi)*1.5) if idx in (1,2,3,4,18) else 0
 lean={"windup":-3,"windup2":-5,"contact":6,"contact2":4,"recover":2,"hit":-4,"hit2":-7,"death":-2,"death3":0}.get(pose,0)
 drop={"death":16,"death3":34}.get(pose,0)
 cx=48+lean; top=14+breath+drop+(3 if pose in ("windup2","hit2") else 0); sy=top+24; sh=c["sh"]
 d.ellipse([cx-26,116,cx+26,125],fill=hx("#0D0A13"))
 if pose in ("hit","hit2","death","death3"):
  d.ellipse([cx-30,114,cx+30,126],fill=hx(BLOOD_D)); d.ellipse([cx-16,117,cx+20,124],fill=hx(BLOOD))
 # cape/hair mass belakang
 if kind in ("boss","wraith","sela_wraith","cultist"):
  d.polygon([(cx-sh,sy),(cx+sh,sy),(cx+sh+6,112),(cx+8,106),(cx,114),(cx-9,106),(cx-sh-6,112)],fill=hx(c["coat_d"]))
 # kaki / hem melayang
 if c.get("float"):
  for i in range(6):
   hx2=cx-sh+i*(2*sh//5); wave=round(math.sin(ph*2*math.pi-i*0.9)*4)
   d.polygon([(hx2-5,92),(hx2+5,92),(hx2+wave,112+ (i%2)*5)],fill=hx(c["coat"] if i%2 else c["coat_d"]))
 elif view=="side":
  stride=0 if idx<=4 else round(math.sin(ph*2*math.pi)*13)
  for sgn,col in ((-1,c["pants"]),(1,c["coat_l"])):
   fx=cx+(8 if sgn>0 else -8)+(stride if sgn>0 else -stride); fy=118-(0 if idx<=4 or sgn>0 else abs(stride)//3)
   kx=cx+round((fx-cx)*0.45)+3; ky=96
   seg(d,(cx,84+drop//2),(kx,ky),9,col); seg(d,(kx,ky),(fx,fy-5),7,col)
   d.polygon([(fx-5,fy-6),(fx+7,fy-6),(fx+9,fy),(fx-6,fy)],fill=hx("#171008"),outline=hx(INK))
 else:
  walk=round(math.sin(ph*2*math.pi)*5) if idx>=10 else 0
  for sgn in (-1,1):
   fx=cx+sgn*(13 if pose in ("stance","windup","contact") else 10)+(walk if sgn>0 else -walk)
   if pose=="death3": fx=cx+sgn*26
   fy=118; kx=cx+sgn*9; ky=97
   seg(d,(cx+sgn*6,84+drop//2),(kx,ky),10,c["pants"] if sgn<0 else c["coat_l"]); seg(d,(kx,ky),(fx,fy-6),8,c["pants"])
   d.polygon([(fx-6,fy-7),(fx+6,fy-7),(fx+8,fy),(fx-8,fy)],fill=hx("#171008"),outline=hx(INK))
 # torso volume
 hem=94 if not c.get("float") else 96
 d.polygon([(cx-sh,sy),(cx+sh,sy),(cx+sh-4,72+drop//2),(cx+sh+2,hem),(cx+6,hem-5),(cx,hem+2),(cx-7,hem-5),(cx-sh-2,hem),(cx-sh+4,72+drop//2)],fill=hx(c["coat"]),outline=hx(INK))
 d.polygon([(cx-sh,sy),(cx-5,sy),(cx-6,hem-4),(cx-sh-2,hem),(cx-sh+4,72+drop//2)],fill=hx(c["coat_l"]))
 d.polygon([(cx+7,sy),(cx+sh,sy),(cx+sh-4,72+drop//2),(cx+sh+2,hem),(cx+6,hem-5)],fill=hx(c["coat_d"]))
 if view=="front":
  d.polygon([(cx-4,sy),(cx+4,sy),(cx,62+drop//2)],fill=hx(c["accent"]))
  d.line([cx-sh+3,sy+10,cx+sh-3,72+drop//2],fill=hx(c["coat_d"]),width=2)
 elif view=="back":
  d.line([cx,sy+2,cx,hem-4],fill=hx(c["coat_d"]),width=3)
 d.rectangle([cx-sh+2,70+drop//2,cx+sh-2,76+drop//2],fill=hx("#171008"))
 d.rectangle([cx-4,70+drop//2,cx+4,76+drop//2],fill=hx(GOLD))
 blood(d,cx+6,62+drop//2,n=5,seed=len(kind),spread=11)
 if pose in ("hit","hit2","death","death3"): blood(d,cx,58+drop//2,n=12,seed=9,spread=16)
 # lengan siku+kepalan; prop di tangan kanan/dekat
 ang=0.35*math.sin((ph-0.1)*2*math.pi)
 hands={}
 for sgn in (-1,1):
  shoulder=(cx+sgn*(sh-2),sy+6)
  if pose in ("death","death3"): elbow=(cx+sgn*(sh+8),sy+26); hand=(cx+sgn*(sh+12),112)
  elif pose in ("windup","windup2") and sgn==1: elbow=(cx+sh+11,sy+2); hand=(cx+sh+6,sy-(14 if pose=="windup2" else 7))
  elif pose=="contact" and sgn==1: elbow=(cx+sh+14,sy+18); hand=(cx+sh+24,sy+30)
  elif pose=="contact2" and sgn==1: elbow=(cx+sh+15,sy+28); hand=(cx+sh+19,sy+44)
  elif pose=="recover" and sgn==1: elbow=(cx+sh+10,sy+24); hand=(cx+sh+14,sy+36)
  elif pose in ("hit","hit2"): elbow=(cx+sgn*(sh+12),sy+14); hand=(cx+sgn*(sh+15),sy+(0 if pose=="hit" else -6))
  elif view=="side":
   sw2=round(math.sin(ph*2*math.pi)*8) if idx>=5 else round(math.sin(ph*2*math.pi)*2)
   hand=(cx+(16+sw2 if sgn>0 else -12-sw2),sy+34); elbow=(cx+(8 if sgn>0 else -8),sy+22)
  else:
   hand=(cx+sgn*(sh+7),sy+36+breath); elbow=(cx+sgn*(sh+8),sy+20)
  seg(d,shoulder,elbow,11,c["coat"] if sgn>0 else c["coat_d"])
  seg(d,elbow,hand,9,c["coat_d"] if sgn>0 else c["coat"])
  d.ellipse([elbow[0]-4,elbow[1]-4,elbow[0]+4,elbow[1]+4],fill=hx(c["coat_l"]),outline=hx(INK))
  hands[sgn]=hand
 head_draw(d,kind,c,cx,top,view,pose)
 if pose in ("death","death3"): prop_draw(d,kind,c,hands[1],0.8,pose,drop=True)
 else: prop_draw(d,kind,c,hands[1],ang+(0.5 if pose=="contact" else (-0.4 if pose=="recover" else 0)),pose)
 fist2(d,hands[1][0],hands[1][1],c["skin"],"#8A6A4A"); fist2(d,hands[-1][0],hands[-1][1],c["skin"],"#8A6A4A")
 return im
def dog_frame(idx):
 im=Image.new("RGBA",(FW,FH),(0,0,0,0)); d=ImageDraw.Draw(im)
 pose={18:"stance",19:"windup",20:"windup2",21:"contact",22:"contact2",23:"recover",24:"hit",25:"hit2",26:"death",27:"death3"}.get(idx,"idle")
 ph=(idx%4)/4.0; lean={"windup":-3,"contact":7,"contact2":5,"hit":-5,"hit2":-8}.get(pose,0); drop={"death":14,"death3":30}.get(pose,0)
 cx=48+lean; by=72+drop
 d.ellipse([cx-34,114,cx+36,124],fill=hx("#0D0A13"))
 if pose in ("hit","hit2","death","death3"): d.ellipse([cx-36,112,cx+38,125],fill=hx(BLOOD_D))
 # ekor lag bersegmen
 px,py=cx-30,by-8
 for i in range(4):
  a=0.7+0.3*math.sin((ph-0.08*i)*2*math.pi); nx,ny=px-round(9*math.cos(a)),py-round(7*math.sin(a))
  seg(d,(px,py),(nx,ny),7-i,"#2A211A"); px,py=nx,ny
 # kaki
 stride=round(math.sin(ph*2*math.pi)*10) if 5<=idx<=17 else 0
 for lx,sgn in ((-22,-1),(-14,1),(18,1),(26,-1)):
  fx=cx+lx+(stride*sgn if idx>=5 else 0); fy=118 if pose!="death3" else 112
  seg(d,(cx+lx,by+10),(cx+lx+3,98+drop//2),8,"#3A2E22"); seg(d,(cx+lx+3,98+drop//2),(fx,fy-4),6,"#2A211A")
  d.polygon([(fx-4,fy-5),(fx+8,fy-5),(fx+9,fy),(fx-5,fy)],fill=hx("#171008"))
 # badan volume + rusuk/gore
 d.polygon([(cx-32,by-12),(cx+24,by-16),(cx+34,by-2),(cx+28,by+14),(cx-24,by+16),(cx-34,by+2)],fill=hx("#4A3A2A"),outline=hx(INK))
 d.polygon([(cx-32,by-12),(cx+24,by-16),(cx+30,by-8),(cx-28,by-4)],fill=hx("#6B543C"))
 for i in range(4): d.arc([cx-18+i*11,by-8,cx-6+i*11,by+14],300,80,fill=hx("#2A211A"),width=2)
 blood(d,cx+2,by+2,n=6,seed=4,spread=16)
 if pose in ("hit","hit2","death","death3"): blood(d,cx+8,by,n=12,seed=8,spread=20)
 # kepala: rahang, telinga, mata, taring ekspresi
 hx2,hy=cx+30,by-18+(4 if pose in ("windup","windup2") else 0)
 d.polygon([(hx2-14,hy-6),(hx2+4,hy-10),(hx2+18,hy-2),(hx2+20,hy+5),(hx2+8,hy+10),(hx2-10,hy+10)],fill=hx("#54422E"),outline=hx(INK))
 d.polygon([(hx2-12,hy-6),(hx2-16,hy-20),(hx2-4,hy-12)],fill=hx("#2A211A"),outline=hx(INK))
 d.polygon([(hx2+2,hy-10),(hx2+4,hy-22),(hx2+12,hy-10)],fill=hx("#3A2E22"),outline=hx(INK))
 if pose in ("hit","hit2","death","death3"):
  d.line([hx2+2,hy-2,hx2+8,hy+4],fill=hx(INK),width=2); d.line([hx2+8,hy-2,hx2+2,hy+4],fill=hx(INK),width=2)
 else:
  d.rectangle([hx2+2,hy-2,hx2+8,hy+2],fill=hx("#1E130C")); d.point((hx2+5,hy),fill=hx("#FFE2A0"))
  d.line([hx2,hy-5,hx2+9,hy-3],fill=hx(INK),width=2)
 jaw=7 if pose in ("windup","windup2","contact","contact2","stance") else 2
 d.polygon([(hx2+4,hy+8),(hx2+19,hy+6),(hx2+17,hy+8+jaw),(hx2+6,hy+12+jaw)],fill=hx("#6B2A2A"),outline=hx(INK))
 for i in range(4): d.polygon([(hx2+7+i*4,hy+7),(hx2+10+i*4,hy+7),(hx2+8+i*4,hy+13)],fill=hx(BONE))
 d.ellipse([hx2+15,hy-1,hx2+21,hy+5],fill=hx("#171008"))
 # kalung rantai pendulum
 for i in range(5):
  a=0.4*math.sin((ph-0.06*i)*2*math.pi); x2=hx2-14+round(4*math.sin(a)); y2=hy+10+i*5
  d.ellipse([x2-3,y2-3,x2+3,y2+3],outline=hx(STEEL if i%2 else STEEL_D),width=2)
 return im
foe_store={}
for kind in list(FOE)+["dog"]:
 frames=[dither145(dog_frame(i) if kind=="dog" else foe_frame(kind,i)) for i in range(28)]
 foe_store[kind]=frames
 sheet=Image.new("RGBA",(FW*28,FH),(0,0,0,0))
 for i2,f in enumerate(frames): sheet.paste(f,(i2*FW,0),f)
 sheet.save(os.path.join(REPO,"assets/art",f"{kind}_v145_sheet.png"))
 print(kind,"28 frame ok")

def environment(w,h,seed=7):
 rnd=random.Random(seed); im=Image.new("RGB",(w,h),(15,12,23)); d=ImageDraw.Draw(im,"RGBA"); bh=28
 for row,y in enumerate(range(0,h-96,bh)):
  off=36 if row%2 else 0
  for x in range(-40,w,72):
   tone=rnd.choice([(33,29,45),(39,34,51),(29,26,41),(43,37,53)])
   d.rectangle([x+off,y,x+off+68,y+bh-3],fill=tone); d.line([x+off,y+bh-3,x+off+68,y+bh-3],fill=(11,9,17))
 d.rectangle([0,h-96,w,h],fill=(25,21,31)); d.line([0,h-96,w,h-96],fill=(54,45,64),width=2)
 for cx in (64,w//2,w-64):
  for y in range(0,104,9): d.ellipse([cx-4,y,cx+4,y+8],outline=(72,76,90),width=2)
 return im
def font(sz):
 try: return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",sz)
 except: return ImageFont.load_default()
os.makedirs(os.path.join(REPO,"qc/v145-after"),exist_ok=True)
rows=[("IDLE SAMPING",37),("STANCE",49),("WINDUP2",46),("CONTACT2",45),("RECOVER",40),("HIT2",42),("DEATH3",44)]
sheet=environment(1440,120+len(rows)*300); d=ImageDraw.Draw(sheet,"RGBA")
d.text((24,14),"PENJARA TUDOR v145 — PARTY idle samping + battle multi-frame",fill=(255,220,170),font=font(30))
for ri,(label,fi) in enumerate(rows):
 y=80+ri*300; fy=y+272
 d.rectangle([0,fy,1440,fy+28],fill=(25,21,31)); d.line([0,fy,1440,fy],fill=(60,50,70),width=2)
 d.text((24,y+110),label,fill=(202,192,222),font=font(22))
 for ci,n in enumerate(NAMES):
  x=230+ci*300
  if ri==0: d.text((x+60,y-30),n.upper(),fill=(242,237,222),font=font(24))
  im=store[n][fi].resize((W*2,H*2),Image.NEAREST); sheet.paste(im,(x,y+24),im)
sheet.save(os.path.join(REPO,"qc/v145-after/party-multiframe-v145.png"))
# sheet musuh/boss/NPC: stance + windup2 + contact + hit2 + death3
kinds=list(FOE)+["dog"]
sheet2=environment(1600,120+len(kinds)*150); d=ImageDraw.Draw(sheet2,"RGBA")
d.text((24,14),"PENJARA TUDOR v145 — MUSUH/BOSS/NPC sheet baru (stance/windup2/contact/hit2/death3)",fill=(255,220,170),font=font(28))
for ri,kind in enumerate(kinds):
 y=80+ri*150
 d.text((24,y+52),kind.upper(),fill=(202,192,222),font=font(20))
 for ci,fi in enumerate((2,18,20,21,23,25,27)):
  im=foe_store[kind][fi].resize((FW,FH),Image.NEAREST); sheet2.paste(im,(300+ci*170,y+8),im)
sheet2.save(os.path.join(REPO,"qc/v145-after/musuh-boss-npc-v145.png"))
# GIF battle multi-frame party+foe: stance->windup->windup2->contact->contact2->recover->recover2
gif=[]
seq=[48,49,32,46,33,45,40,41,48]
for fi in seq:
 canvas=environment(1320,440,seed=5); gd=ImageDraw.Draw(canvas)
 gd.text((24,12),"BATTLE MULTI-FRAME v145 — windup/contact/recover + musuh stance",fill=(255,220,170),font=font(26))
 for ci,n in enumerate(NAMES):
  im=store[n][fi].resize((W*3,H*3),Image.NEAREST); canvas.paste(im,(40+ci*250,86),im)
 foe_i={48:18,49:18,32:19,46:20,33:24,45:25,40:23,41:18}[fi]
 im=foe_store["boss"][foe_i].resize((FW*2,FH*2),Image.NEAREST); canvas.paste(im,(1060,120),im)
 gif.append(canvas)
gif[0].save(os.path.join(REPO,"qc/v145-after/battle-multiframe-v145.gif"),save_all=True,append_images=gif[1:],duration=180,loop=0)
json.dump(qa,open(os.path.join(REPO,"qc/v145-after/qa-v145.json"),"w"),indent=1)
print("QC v145 ok",qa)
