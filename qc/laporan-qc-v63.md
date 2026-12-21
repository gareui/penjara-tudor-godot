# QC v63 — visual/animasi/UI (siklus 30)

## Perubahan
- Rim lentera v60 dikecilkan (radius 0,30h -> 0,235h, garis
  2,5px): screenshot v60 menunjukkan busur terlalu melingkar
  seperti cincin target; kini mengikuti siluet badan.
- Portrait dialog bernafas: bust bergeser vertikal maks 2px
  (sin 1,6 rad/dtk), bingkai/chip ekspresi diam, wajah utuh.
- Telegraf battle: cincin kedua berputar berlawanan arah di
  anggota pemicu, counterplay terbaca tanpa teks tambahan.
- Ikon "bak" satu keluarga (bibir batu, air, kain basah)
  untuk dokumen 18, tombol CUCI LUKA, chip prop bak.

## Tes
- Autotest cek v63 + screenshot HP 844x390 qc/v63-after/
  (battle63 telegraf, dialog63 Pendengar, title v63).

## Batas jujur
- Animasi napas menggeser tekstur bust, bukan frame baru.
