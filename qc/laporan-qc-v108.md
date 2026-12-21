# QC v108 — visual musuh + portrait bust + mask (siklus 75)

Audit v107: sprite musuh lama lengan akimbo statis, kepala kecil, portrait
datar kecil di tengah bidang kosong, beberapa mask tidak selaras pose.
Digambar ulang dari nol `tools/draw_v108.py` per identitas (skill
penjara-tudor-pixel-art, tes siluet hitam di `qc/v108-after/`):
- Boss: tinggi kurus, topeng belah tulang/hitam, kerah tinggi, jubah
  indigo, cravat merah, tongkat-pedang + cakar.
- Cultist bungkuk tudung cat tulang + lentera lilin; elite mahkota lilin
  MATI (bukan api Seq.7) + cakram emas.
- Sipir helm ember celah mata, perisai segel + borgol rantai; Sipir Sumur
  lumut/ember/rantai basah; Sipir Isolasi perisai-pintu berjeruji+gembok.
- Dog kurus berusuk, rahang terpisah, ekor sengat; elite pelat besi rusuk
  + kalung duri.
- Wraith sayap kabut tiga lapis + panji punggung, kaki kabut robek;
  Sela wraith rambut pucat + kerudung separuh + rantai.
- Guard elite epaulet emas, selempang merah, jambul, gelang kunci besar.
- Portrait bust penuh 288x360 tinta arsiran semua musuh; varian
  waspada/lelah baru: cultist, sipir, dog, wraith, sela_wraith.
- Mask battle dari tag bagian anatomi sesuai urutan _limb_defs; anchor
  diselaraskan (termasuk perbaikan anchor dog yang selama ini tidak kena
  anchor_fix karena early-return) dan diverifikasi autotest jatuh di
  piksel mask bagian itu sendiri.

Autotest: 2147 PASS (termasuk mask+portrait+anchor 11 kind, migrasi
checkpoint v107, roundtrip v108). Frame explore ~17ms headless.
Screenshot 844x390 audit oob=0 overlap=0: boss108, cultist108, sipir108,
dog108, wraith108, elite108, title. Contact/siluet/portrait di qc/v108-after/.

Batas jujur: kepala boss/wraith di battle masih sebagian tertutup banner
telegraf/nameplate (diperbaiki di siklus UI v110); sprite programatik
per pose, bukan hand-painted; belum playtest HP fisik Klein.
