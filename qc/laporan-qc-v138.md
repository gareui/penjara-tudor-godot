# QC v138 — Battle/dialog tidak sumpek XI (dedup satu info satu tempat)

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v137 commit e27ddfd.
Main: https://gareui.github.io/penjara-tudor-godot/?v=138

## Audit screenshot v137 (qc/v138-before/, layar terpadat)
- Battle party4/boss: counterplay tampil 3x sekaligus — pill pesan
  battle ("...JAGA memotongnya"), pill transient/spesial
  ("Lemparan sumbu lilin — JAGA / patahkan..."), dan kotak Counter
  kanan yang terpotong bust ("Counter: JAGA · patahkan tangan" tak
  terbaca), plus label WASPADA di bust. Sumpek + duplikat.
- Battle luka: pill spesial + baris Counter mengulang counterplay
  yang sama.
- Tag pathway kanan "BEYONDER · Pyromaniac Seq.7" menyusut sampai
  tak terbaca di pill 148px.
- Dialog ekspresi: panel narasi menyusut (maks 19% tinggi) membuat
  tinggi baris ~10px tetapi font minimum 18px — 4 baris teks
  tumpang tindih, tidak terbaca.

## Perbaikan v138
- Dedup telegraf (`_telegraf_dedup138`): bila pesan battle sudah
  memuat nama telegraf atau "JAGA", pill transient disembunyikan.
  Bila pesan belum menyebutnya, pill transient tetap tampil —
  info counterplay tidak pernah hilang.
- Dedup spesial (`_spesial_dedup138`): pill spesial + hitung mundur
  tidak diulang bila pesan battle sudah memuat nama serangan/JAGA.
- Counter (`_counter_tampil138`): baris Counter hanya tampil bila
  counterplay belum tampil di pesan/pill telegraf/pill spesial;
  selain itu tag musuh satu baris (MANUSIA/MONSTER/pathway).
- Label WASPADA bust disembunyikan saat telegraf (portrait waspada
  + pesan sudah menyampaikannya); LELAH tetap tampil.
- Tag pathway dipendekkan jadi label saja ("Pyromaniac Seq.7",
  warna merah = Beyonder) — terbaca di pill 148px.
- Dialog (`_dialog_geom138`): panel narasi mengikuti jumlah baris
  (52 + baris*21, maks 34% tinggi), font tidak pernah lebih tinggi
  dari barisnya, tiap baris font menyusut muat lebar panel.
- Seleksi limb tetap highlight mask terang terpilih + redup bagian
  lain + buntung merah gelap + satu label kecil di atas kepala,
  tanpa lingkaran/ikon melayang (v137 dijaga).
- Notifikasi pill antrean prioritas maks 2 + dedup, pusat bersih
  (dijaga autotest).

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
  Hunter tuntas. Frame explore headless rata-rata ~20,0ms
  (xvfb render di mesin ini bukan jalur ukur resmi).
- Checkpoint v138 (ui138.elegan), migrasi v137 audit nyala,
  fuzz ui138 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 4142 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0; geometri dialog 1-6 baris x
  390/360 font<=baris; dedup telegraf/spesial/Counter 7 cek).
- Screenshot sebelum qc/v138-before/ (11 layar v137: party/luka/
  ekspresi/senjata/boss/party-battle 844x390 + party/luka/
  senjata/boss/party-battle 740x360), sesudah qc/v138-after/
  (11 layar sama), dicek mata: party-battle satu pill pesan saja,
  tag "Pyromaniac Seq.7" terbaca satu baris, boss tanpa pill
  transient ganda, luka Counter hilang (pill spesial saja),
  dialog 4 baris terbaca tanpa tumpang tindih, party4 lega,
  pusat layar bersih.
- Batas jujur: sprite/portrait tetap programmatic per pose; roda
  besar Bram adalah prop sprite-nya, bukan UI; belum diuji HP
  fisik Klein; panel dialog 4+ baris kini lebih tinggi (maks 34%)
  demi keterbacaan — pilihan dialog bergeser naik otomatis.
