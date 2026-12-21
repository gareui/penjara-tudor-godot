# QC v140 — Kontras terbaca XIII

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v139 commit e56c478.
Main: https://gareui.github.io/penjara-tudor-godot/?v=140

## Audit screenshot v139 (qc/v140-before/, layar terpadat)
- Tag pathway "Pyromaniac Seq.7"/"Conspirer Seq.6": teks BLOOD_LT
  gelap di panel alpha 0,68 — nyaris hilang, tak terbaca di HP.
- Tombol lingkaran AKSI/TAS: blok tetap ikon-20/label+17/sub+35
  meluber radius 27-30, sublabel ("dekat"/"menu") terpotong di
  bawah lingkaran.
- Nama party battle (Bram/Tahanan Baru) CREAM_DIM di panel
  alpha 0,55 — redup menimpa kepala sprite.
- Label limb lebar metrik mentah sempit untuk font sistem HP.

## Perbaikan v140
- Tag pathway (`_tag_col140`): Beyonder warna terang
  (1,0/0,62/0,48), non-Beyonder IVORY, panel alpha 0,88.
- Tombol lingkaran (`_circle_geom140`): ikon/label/sublabel
  proporsional radius, baseline sublabel di dalam lingkaran,
  chord dihitung dari ketinggian sublabel sebenarnya.
- Nama party battle: CREAM font 15 panel alpha 0,80 tinggi 20.
- Label limb: lebar faktor aman 1,28 + 30.
- Seleksi limb tetap highlight mask terang terpilih + redup bagian
  lain + buntung merah gelap + satu label kecil di atas kepala,
  tanpa lingkaran/ikon melayang. Notifikasi pill antrean prioritas
  maks 2 + dedup, pusat bersih (dijaga autotest).

## Fungsi yang dijaga (autotest)
Manusia→6 evidence→ritual, api hanya Pyromaniac Seq.7 (Seq.8
ditolak, Seq.7 berfungsi), skill kosong tetap kosong, bust party4
morale/formasi/skill/loadout, NPC ingatan/hubungan/interaksi/jadwal,
musuh monster/non-monster pathway skill/drop artefak, skill luar
battle, props rantai/tong/peti, pisau/pistol/senapan, luka/buntung
gore, quest/boss/pathway Seq.9-6/artefak/crafting/ending, lentera
gradien anti-dizzy nyaman, highlight limb boss+monster dari mask.

## Balance/performa/save
- Balance tidak diubah; playthrough party4 morale 88 vs Penjaga
  Hunter tuntas. Frame explore headless rata-rata ~20,2ms
  (xvfb render di mesin ini bukan jalur ukur resmi).
- Checkpoint v140 (ui140.elegan), migrasi v139 audit nyala,
  fuzz ui140 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 4334 cek (termasuk kontras tag, geometri lingkaran
  rad27/30, audit geometri + target sentuh 20 layar x 844x390 +
  740x360: OOB/overlap 0, kecil 0; audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v140-before/ (11 layar v139: party/luka/
  ekspresi/senjata/boss/party-battle 844x390 + party/luka/
  senjata/boss/party-battle 740x360), sesudah qc/v140-after/
  (11 layar sama), dicek mata: tag "Pyromaniac Seq.7" dan
  "Conspirer Seq.6" terbaca terang, label "Tangan kanan 17/17"
  utuh, nama party terang, sublabel AKSI/TAS di dalam lingkaran,
  pusat layar bersih.
- Batas jujur: sprite/portrait tetap programmatic per pose; roda
  besar Bram adalah prop sprite-nya, bukan UI; belum diuji HP
  fisik Klein; sublabel tombol lingkaran tetap kecil (11-13px)
  karena radius tombol ramping.
