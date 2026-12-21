# QC v130 — Elegan tidak memenuhi layar III

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v129 commit 7a5c7dd.
Main: https://gareui.github.io/penjara-tudor-godot/?v=130

## Audit screenshot v129 (qc/v130-before/, layar terpadat)
- Battle luka: pill pesan atas lebar tetap 54% layar + pill spesial
  "JARAK JAUH · ..." dua banner lebar bertumpuk memenuhi atas.
- Explore party4: panel Sela total ~118px kanan atas, analog 58,
  tombol AKSI 100/TAS 92 memenuhi pojok bawah.
- Dialog ekspresi: bust 0,26 tinggi layar + pilihan 50% lebar
  menutup dunia kanan.
- Notifikasi: antrean ambient maks 3 + durasi 3,6 dtk, pill 34px.

## Perubahan v130
- Pill pesan battle lebar mengikuti isi (240..54% layar), tinggi 38,
  transparan alpha 0,58 — pesan pendek tak memenuhi atas.
- Label spesial tanpa awalan JARAK JAUH/AREA (mode terbaca ikon
  ranged/area); pill telegraf/spesial/countdown 28px alpha 0,84/0,76.
- Panel Sela 48 + KENDALIKAN 28 + order 28 transparan; analog
  explore radius 52 knob 23; tombol AKSI 88/TAS 80.
- Bust dialog 0,23 tinggi layar (maks 184), pilihan 46% lebar.
- Notifikasi: antrean ambient maks 2 + dedup + prioritas utuh,
  durasi pill 3,2 dtk, tinggi 32, sisanya jurnal Catatan Terakhir.
- Title v130.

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
  Hunter tuntas. Frame explore headless rata-rata ~20,1ms.
- Checkpoint v130 (ui130.elegan), migrasi v129 audit nyala,
  fuzz ui130 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 3372 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v130-before/ (7 layar v129), sesudah
  qc/v130-after/ (party/luka/ekspresi/senjata 844x390 +
  party/luka/senjata 740x360), dicek mata: label spesial ringkas
  tanpa awalan, analog/AKSI/TAS ramping, bust dialog lebih kecil,
  panel Sela transparan ringkas.
- Batas jujur: sprite/portrait tetap programmatic per pose; belum
  diuji HP fisik Klein; pill pesan battle panjang tetap maks 54%
  (isi memang panjang, font menyusut sebelum elipsis).
