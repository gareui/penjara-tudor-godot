# QC v122 — Dunia hidup pindah ruangan + monster/pathway enemy + party4

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v121 commit a6c2bb6.
Main: https://gareui.github.io/penjara-tudor-godot/?v=122

## Yang dilengkapi tuntas (advice Klein, bukan asal tambah)

### Dunia hidup nyata
- 8 NPC (Bram, Pemuja, Petugas Sita, Tahanan Sel Baru, Pengikis Garam,
  Tahanan Isolasi, Pendengar, Juru Arsip) benar-benar **berjalan BFS
  antar-ruangan** mengikuti jadwal kerja/istirahat/waspada tiap ~45 detik:
  rute kerja/patroli/istirahat per NPC (petugas ke Arsip Sitaan, tahanan2
  ke Lorong Labirin, juru arsip ke rak salin, dst), frame jalan nyata
  dari sheet explore, label KERJA/PATROLI/ISTIRAHAT, debu kaki.
- Dekat pemain (<150px) NPC berhenti dan menghadap (tetap bisa diajak
  bicara); waspada + hero Beyonder/artefak aktif = reaksi berhenti.
- Suara aktivitas kerja per NPC/zona (kertas arsip, rantai garam, pintu
  Bram, tetes Pendengar) ter-throttle 8 detik, volume menurut jarak.
- Reaksi dialog: artefak > pathway/Sequence > banter party > party4 >
  quest > jadwal/ruangan NPC saat ini.
- Props bergerak diperluas: kasur debu bernafas, bengkel percik, racik
  uap naik, batu asah percik gesekan, lemari debu rak — selain tong
  tetes/peti debu/rantai kilau v121.

### Monster + Beyonder enemy per zona (8 varian baru)
- Monster fan: Tikus Kanal Tudor (Kanal), Laba-laba Hitam Tudor (Arang),
  Gagak Arsip Tudor (Arsip Timur) — siluet overlay khas (ekor/telinga/
  gigi, 8 kaki/mata racun/kelenjar, sayap/paruh/bulu arsip), limb label
  khas, telegraf dua pola, spesial ranged/area, kecepatan khas.
- Beyonder: Pemuja Provoker Seq.8 (Kapel Garam, ejekan — **bukan api**),
  Juru Sita Reader Seq.8 (Ruang Sita, cap sita), Sipir Clown Seer Seq.8
  (Kanal, kartu borgol), Penjaga Hunter Seq.9 (Labirin, jebakan) —
  skill pathway tiap 4 giliran, JAGA memotong, counter terbaca di battle.
- Manusia biasa: Tahanan Mengamuk (rantai putus) — tanpa characteristic.
- Drop riset LOTM Wiki: Black Hunting Spider's Poison Gland (canon),
  Rootstock of an Evil Corpse Lily Cluster + Tongue of a Cuspids Parrot
  (Provoker Seq.8 canon), Dust of Ancient Wraiths + Thousand-faced
  Hunter's Blood (Seer canon); Ekor Tikus Kanal + Bulu Gagak Arsip
  ditandai **(fan)**. Characteristic hanya dari Beyonder.
  Sumber: lordofthemysteries.fandom.com Red Priest Pathway/Advancement,
  List of Mysticism Ingredients, Beyonder Characteristics;
  lordofmysteries.wiki.gg Sealed Artifact.

### Party 4 tuntas
- Skill khas tiap 3 giliran: Bram Tembak Pistol Sita (peluru, tangan
  musuh), Tahanan Tusuk Buntung (limb terlemah), Garam Tabur Segel
  (bound + pikiran pulih, 1,8x vs wraith/cultist).
- Order berefek nyata: SERANG penuh+skill, IKUT dmg 75% tapi musuh
  -akurasi (menjaga barisan), TUNGGU tidak menyerang +2 HP/giliran.
  Ikon order di explore/battle.
- Senjata party Lv.1-3 di Bengkel fisik (besi, +perak Lv.3; DMG +2/Lv,
  visual pisau/pistol/senapan membesar, bintang Lv). Rawat luka buntung
  di Meja Racik (kain+garam: luka bersih, HP +10) — tanpa rawat luka
  tetap permanen.
- Banter antar anggota berkala ~38 detik (komposisi Bram/Garam/Sela/
  Tahanan, HP rendah, luka, artefak, pathway, zona) + morale kecil;
  dialog party menampilkan banter; rekrut disambut komentar Sela.
- Formasi explore mengikuti arah jalan hero (di belakang, berjenjang
  menyamping), Sela breadcrumb tetap; formasi battle berjenjang + order.
- Ekspresi unik TAHAN (luka)/LELAH/SIAGA (tunggu)/JAGA (ikut)/WASPADA +
  aksen warna per anggota. Loadout: senjata+Lv+skill+order+luka terbaca,
  ikon pisau/senapan/garam khas.

### Skill luar battle + balance
- Skill indra/jejak/ramalan menyebut musuh + NPC terdekat, aktivitas
  jadwal, dan zonanya; skill ingatan/nama merawat HP party; skill sosial
  menguatkan morale party. Api luar battle tetap ditolak untuk
  manusia/Seq.8/Reader/Seer, berfungsi Pyromaniac Seq.7 (autotest).
- Balance party4: diminishing anggota kedua, skill cooldown pola,
  order tukar dmg/pertahanan; strike party4+artefak Jantung Panji Lv.3+
  senjata Lv.3 terukur <48 dmg/turn ke torso boss (autotest).

### Save/QC
- Checkpoint v122: posisi NPC + senjata party tersimpan; migrasi v121
  (NPC home, senjata Lv.1, roster varian ter-spawn); fuzz posisi NPC
  rusak/tembok, weapon_lv 99, bahan hantu disanitasi.
- Autotest **2796 cek PASS** (v121: 2721), frame explore headless
  ~18-20ms (<50ms). Audit geometri shot v122 844x390 + 740x360
  OOB/overlap 0.
- Screenshot `qc/v122-after/`: hidup122 (NPC patroli), monster122
  (Laba-laba Hitam), musuh122 (Provoker counter), party122 (formasi+
  senjata+luka), partybattle122 (vs Clown), props122, senjata122
  (loadout), ekspresi122 (banter dialog).

## Batas jujur
- Varian musuh memakai sheet/mask kind dasar + overlay siluet khas,
  bukan sheet frame-by-frame terpisah per varian; portrait bust varian
  = portrait kind dasar. Terbaca beda, belum sekelas sheet khusus elite.
- NPC berjalan antar-ruangan di rute terjadwal tetap; belum punya
  kebutuhan/ingatan jangka panjang atau interaksi antar-NPC.
- Banter berkala bisa terasa sering di HP; label aktivitas NPC dan
  suara aktivitas perlu verdict telinga/mata Klein.
- Balance party4+senjata Lv.3+artefak Lv.3 terukur headless, rasa fun
  dan lag crowd tetap verdict playtest HP Klein.
- Artefak tetap 4 kreasi fan grade 3/2; bahan Seq.5/6 baru masuk pool
  drop/ritual sesuai tier, belum ada gear khusus berbahan baru itu.
