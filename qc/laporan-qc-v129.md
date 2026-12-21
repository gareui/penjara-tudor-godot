# QC v129 — Elegan tidak memenuhi layar II

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v128 commit 9aa1d08.
Main: https://gareui.github.io/penjara-tudor-godot/?v=129

## Audit screenshot v128 (qc/v129-before/, layar terpadat)
- Battle luka: pill zona "DAPUR BAWAH" lebar 337px jadi banner
  ketiga bertumpuk di dinding kiri (pesan + JARAK JAUH + zona).
- Battle luka: analog target radius 58 menimpa sprite party kiri.
- Explore party4: pill tujuan "Jurnal" panel lebar tetap, separuh
  kosong memenuhi atas tengah.
- Loadout senjata: bar rail kiri tanpa angka, ujung bar menabrak
  kolom tab/baris kanan.
- Notifikasi: pesan prioritas yang sama bisa diulang dari antrean
  ambient; pill pesan pendek min 220px memenuhi bawah.

## Perubahan v129
- Chip zona battle 196x26 transparan (alpha 0,55), ikon+teks 14 —
  zona terbaca, dinding kiri bernapas.
- Analog target battle radius 48 transparan di pojok kiri bawah
  (82, 62% tinggi), knob 22 — party bebas, bidik limb tetap.
- Pill tujuan explore lebar mengikuti isi teks (min 224, maks
  34% layar), pip bukti + ikon jurnal tetap.
- Bar rail menu 148px + angka lapar/tubuh/pikiran di kanan bar,
  tak menabrak kolom tab.
- Notifikasi: _say prioritas menghapus duplikatnya dari antrean
  ambient; pill pendek min 180px. Antrean prioritas maks 3 +
  dedup + jurnal Catatan Terakhir tetap, pusat bersih.
- Title v129.

## Fungsi yang dijaga (autotest)
Manusia→6 evidence→ritual, api hanya Pyromaniac Seq.7 (Seq.8
ditolak, Seq.7 berfungsi), skill kosong tetap kosong, bust party4
morale/formasi/skill/loadout, NPC ingatan/hubungan/interaksi/jadwal,
musuh monster/non-monster pathway skill/drop artefak, skill luar
battle, props rantai/tong/peti, pisau/pistol/senapan, luka/buntung
gore, quest/boss/pathway Seq.9-6/artefak/crafting/ending, lentera
gradien anti-dizzy nyaman.

## Balance/performa/save
- Balance tidak diubah; playthrough party4 morale 86 vs Penjaga
  Hunter tuntas. Frame explore headless rata-rata ~17,5ms.
- Checkpoint v129 (ui129.elegan), migrasi v128 audit nyala,
  fuzz ui129 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 3278 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v129-before/ (7 layar v128), sesudah
  qc/v129-after/ (party/luka/ekspresi/senjata 844x390 +
  party/luka/senjata 740x360), dicek mata: chip DAPUR BAWAH
  ringkas, analog ramping pojok, pill Jurnal mengikuti isi,
  angka rail 82/70/78 terbaca.
- Batas jujur: sprite/portrait tetap programmatic per pose; belum
  diuji HP fisik Klein; analog battle target tetap tampil (alat
  bidik limb, disengaja) walau lebih ramping/transparan.
