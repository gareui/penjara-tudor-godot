# QC v128 — Elegan tidak memenuhi layar

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v127 commit 821679b.
Main: https://gareui.github.io/penjara-tudor-godot/?v=128

## Audit screenshot v127 (qc/v128-before/, layar terpadat)
- Explore party4: tombol order TUNGGU terjepit/bertumpuk teks SERANG
  di panel Sela 176 (tombol 57px), tumpukan panel+KENDALIKAN+order
  memenuhi pojok kanan atas.
- Battle luka: nama party "Tahanan Sel Baru" terpotong tertutup
  analog target di tepi kiri.
- Loadout senjata: pill pesan menu terpotong elipsis
  ("Pengikis Garam ikut party (4/4) — garam segel. Atu…").

## Perubahan v128
- Panel Sela 192, tombol KENDALIKAN/order ramping (30px), order
  62px sama lebar — TUNGGU utuh, hierarki pojok kanan napas.
- Nama party battle bentuk pendek (Tahanan Baru) beralas gelap,
  posisi ter-clamp tepi layar, tak tertutup analog.
- Pill pesan menu selebar baris penuh di atas tombol PENGATURAN/
  TUTUP + font menyusut sebelum elipsis; pesan rekrut party
  dipersingkat di sumber — pill Loadout utuh terbaca.
- Notifikasi pill antrean prioritas maks 3 + dedup + jurnal
  Catatan Terakhir tetap, pusat bersih, satu info satu tempat.
- Title v128.

## Fungsi yang dijaga (autotest)
Manusia→6 evidence→ritual, api hanya Pyromaniac Seq.7 (Seq.8
ditolak, Seq.7 berfungsi), skill kosong tetap kosong, bust party4
morale/formasi/skill/loadout, NPC ingatan/hubungan/interaksi/jadwal,
musuh monster/non-monster pathway skill/drop artefak, skill luar
battle, props rantai/tong/peti, pisau/pistol/senapan, luka/buntung
gore, quest/boss/pathway Seq.9-6/artefak/crafting/ending, lentera
gradien anti-dizzy nyaman.

## Balance/performa/save
- Balance tidak diubah; playthrough party4 morale 84 vs Penjaga
  Hunter tuntas. Frame explore headless rata-rata ~19,2ms.
- Checkpoint v128 (ui128.elegan), migrasi v127 audit nyala,
  fuzz ui128 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 3184 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v128-before/ (7 layar v127), sesudah
  qc/v128-after/ (party/luka/ekspresi/senjata 844x390 +
  party/luka/senjata 740x360), dicek mata: TUNGGU utuh, nama
  Tahanan Baru terbaca beralas, pill Loadout utuh tanpa elipsis.
- Batas jujur: sprite/portrait tetap programmatic per pose; belum
  diuji HP fisik Klein; analog battle target tetap tampil (alat
  bidik limb, disengaja).
