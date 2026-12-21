# QC v133 — Elegan tidak memenuhi layar VI

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v132 commit 4e53190.
Main: https://gareui.github.io/penjara-tudor-godot/?v=133

## Audit screenshot v132 (qc/v133-before/, layar terpadat)
- Battle luka: bar perintah bawah k=0,62 → ~124px memenuhi bawah;
  pill pesan maks 44% tinggi 32 + transient 24; bust 84x106 +
  panel tag/counter 188x36.
- Explore party4: analog radius 47, AKSI/TAS 78/72, panel Sela
  total ~104, pill tujuan 30, pill notifikasi maks 53% tinggi 28
  durasi 2,8.
- Dialog ekspresi: narasi maks 0,25 alpha 0,88, bust 0,19,
  pilihan 40% lebar.
- Loadout 740x360: tab 44 + tombol bawah 38 memakan baris.

## Perubahan v133
- Bar battle k min 0,58 (bar ~116px di HP, dunia +8px);
  pill pesan maks 42% tinggi 30; transient 22; bust 78x98;
  tag/counter 176x34 transparan 0,72, teks counter utuh.
- Dialog: narasi maks 0,23 alpha 0,86; bust 0,17 (maks 140);
  pilihan 38% lebar.
- Explore: panel Sela 36 (total 100, target sentuh ≥28 tetap),
  pill tujuan 28 maks 29%, analog radius 44, AKSI 74/TAS 68.
- Notifikasi: antrean ambient maks 2 + dedup + prioritas utuh,
  durasi pill 2,6 dtk, tinggi visual 26, maks 53% lebar (batas
  utuh pesan party dari v132), target sentuh tombol tetap 28
  (pill 26 sempat gagal audit target sentuh — temuan nyata,
  diperbaiki), sisanya jurnal Catatan Terakhir, pusat bersih,
  satu info satu tempat.
- Menu HP: tab 42, tombol bawah 36 (bust party tetap).
- Title v133.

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
  Hunter tuntas. Frame explore headless rata-rata ~20,9ms.
- Checkpoint v133 (ui133.elegan), migrasi v132 audit nyala,
  fuzz ui133 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 3654 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v133-before/ (7 layar v132), sesudah
  qc/v133-after/ (party/luka/ekspresi/senjata 844x390 +
  party/luka/senjata 740x360), dicek mata: bar battle ramping,
  analog/AKSI/TAS/panel Sela ringkas, pilihan dialog lebih
  sempit, dunia lebih bernapas.
- Batas jujur: sprite/portrait tetap programmatic per pose; belum
  diuji HP fisik Klein; pill notifikasi panjang tetap maks 53%
  (di bawah itu pesan party terpotong elipsis, terbukti autotest).
