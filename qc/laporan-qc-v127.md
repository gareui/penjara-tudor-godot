# QC v127 — Audit akhir elegan + konten tuntas

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v126 commit 59b027a.
Main: https://gareui.github.io/penjara-tudor-godot/?v=127

## Audit screenshot v126 (qc/v127-before/, layar terpadat)
- Explore party4: pill pesan bawah terpotong elipsis ("ring formasi,…"),
  nama "Pengikis Garam" menimpa sprite/ikon di atas kepala.
- Battle luka: pesan atas terpotong elipsis, nama bust "Tahanan
  Mengamuk" terpotong tepi panel.
- Dialog ekspresi: pilihan kanan menimpa bingkai bawah bust dan
  menempel panel narasi tanpa celah napas.

## Perubahan v127
- Notifikasi: pill adaptif lebar mengikuti isi (maks 56% layar),
  font menyusut (min 13) sebelum elipsis — pesan party utuh terbaca;
  antrean prioritas maks 3 + dedup + jurnal Catatan Terakhir tetap,
  pusat bersih, satu info satu tempat.
- Battle: pesan atas font menyusut dulu, elipsis hanya bila tetap
  tak muat; nama bust bentuk pendek (Tahanan/Garam/Isolasi) muat
  panel; tag tipe+counter satu pill, satu transient, gore buntung
  ring gelap+tetes ringkas tetap.
- Explore: nama party di atas kepala bentuk pendek beralas gelap,
  tidak menimpa sprite; bar HP hanya saat luka, morale>=70 ring
  amber kaki diegetik, ekspresi/Lv/order ikon saja.
- Dialog: bust ringkas (0,26 tinggi layar), pilihan lebih ramping
  dengan celah 38px di atas narasi — bebas bust dan narasi.
- Title v127.

## Fungsi yang dijaga (autotest)
Manusia→6 evidence→ritual, api hanya Pyromaniac Seq.7 (Seq.8
ditolak, Seq.7 berfungsi), skill kosong tetap kosong, bust party4
morale/formasi/skill/loadout, NPC ingatan/hubungan/interaksi/jadwal,
musuh monster/non-monster pathway skill/drop artefak, skill luar
battle, props rantai/tong/peti, pisau/pistol/senapan, luka/buntung
gore, quest/boss/pathway Seq.9-6/artefak/crafting/ending, lentera
gradien anti-dizzy nyaman.

## Balance/performa/save
- Balance tidak diubah; playthrough party4 morale 82 vs Penjaga
  Hunter tuntas. Frame explore headless rata-rata 18,7ms.
- Checkpoint v127 (ui127.tuntas), migrasi v126 audit nyala,
  fuzz ui127 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 3092 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v127-before/ (7 layar v126), sesudah
  qc/v127-after/ (party/luka/ekspresi/senjata 844x390 +
  party/luka/senjata 740x360), dicek mata: pill utuh, nama Garam
  pendek, pilihan dialog bebas bust/narasi, bust Tahanan muat.
- Batas jujur: sprite/portrait tetap programmatic per pose; belum
  diuji HP fisik Klein; analog battle target tetap tampil (alat
  bidik limb, disengaja).
