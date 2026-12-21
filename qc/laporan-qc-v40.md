# QC v40 — visual + animasi serangan/jurus/telegraf (siklus 7)

## Visual karakter/lingkungan/props/ikon
- `tools/draw_v40.py`: pass rim amber tepi kiri/atas (cahaya lentera) +
  outline kanan/bawah digelapkan + regang nilai halus untuk 37 sheet
  explore/battle, 14 props/lantai/tembok, 19 model item. Alpha persis
  sama (assert di generator) → mask limb/pivot/animasi/save aman.
  Contact `qc/v40-after/roster-v40.png` + `props-v40.png`.

## Animasi serangan/jurus/telegraf
- Telegraf: badan musuh bergetar antisipasi, pose serangan 3 tahap
  (tarik-tahan-ayun, dulu 2 pose), pill "TELEGRAF · <nama> — patahkan
  anggotanya / JAGA" berdenyut amber di tengah-atas, lingkaran anggota
  pemicu + busur antisipasi tetap.
- Serangan/jurus hero: menerjang 42px puncak di jendela kontak +
  afterimage amber di titik asal; Sela menerjang 30px; musuh menerjang
  34px saat menyerang, terpental 24px saat kena; hero terpental saat kena.
  Anchor anggota memakai foe_c yang sama → target/mask sejajar gambar.
- UI: label portrait battle dua baris (nama utuh + WASPADA/LELAH) —
  memperbaiki "Sipir Sumur · WASP" terpotong di screenshot v39.
- Shot battle39 diperbaiki memilih boss per nama (dulu miniboss
  berflag boss menimpa).

## Tes
- Autotest PASS 1354 cek (v39: 1324; +30 v40: sheet NPC/props termuat,
  animasi serangan aktif, JAGA telegraf, checkpoint v40 + migrasi v39).
- Screenshot `qc/v40-after/`: roster/props contact, shot-battle40/
  telegraph40/attack40 (1280) + shot-f40_* (HP 844x390) audit oob/overlap 0,
  dilihat visual (pill telegraf + label 2 baris terbaca).

## Batas jujur
- Belum playtest HP fisik Klein: rasa terjang/getar telegraf menunggu verdict.
- Rim pass programmatic; sprite tetap bukan lukisan tangan.
