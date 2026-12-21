# QC v131 — Elegan tidak memenuhi layar IV

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v130 commit 46326d2.
Main: https://gareui.github.io/penjara-tudor-godot/?v=131

## Audit screenshot v130 (qc/v131-before/, layar terpadat)
- Battle luka: bust musuh 104x130 + panel MANUSIA/counter 232x46
  kanan atas memenuhi; pill pesan maks 54% tinggi 38 + transient 28.
- Explore party4: panel Sela total ~124px, pill tujuan tinggi 36,
  pill notifikasi maks 56% tinggi 32 durasi 3,2 dtk.
- Dialog ekspresi: narasi maks 0,30 tinggi layar alpha 0,94,
  bust 0,23, pilihan 46% lebar menutup dunia kanan.

## Perubahan v131
- Bust battle 92x116; panel tag/counter 204x40 transparan 0,78,
  teks counter tetap utuh (font menyusut sebelum elipsis).
- Pill pesan battle maks 48% lebar, tinggi 34; pill telegraf/
  spesial/countdown tinggi 26.
- Narasi dialog maks 0,27 tinggi layar, alpha 0,90; bust 0,21
  (maks 168); pilihan 44% lebar.
- Panel Sela 44 + KENDALIKAN 28 + order 28 (target sentuh tetap
  ≥28, total 120); pill tujuan tinggi 32 maks 32% lebar.
- Notifikasi: antrean ambient maks 2 + dedup + prioritas utuh,
  durasi pill 3,0 dtk, tinggi 30, maks 54% lebar (pesan party
  panjang tetap utuh tanpa elipsis prematur), sisanya jurnal
  Catatan Terakhir, pusat bersih, satu info satu tempat.
- Title v131.

## Fungsi yang dijaga (autotest)
Manusia→6 evidence→ritual, api hanya Pyromaniac Seq.7 (Seq.8
ditolak, Seq.7 berfungsi), skill kosong tetap kosong, bust party4
morale/formasi/skill/loadout, NPC ingatan/hubungan/interaksi/jadwal,
musuh monster/non-monster pathway skill/drop artefak, skill luar
battle, props rantai/tong/peti, pisau/pistol/senapan, luka/buntung
gore, quest/boss/pathway Seq.9-6/artefak/crafting/ending, lentera
gradien anti-dizzy nyaman.

## Balance/performa/save
- Balance tidak diubah; playthrough party4 morale 88 vs Penjaga
  Hunter tuntas. Frame explore headless rata-rata ~21,3ms.
- Checkpoint v131 (ui131.elegan), migrasi v130 audit nyala,
  fuzz ui131 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 3466 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v131-before/ (7 layar v130), sesudah
  qc/v131-after/ (party/luka/ekspresi/senjata 844x390 +
  party/luka/senjata 740x360), dicek mata: bust/tag battle
  ramping, panel Sela/pill tujuan ringkas, narasi dialog lebih
  rendah transparan, dunia lebih bernapas.
- Batas jujur: sprite/portrait tetap programmatic per pose; belum
  diuji HP fisik Klein; pill notifikasi panjang tetap maks 54%
  (isi memang panjang, font menyusut sebelum elipsis).
