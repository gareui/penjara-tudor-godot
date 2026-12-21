# QC v123 — Interaksi antar-NPC + sheet varian musuh + balance akhir

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v122 commit c58556e.
Main: https://gareui.github.io/penjara-tudor-godot/?v=123

## Yang dilengkapi tuntas (advice Klein, bukan asal tambah)

### Interaksi antar-NPC
- 8 pasangan rendezvous (Petugas–Tahanan, Bram–Pemuja, Garam–Pendengar,
  Isolasi–Pendengar, Petugas–Juru Arsip, Pemuja–Isolasi, Bram–Tahanan,
  Garam–Juru Arsip): satu NPC berjalan BFS antar-ruangan menemui
  pasangannya yang menunggu, ngobrol berhadapan ±7 detik (bubble
  NGOBROL/TUKAR TUGAS, gerak badan, suara kertas/rantai menurut jarak,
  baris dialog terbaca bila pemain dekat), lalu **bertukar tugas nyata**:
  masing-masing mengambil target jadwal ruangan pasangannya sampai
  jadwal berganti. Timeout anti-macet bila rute tertutup.
- Reaksi kejadian: battle tumbang, quest bergerak, pathway/Sequence
  baru, party bertambah, artefak drop — kejadian memicu rendezvous
  lebih cepat, dibicarakan antar-NPC, dan disebut di dialog NPC.
- Jadwal kerja/istirahat/waspada pindah ruangan v122 tetap; suara
  aktivitas zona dan gerak props lingkungan tetap.

### Varian musuh monster/non-monster
- Overlay sheet lebih khas di explore+battle+portrait bust: tikus
  kumis/ekor bersegmen, laba taring racun menetes+jaring, gagak bulu
  berlapis+kertas cakar, Reader kacamata+rantai cap SITA, Provoker
  senyum ejek bergigi+lilin bahu (**bukan api**), Clown hidung merah/
  air mata rias/kipas kartu, Hunter tudung+jebakan rahang, tahanan
  bekas luka+belenggu pecah. Shading rim lentera kiri + bayangan
  kanan, ekspresi alis marah sehat / takut sekarat (label TAKUT di
  portrait), luka streak + stump berlabel BUNTUNG + genangan gore.
- Counter khas 8 varian terbaca di battle dan berefek nyata: garam
  segel vs Provoker/Clown bound 2, Bram tembak tangan cap/jebakan
  Reader/Hunter +20%, tusuk buntung tahanan vs monster +25%; formasi
  rapat memotong skill pathway musuh jadi 75%.
- Drop: bahan canon LOTM Wiki (kelenjar laba, corpse lily, lidah
  parrot, dust wraith, thousand-faced blood) + bahan fan ditandai
  (fan); characteristic hanya dari Beyonder; artefak tersegel fan
  peluang varian Beyonder naik 35% (elite/boss tetap pasti).
  Sumber sama v122: lordofthemysteries.fandom.com Red Priest
  Pathway/Advancement, List of Mysticism Ingredients, Beyonder
  Characteristics; lordofmysteries.wiki.gg Sealed Artifact.

### Party 4 + props/senjata
- Morale 0–100: naik dari banter/kemenangan/rekrut/skill sosial,
  meluruh ke 55, memengaruhi damage party (0,90–1,10x) dan combo
  party +4 tiap giliran ke-5 bila morale ≥70 dan party 4.
- Formasi di Loadout: RAPAT (jarak rapat, musuh -akurasi, skill musuh
  terpotong), LEBAR (menyamping lebar, damage party +8%), JAGA
  (berbaris, pulih HP+pikiran tiap giliran) — terbaca di explore
  dan battle, tersimpan checkpoint.
- Banter menyebut formasi/morale, pacing diperjarang 38→45 detik;
  loadout 12 baris dirapikan agar tidak tumpang tindih.
- Props: palu/landasan/bilah panas bengkel, botol+garam racik, pisau
  di batu asah, segel Tudor di tong/peti; senjata party Lv.3 kilau
  perak + label Lv.3 + chip morale di explore/battle.

### Skill luar battle + balance/pacing
- Sosial (provoke/ejek/senyum/bantahan/hasutan/konspirasi): bila ada
  obrolan antar-NPC, pemain ikut masuk — morale +5, pikiran +4,
  rakitan berikutnya +1. Indra/jejak/ramalan menyebut pasangan NPC
  yang sedang berinteraksi. Ingatan/nama memberi fokus ritual/
  crafting. Api luar battle tetap ditolak manusia/Seq.8/Reader/Seer,
  berfungsi Pyromaniac Seq.7 (autotest v122 tetap hijau).
- Balance akhir: strike party4 senjata Lv.3 + artefak Jantung Panji
  Lv.3 + formasi lebar + morale 86 + combo terukur autotest
  <56 dmg/turn ke torso boss; rendezvous tiap ±48 detik sesudah
  obrolan, banter 45 detik.

### Save/QC
- Checkpoint v123: morale, formasi, tugas tukar NPC, kejadian NPC
  tersimpan; migrasi v122 (morale 55, formasi rapat); fuzz morale
  999, formasi/event hantu, tugas tembok/NPC hantu disanitasi.
- Autotest **2811 cek PASS** (v122: 2796), termasuk rendezvous
  ngobrol+tukar tugas simulasi penuh, counter garam vs Provoker,
  combo/balance, skill sosial/indera interaksi, playthrough party4
  vs Laba-laba Hitam, save/migrasi/fuzz v123. Frame explore headless
  ~18,7ms (<50ms).
- Screenshot `qc/v123-after/` 844x390: interaksi123 (bubble antar-NPC),
  monster123 (gagak buntung takut), musuh123 (Clown counter),
  party123 (formasi lebar morale), props123, senjata123 (loadout
  formasi/morale Lv.3), ekspresi123 (reaksi kejadian di dialog),
  luka123 (laba buntung gore). Audit geometri 844x390 semua shot +
  740x360 interaksi/senjata: OOB/overlap 0.

## Batas jujur
- Varian musuh tetap sheet kind dasar + overlay khas prosedural,
  bukan sheet frame-by-frame terpisah per varian; portrait varian =
  bust dasar + tanda khas. Lebih terbaca beda, belum sheet khusus.
- Rendezvous antar-NPC terjadwal berpasangan tetap; belum ada
  kebutuhan/ingatan jangka panjang per NPC di luar kejadian terakhir.
- Bubble obrolan bisa tertutup HUD jurnal bila NPC di tepi atas layar.
- Balance/morale/formasi terukur headless; rasa fun, frekuensi
  obrolan/banter, dan lag crowd tetap verdict playtest HP Klein.
