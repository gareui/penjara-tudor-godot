# QC v136 — Elegan tidak memenuhi layar IX

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v135 commit 37588c2.
Main: https://gareui.github.io/penjara-tudor-godot/?v=136

## Audit screenshot v135 (qc/v136-before/, layar terpadat)
- Battle luka: portrait di pill pesan 26x29 meluber keluar pill
  tinggi 26; pill transient tinggi 18 tapi baseline teks +18 dan
  pusat ikon +15 (teks/ikon terpotong tepi bawah); tag pathway
  teks lebar 176 > pill 160, garis pemisah 164, baseline counter
  +32 > tinggi pill 30 (counter terpotong).
- Explore party4: portrait Sela 27x34 di panel tinggi 36 mulai
  y+3 (meluber 1px bawah), ikon lapar/pikiran/rantai pusat +35
  di panel 36 (meluber bawah); analog 40, AKSI/TAS 66/60.
- Dialog ekspresi: narasi maks 0,21 alpha 0,82, bust 0,15
  maks 124, pilihan 34% lebar.
- Loadout: tab 38 + tombol bawah 32; hint pill 32 dengan tombol
  LEWAT tinggi 26 (< target sentuh 28).
- Pill tujuan min 204 maks 27%.

## Perubahan v136
- Battle: portrait pill pesan 20x20 di dalam pill 26; transient
  baseline +14, pusat ikon +9 (di tengah pill 18); tag 152,
  teks maks 152, pemisah 124, baseline counter +28 di dalam
  pill 30; bar k min 0,50; bust 66x84.
- Explore: portrait Sela 24x30 di dalam panel 36, ikon
  lapar/pikiran/rantai pusat +33; analog radius 38,
  AKSI 62/TAS 56; pill tujuan maks 26% min 196 (muat 740).
- Dialog: narasi maks 0,20 alpha 0,80; bust 0,14 (maks 116);
  pilihan 32% lebar.
- Notifikasi: durasi pill 2,0 dtk, antrean ambient maks 2 +
  dedup + prioritas utuh, sisanya jurnal Catatan Terakhir,
  pusat bersih, satu info satu tempat.
- Menu HP: tab 36, tombol bawah 30 (bust party tetap);
  hint pill 30, tombol LEWAT tinggi 28 (target sentuh utuh).
- Title v136.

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
  Hunter tuntas. Frame explore headless rata-rata ~19,9ms
  (xvfb render ~110ms di mesin ini, bukan jalur ukur resmi;
  cek frame <50ms hanya lolos headless, sama seperti v135).
- Checkpoint v136 (ui136.elegan), migrasi v135 audit nyala,
  fuzz ui136 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 3936 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v136-before/ (7 layar v135), sesudah
  qc/v136-after/ (party/luka/ekspresi/senjata 844x390 +
  party/luka/senjata 740x360 native), dicek mata: portrait pill
  battle di dalam pill, teks transient utuh di tengah pill,
  tag+counter utuh di dalam pill, portrait/ikon Sela di dalam
  panel, analog/AKSI/TAS ringkas, dunia lebih bernapas.
- Batas jujur: sprite/portrait tetap programmatic per pose; belum
  diuji HP fisik Klein; pill notifikasi panjang tetap maks 53%
  (di bawah itu pesan party terpotong elipsis, terbukti autotest);
  panel Sela tidak diperkecil lagi karena teks sudah padat.
