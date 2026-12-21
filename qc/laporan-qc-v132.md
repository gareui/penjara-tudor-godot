# QC v132 — Elegan tidak memenuhi layar V

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v131 commit 3787f85.
Main: https://gareui.github.io/penjara-tudor-godot/?v=132

## Audit screenshot v131 (qc/v132-before/, layar terpadat)
- Battle luka: bar perintah bawah k=0,72 → ~143px (37% tinggi
  390) memenuhi bawah; pill pesan maks 48% tinggi 34 + transient
  26; bust 92x116 + panel tag/counter 204x40.
- Explore party4: analog radius 52, AKSI/TAS 88/80, panel Sela
  total ~120, pill tujuan 32, pill notifikasi maks 54% tinggi 30
  durasi 3,0 — dan pop antrean notifikasi ternyata 3,2 dtk
  (tak konsisten, temuan nyata).
- Dialog ekspresi: narasi maks 0,27 alpha 0,90, bust 0,21,
  pilihan 44% lebar.
- Loadout 740x360: tab 48 + tombol bawah 42 memakan baris.

## Perubahan v132
- Bar battle k min 0,62 (bar ~124px di HP, dunia +19px);
  pill pesan maks 44% tinggi 32; transient 24; bust 84x106;
  tag/counter 188x36 transparan 0,74, teks counter utuh.
- Dialog: narasi maks 0,25 alpha 0,88; bust 0,19 (maks 150);
  pilihan 40% lebar.
- Explore: panel Sela 40 (total 112, target sentuh ≥28 tetap),
  pill tujuan 30 maks 30%, analog radius 47, AKSI 78/TAS 72.
- Notifikasi: antrean ambient maks 2 + dedup + prioritas utuh,
  durasi pill 2,8 dtk (pop antrean diperbaiki dari 3,2),
  tinggi 28, maks 53% lebar (50–52% terbukti memotong pesan
  party jadi elipsis di autotest — 53% batas utuh), sisanya
  jurnal Catatan Terakhir, pusat bersih, satu info satu tempat.
- Menu HP: tab 44, tombol bawah 38 (bust party tetap).
- Title v132.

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
  Hunter tuntas. Frame explore headless rata-rata ~21,6ms.
- Checkpoint v132 (ui132.elegan), migrasi v131 audit nyala,
  fuzz ui132 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 3560 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v132-before/ (7 layar v131), sesudah
  qc/v132-after/ (party/luka/ekspresi/senjata 844x390 +
  party/luka/senjata 740x360), dicek mata: bar battle ramping,
  analog/AKSI/TAS/panel Sela ringkas, pilihan dialog lebih
  sempit, dunia lebih bernapas.
- Batas jujur: sprite/portrait tetap programmatic per pose; belum
  diuji HP fisik Klein; pill notifikasi panjang tetap maks 53%
  (di bawah itu pesan party terpotong elipsis, terbukti autotest).
