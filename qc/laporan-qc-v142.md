# QC v142 — Audit akhir penutup mandat

Siklus penutup mandat 21 Des 2026 sampai 22:00 WIB. Basis v141
commit dc3a7f2.
Main: https://gareui.github.io/penjara-tudor-godot/?v=142

## Audit screenshot v141 (qc/v142-before/, layar terpadat)
- Bust boss/elite: nama dedup v141 menyisakan kotak 62x80
  hampir kosong, portrait kecil 50x38 di sudut atas.
- Panel Sela explore: header "Sela · ikut" mengulang order
  yang sudah ditunjukkan tombol IKUT aktif di bawahnya.
- Pill label limb "Tangan kanan 17/17" padding 30: lebar
  kosong di dua sisi teks.

## Perbaikan v142
- Bust portrait (`_bust_reserve142`): ruang bawah menurut label
  yang benar-benar tampil — nama+ekspresi 42, nama saja 30,
  ekspresi saja 22, tanpa label 8; portrait+shade+varian
  mengisi sisa kotak, garis pemisah hanya bila ada label.
- Header Sela (`_sela_header142`): nama saja; "Sela · KAMU"
  tetap saat Sela dikendalikan. Order satu tempat di tombol.
- Pill label limb (`_limb_label_w142`): faktor aman 1,28
  tetap, padding 30->18, tinggi 24->22, baseline di dalam.
- Seleksi limb tetap highlight mask terang terpilih + redup
  bagian lain + buntung merah gelap + satu label kecil, tanpa
  lingkaran/ikon melayang. Notifikasi pill antrean prioritas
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
  Hunter tuntas. Frame explore headless rata-rata ~24,1ms.
- Checkpoint v142 (ui142.elegan), migrasi v141 audit nyala,
  fuzz ui142 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 4520 cek (termasuk reserve bust 42/30/22/8,
  header Sela dedup, pill limb ramping, audit geometri +
  target sentuh 20 layar x 844x390 + 740x360: OOB/overlap 0,
  kecil 0; audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v142-before/ (11 layar v141), sesudah
  qc/v142-after/ (11 layar sama: party/luka/ekspresi/senjata/
  boss/party-battle 844x390 + party/luka/senjata/boss/
  party-battle 740x360), dicek mata: bust boss portrait penuh
  tanpa kotak kosong, header Sela tanpa order dobel, pill limb
  ramping, pusat layar bersih.
- Batas jujur: sprite/portrait tetap programmatic per pose;
  analog battle kiri bawah masih menimpa sprite party paling
  kiri (Bram) di party-battle; belum diuji HP fisik Klein.
