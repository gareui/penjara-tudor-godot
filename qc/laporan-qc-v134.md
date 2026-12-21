# QC v134 — Elegan tidak memenuhi layar VII

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v133 commit 5182c66.
Main: https://gareui.github.io/penjara-tudor-godot/?v=134

## Audit screenshot v133 (qc/v134-before/, layar terpadat)
- Battle luka: bar perintah bawah k=0,58 → ~116px memenuhi bawah;
  pill pesan maks 42% tinggi 30 + transient 22; bust 78x98 +
  panel tag/counter 176x34.
- Explore party4: analog radius 44, AKSI/TAS 74/68, panel Sela
  total ~100 (teks sudah padat, tidak diperkecil lagi), pill
  tujuan maks 29%, pill notifikasi maks 53% tinggi 26 durasi 2,6.
- Dialog ekspresi: narasi maks 0,23 alpha 0,86, bust 0,17,
  pilihan 38% lebar.
- Loadout 740x360: tab 42 + tombol bawah 36 memakan baris;
  hint pill 38.

## Perubahan v134
- Bar battle k min 0,55 (bar ~111px di HP, dunia +6px);
  pill pesan maks 40% tinggi 28; transient 20 (y 46, celah 6px
  di bawah pill pesan); bust 74x92; tag/counter 168x32
  transparan 0,70, teks counter utuh.
- Dialog: narasi maks 0,22 alpha 0,84; bust 0,16 (maks 132);
  pilihan 36% lebar.
- Explore: panel Sela total 100 tetap (audit: teks/bar sudah
  padat, mengecilkan lagi mengorbankan keterbacaan), pill tujuan
  maks 28%, analog radius 42, AKSI 70/TAS 64.
- Notifikasi: antrean ambient maks 2 + dedup + prioritas utuh,
  durasi pill 2,4 dtk, tinggi visual 24, maks 53% lebar (batas
  utuh pesan party dari v132), target sentuh tombol tetap 28,
  sisanya jurnal Catatan Terakhir, pusat bersih,
  satu info satu tempat.
- Menu HP: tab 40, tombol bawah 34 (bust party tetap);
  hint pill 34.
- Title v134.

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
  Hunter tuntas. Frame explore headless rata-rata ~20,4ms
  (xvfb render ~111-115ms di mesin ini, bukan jalur ukur resmi).
- Checkpoint v134 (ui134.elegan), migrasi v133 audit nyala,
  fuzz ui134 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 3748 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v134-before/ (7 layar v133), sesudah
  qc/v134-after/ (party/luka/ekspresi/senjata 844x390 +
  party/luka/senjata 740x360), dicek mata: bar battle ramping,
  analog/AKSI/TAS ringkas, pilihan dialog lebih sempit,
  dunia lebih bernapas.
- Batas jujur: sprite/portrait tetap programmatic per pose; belum
  diuji HP fisik Klein; pill notifikasi panjang tetap maks 53%
  (di bawah itu pesan party terpotong elipsis, terbukti autotest);
  panel Sela tidak diperkecil lagi karena teks sudah padat.
