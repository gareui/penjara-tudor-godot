# QC v135 — Elegan tidak memenuhi layar VIII

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v134 commit 0d1b124.
Main: https://gareui.github.io/penjara-tudor-godot/?v=135

## Audit screenshot v134 (qc/v135-before/, layar terpadat)
- Battle luka: pill pesan + pill transient atas saling menimpa;
  teks tag terpotong bust; bar bawah k=0,55 masih ~28% tinggi.
- Explore party4: pill notifikasi bawah teks terpotong tepi
  (baseline +22 di pill tinggi 24); analog 42, AKSI/TAS 70/64.
- Dialog ekspresi: narasi maks 0,22 alpha 0,84, bust 0,16,
  pilihan 36% lebar.
- Loadout: tab 40 + tombol bawah 34; hint pill 34.
- Pill tujuan min 216 > maks 740x0,28=207 (clamp tak konsisten
  di HP 740).

## Perubahan v135
- Battle: pill pesan maks 38% tinggi 26 y10; transient tinggi 18
  y40 (celah 4px, tak menimpa); bar k min 0,52; bust 70x88;
  tag/counter 160x30 transparan 0,68, tak terpotong bust.
- Dialog: narasi maks 0,21 alpha 0,82; bust 0,15 (maks 124);
  pilihan 34% lebar.
- Explore: pill notifikasi tinggi 22 y-34, baseline +19 di dalam
  pill (teks utuh), durasi 2,2 dtk, maks 53% (pesan party utuh),
  target sentuh tetap 28; pill tujuan maks 27% min 204 (muat
  740); analog radius 40, AKSI 66/TAS 60.
- Notifikasi: antrean ambient maks 2 + dedup + prioritas utuh,
  sisanya jurnal Catatan Terakhir, pusat bersih, satu info satu
  tempat.
- Menu HP: tab 38, tombol bawah 32 (bust party tetap);
  hint pill 32.
- Title v135.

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
  Hunter tuntas. Frame explore headless rata-rata ~21,0ms
  (xvfb render ~116ms di mesin ini, bukan jalur ukur resmi;
  cek frame <50ms hanya lolos headless, sama seperti v134).
- Checkpoint v135 (ui135.elegan), migrasi v134 audit nyala,
  fuzz ui135 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 3842 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v135-before/ (7 layar v134), sesudah
  qc/v135-after/ (party/luka/ekspresi/senjata 844x390 +
  party/luka/senjata 740x360), dicek mata: pill battle tak lagi
  menimpa, pill notifikasi utuh, analog/AKSI/TAS ringkas,
  dunia lebih bernapas.
- Batas jujur: sprite/portrait tetap programmatic per pose; belum
  diuji HP fisik Klein; pill notifikasi panjang tetap maks 53%
  (di bawah itu pesan party terpotong elipsis, terbukti autotest);
  panel Sela tidak diperkecil lagi karena teks sudah padat;
  screenshot 740x360 ter-render 844x390 oleh stretch xvfb
  (sama seperti v134), geometri 740 dijaga autotest.
