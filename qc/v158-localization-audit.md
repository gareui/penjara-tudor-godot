# v158 — Audit Lokalisasi EN (Designer/Localization)

Baseline v157 (`0eddf85`), `scripts/main.gd` 23.423 baris. Audit ini
**tidak mengubah file game**; alatnya `tools/audit_english_v158.py`
(read-only, bisa dijalankan ulang sebagai gate).

```
python3 tools/audit_english_v158.py                 # ringkasan
python3 tools/audit_english_v158.py --list battle   # daftar per kategori
python3 tools/audit_english_v158.py --list-visible  # semua sisa ID visible
python3 tools/audit_english_v158.py --fail-over 0   # gate: exit 1 bila sisa
```

## 1. Angka baseline

| | literal | unik |
|---|---:|---:|
| String literal `main.gd` | **30.905** | 7.203 |
| scope autotest/shot (`_setup_shot`…`_run_autotest`, baris 14.530–23.423) | 15.109 (48,9%) | — |
| scope gameplay | 13.074 | — |
| scope data (const registry) | 2.722 | — |
| klasifikasi visible (tampak pemain) | 3.165 | — |
| klasifikasi internal (key/id/path/check) | 27.677 | — |
| klasifikasi ambiguous (nama proper/hex/key) | 63 | — |
| **Terdeteksi Indonesia & visible** | **3.025** | **2.500** |
| Terdeteksi Indonesia & internal (jangan disentuh) | 12.011 | — |

Jadi pekerjaan terjemahan nyata ≈ **2.500 string unik visible**
(3.025 kemunculan; selisihnya pengulangan nama zona/musuh/label).
Visible yang sudah EN: pathway/Sequence, 20 nama bahan canon LOTM,
`Provoke`, label `Seq./SP/CD/DMG`, nama proper (Sela/Bram/Tudor).

File lain:
- `web/shell.html`: 15 teks visible ID (loading screen + fallback) —
  termasuk `lang="id"`, judul `PENJARA TUDOR`, subjudul, tahap loading,
  tip kontrol, pesan error. Wajib ikut v158.
- `project.godot`: `config/name` + `config/description` ID (2).
- `scenes/main.tscn`: tidak ada teks.
- `assets/level/penjara_tudor.ldtk`: 210 identifier, 0 teks pemain
  (153 identifier ber-ID seperti `tembok`, `retak_lantai` = internal).
- Gambar: `splash_logo.png` + `title_bg.png` dicek visual — **tidak ada
  teks terpanggang**. Sheet Gemini lain belum dicek satu-satu; spot-check
  tarot/UI saat QC screenshot.

### ID visible per kategori (literal / unik)

| kategori | n | kategori | n |
|---|---:|---|---:|
| dialog/NPC | 277/238 | journal/evidence | 50/48 |
| battle | 212/187 | NPC/dialog | 49/49 |
| explore/interact | 190/180 | item | 48/46 |
| HUD/explore | 152/150 | enemy/save-migration | 46/37 |
| skill | 150/147 | battle/limb | 42/40 |
| crafting | 147/140 | loadout | 40/37 |
| coin/ritual | 136/124 | enemy/world | 40/40 |
| popup/doc (DOCS 22 dok) | 133/133 | menu/action | 39/38 |
| journal/acting | 127/127 | menu/profile | 39/38 |
| ending | 118/102 | HUD/objective | 35/35 |
| battle/telegraph | 110/110 | settings | 33/29 |
| skill/battle | 106/60 | prolog | 32/32 |
| zone/key (key logika!) | 93/33 | zone/sign | 32/31 |
| achievement | 78/78 | inventory/item | 28/28 |
| other | 78/66 | item/artifact | 27/27 |
| NPC/dialog+party | 62/62 | journal/map+quest+book | 77/64 |
| zone + zone/HUD | 119/85 | title/loading+settings+bekal | 25/24 |
| hint (+journal) | 23/23 | pathway, NPC, menu, popup, notif | 38/36 |

Titik terpadat: `_dialog_data` 197, `_interact` 190, `_draw_menu` 155,
`DOCS` 132, `_draw_explore` 123, `SKILL_TREE` 107, `_act_skill` 106,
`ACTING119` 96, `ACHIEVEMENTS` 75, `_dialog_action` 74.

## 2. Internal — JANGAN diubah (save/logika kompatibilitas)

Mengubah ini tidak menerjemahkan apa pun, hanya memutus save lama /
autotest / lookup aset:

- **Save**: `SAVE_PATH="user://penjara_tudor_v2.json"`, semua key
  `meta{}` (baris 504) dan key checkpoint (baris 4061–4066), nilai
  `difficulty` (`santai/tudor/hangus`), `pathway`
  (`red_priest/reader/seer`), `weapon` (`pisau/pisau_tajam`),
  `armor_owned/equipped` (`mantel/rompi/...`), `sela_order`
  (`ikut/tunggu/serang`), `party_form123` (`rapat/lebar/jaga`),
  `menu_tab`, `state`, `battle_sub`, `coin_context/phase/choice`
  (`lentera/padam`), `ritual_mode`, `map_tool` (`tinta/hapus/...`).
- **ID registry**: item (`roti,penenang,kain,minyak,peluru,perak,daging,
  daun,besi,jebakan_besi,garam,jamur,abu,lilin`), skill (35 id),
  craft/gear/bahan/artefak id, achievement/ending/hint id, NPC id
  (`npc_*`), enemy `kind`, limb id (`kepala,lengan,kaki,torso,
  tangan_kanan,...`), icon kind (termasuk yang ID: `rantai_sela,janji,
  dokumen,daun,sumur,patah,pisau,besi,jebakan_besi,garam,bengkel,racik,
  cuaca,jamur,abu,telinga,rantai,lonceng,sumbu,bak,lunas,bisik,papan,
  berdua,jangkar`), nama file aset/sfx/sheet, `choices{}` key+nilai
  (`papan:berdua`, `timbang:lunas`, ...), `acting_log119` key,
  `prop_used` key, `npc_event123`, `last_acting_key`.
- **Autotest/shot**: 15.109 literal (nama `_check`, mode shot, fuzz) —
  biarkan Indonesia; bukan teks pemain. Kecuali cek yang membaca teks
  pemain (lihat risiko 4).
- **Komentar**: ±seluruh komentar ID — biarkan (bukan pemain), kecuali
  header versi bila tim mau.
- **LDtk identifier**, baris `MAP`, protokol action
  (`dlg:`, `craft:`, `skill:`, `limb:`, `sela_order:ikut`, ...).

### Key internal yang BOCOR ke pemain lewat lookup (wajib display-map)

Ini jebakan terbesar: id diterjemahkan tidak cukup, karena id-nya
sendiri digambar:

| bocoran | lokasi | contoh tampil |
|---|---|---|
| `limb.capitalize()` | 4028, fallback `_limb_label` 1935 | "Tangan Kananmu dihancurkan" |
| `armor_equipped.replace("_"," ")` | 7730, 13714 | "Armor hero: mantel / rompi garam" |
| `order.to_upper()` party/Sela | 7705, menu loadout | IKUT/TUNGGU/SERANG |
| `party_form123.to_upper()` | 7719, loadout | RAPAT/LEBAR/JAGA |
| `_npc_rel_label124().to_upper()` | 10790 | label hubungan ID |
| nama musuh `foe["name"]` | spawn 1363–1606, disimpan checkpoint | lihat risiko 1 |
| nama zona `_zone_at_cell` | 2788–2823 | toast + papan + jurnal |
| `weather_name` dari `_zone_weather_raw` | 2830–2871 | label cuaca HUD |
| `MAT_SOURCE115` nilai | 472 | "pickup/elite/penjaga" di crafting |
| `_party_skill_name122`, `PARTY120.role` | 4667–4688 | role + skill party |
| ekspresi `WASPADA/LELAH` chip | 8984, 8989 | chip dialog |

## 3. Risiko terbesar (urut bahaya)

1. **Nama musuh = data save.** `foe_state` menyimpan `name` (4051) dan
   load memfilter/mencocokkan nama ID: `miniboss_kills` hanya menerima
   `["Sipir Sumur","Penakar Rantai","Sipir Menara"]` (1026),
   elite dideteksi `fname.begins_with("Penjaga Elite"/"Anjing Elite"/
   "Pemuja Elite")` (4456), fallback spawn per nama di
   `_load_checkpoint` (4441–4456), cek `foe.name=="Sipir Isolasi"`
   (coin stakes). Ganti nama display tanpa migrasi = miniboss/achievement
   lama hilang + elite tak terdeteksi. **Solusi: simpan/tetap pakai nama
   internal ID, tampilkan lewat `_foe_display_name(name)`; atau migrasi
   peta ID→EN saat load.** Display-map lebih aman & reversibel.
2. **Nama zona = key logika di 93 tempat** (`zone/key`): `_fire_cost`
   (6638), cuaca (2830), battle bg (12549), lantai/tint, audio
   (876), `visited116` tersimpan + difilter `in ZONES116` saat load
   (4406), shortcut jurnal (3074). Ganti literal zona harus serentak di
   semua perbandingan + migrasi `visited116`, atau display-map
   `_zone_display(z)` dan key tetap ID. **Rekomendasi: display-map.**
3. **Protokol label tombol**: 101 label `primary:/menu:/danger:/circle:
   <icon>|TEKS` + 100 label `<icon>|TEKS` dialog. Terjemahkan hanya
   sesudah `|`; prefix/icon jangan disentuh (`_draw_buttons` 8374–8438
   mem-parse-nya). Salah satu = ikon hilang/tombol polos.
4. **Logika membaca teks pemain**: `_fase_dedup139` cek `"FASE" in
   battle_msg` (8907) — bila "Fase"→"Phase", cek harus ikut;
   autotest cek `_objective_text().begins_with("Jurnal")` (16776) dan
   cek lain yang `contains` teks ID — grep `_check(` yang membaca
   string tampilan sebelum jalan, sesuaikan ceknya (bukan gamenya).
5. **Konkatenasi, bukan format**: 715 baris `"..." + ... + "..."`,
   hanya satu `%02d` (14527). Fragmen seperti `"nya."`, `"mu
   dihancurkan."`, `" Infeksi "`, `"Bukti "` menempel ke nama/angka —
   terjemahan per-literal bisa menghasilkan grammar rusak
   ("Tangan Kanan" + "mu..."). Fragmen posesif `-nya/-mu` harus
   direstruktur jadi kalimat utuh EN, bukan diterjemahkan kata-per-kata.
6. **Data dictionary dua peran**: registry (`CRAFTS`, `SKILL_TREE`,
   `DOCS`, `EVIDENCE`, `ACHIEVEMENTS`, `ENDINGS119`, `ACTING119`,
   `BAHAN120`, `ARTEFAK120`, `NPC_NAME123`, `HINTS117`) mencampur key
   internal dan nilai display dalam baris yang sama — edit nilai
   `name/label/title/text/hint/desc/d1/d2/efek/lines` saja, key/id/
   icon/path/seq jangan.
7. **Panjang teks EN ≠ ID**: label tombol pendek ID (AKSI, TAS, RAKIT,
   JAGA, BALIK) jadi lebih panjang di EN (INTERACT, CRAFT, GUARD,
   BACK); pill notif/menu punya shrink-font + elipsis, tapi tombol
   battle/order Sela lebar tetap. QC screenshot 844×390 + 740×360
   wajib, terutama battle, loadout, dialog options.
8. **Judul game**: `PENJARA TUDOR` muncul di title (8550), shell.html,
   `project.godot`, prolog. Keputusan: EN penuh = **TUDOR PRISON**
   (rekomendasi audit); slug repo/Pages + `SAVE_PATH` tetap. Bila Klein
   mau nama proper dipertahankan, whitelist-kan di script audit.

## 4. Glosarium EN (konsisten, pakai ini)

Prinsip: istilah LOTM canon tidak diterjemahkan ulang; nama proper
(Sela, Bram, Tudor, Tingen, Alista) tetap; "kau" → "you" (narasi
orang kedua, gelap, hemat kata); Seq. tetap `Seq.7` (bukan Sequence 7
di label pendek).

### Pathway / Sequence (canon, sudah EN di game — jangan ubah)
Red Priest: Hunter 9 · Provoker 8 · Pyromaniac 7 · Conspirer 6
Reader: Reader 9 · Student of Ratiocination 8 · Detective 7 · Polymath 6
Seer: Seer 9 · Clown 8 · Magician 7 · Faceless 6
Istilah: Beyonder, pathway, Sequence, potion, characteristic,
spirituality (SP), digestion, madness, acting, sealed artifact,
evidence (bukti), ritual, altar. Api hanya Pyromaniac Seq.7;
Reader/Seer tanpa api — teks EN harus menjaga kalimat itu persis
("Fire answers only at Pyromaniac Seq.7" dsb), jangan sampai
terjemahan menyiratkan skill api untuk jalur lain.

### Stat & HUD
Tubuh→Body · Lapar→Hunger · Pikiran→Mind · Madness · Spirituality/SP ·
Digestion · Lentera→Lantern · Bukti→Evidence · Jurnal→Journal ·
Tujuan→Objective · Zona→Zone · Cuaca→(label cuaca diterjemahkan bebas
puitis: "debu garam"→"salt dust", "tetes air sumur"→"well drips") ·
Berdarah→Bleeding (ringan/berat→light/heavy) · Infeksi→Infection ·
Bisikan→Whispers · Telinga Tudor→Tudor Ear · Waspada→Wary ·
Lelah→Weary · Siaga→Alert.

### UI / tombol (singkatan pendek, muat tombol)
TAS→BAG · AKSI→ACT (tombol kanan; INTERACT bila muat) ·
SERANG→ATTACK · JAGA→GUARD · KABUR→FLEE · RANTAI→CHAIN ·
TUNGGU→WAIT · IKUT→FOLLOW · BALIK/KEMBALI→BACK · TUTUP→CLOSE ·
LANJUT→CONTINUE · RUN BARU→NEW RUN · RUN BARU+→NEW RUN+ ·
KESULITAN→DIFFICULTY · PENGATURAN→SETTINGS · KARAKTER→CHARACTER ·
BUKTI→EVIDENCE · ITEM→ITEMS · LOADOUT · SKILL→SKILLS · RAKIT→CRAFT ·
PETA→MAP · BUKU→BOOK · PELAJARI→LEARN · LEWAT→SKIP · BUAT→DRAW ·
TINTA→INK · URUNGKAN→UNDO · BERSIHKAN→CLEAR · PUTAR HP→ROTATE PHONE ·
KENDALIKAN SELA→CONTROL SELA · TENANG (tombol)→SEDATIVE ·
PENANDA BUKTI→EVIDENCE MARKERS · PETUNJUK KONTROL→CONTROL HINTS ·
MUSIK→MUSIC · SUARA→SOUND · TEKS→TEXT · KECIL/SEDANG/BESAR→
SMALL/MEDIUM/LARGE · GETAR→VIBRATION · NYALA/MATI→ON/OFF ·
BISU/PELAN→MUTE/LOW · CAPAIAN→ACHIEVEMENTS · GALERI→GALLERY ·
DOKUMEN→DOCUMENTS · QUEST SAMPING→SIDE QUEST · CATATAN TERAKHIR→
LATEST NOTES · FORMASI→FORMATION (rapat/lebar/jaga→tight/wide/guard) ·
PERINTAH→ORDER · MORALE tetap · ELITE tetap.
Kesulitan: SANTAI→CASUAL · TUDOR · HANGUS→SCORCHED.
Bekal: bekal→provisions (Senapan & peluru→Rifle & bullets,
Kain & bekal→Cloth & provisions).

### Coin — Segel Nasib
Segel Nasib→**Fate Seal** · KEPALA (lentera)→HEADS (lantern) ·
EKOR (gerhana padam)→TAILS (eclipse gone dark) ·
PILIH KEPALA/EKOR→CHOOSE HEADS/TAILS · Menang/Kalah→Win/Lose ·
serangan nasib→fate strike · telegraf→telegraph (pemicu→trigger limb).

### Item (14) & bahan
Roti keras→Hard Bread · Penenang→Sedative · Kain fragment→Cloth Scrap ·
Minyak lentera→Lantern Oil · Daging anjing→Dog Meat ·
Daun pahit→Bitter Leaf · Peluru perak→Silver Bullet · Perak→Silver ·
Besi rongsok→Scrap Iron · Jebakan besi→Iron Trap ·
Garam segel→Sealing Salt · Jamur Tudor→Tudor Mushroom ·
Abu Arang→Charcoal Ash · Lilin Segel→Sealing Candle.
Bahan fan: Ekor Tikus Kanal→Canal Rat Tail · Bulu Gagak Arsip→Archive
Raven Feather · Taring Anjing Penjara→Prison Hound Fang · Sisa Jaring
Laba Tudor→Tudor Spider Web Remnant · Cap Kertas Sita→Seizure Paper
Stamp · Kartu Borgol Clown→Clown Shackle Card (semua tetap ditandai
"(fan)"). Bahan canon LOTM sudah EN — jangan diubah.
Artefak: Lentera Daging Tudor→Tudor Flesh Lantern · Rantai Penakar→
Weigher's Chain · Topeng Sipir Besi→Iron Warden Mask · Jantung Panji
Kecil→Small Banner Heart. Efek samping→drawback (bukan "side effect"
di label pendek; "samping tersegel"→"drawback sealed").

### Skill (35; id tetap)
Hunter: Jebak→Trap · Indra→Senses · Jejak→Track · Samar→Blend ·
Provoke · Ejek Luka→Wound Taunt · Tantang→Challenge ·
Gagak Api→Fire Ravens · Api Padat→Compressed Fire ·
Tombak Api→Flame Spear · Akar Api→Fire Roots · Hasutan→Incite ·
Siasat→Scheme · Transformasi Api→Flame Transformation.
Reader: Baca Jejak→Read Tracks · Tanda Bukti→Mark Evidence ·
Ingatan Arsip→Archive Memory · Simpulan→Deduction ·
Bukti Kuat→Irrefutable Evidence · Bantahan→Rebuttal ·
Rekonstruksi→Reconstruction · Nama Utuh→Full Name ·
Tiru Jurus→Mimic Technique · Ensiklopedia Hidup→Living Encyclopedia ·
Putusan Agung→Grand Verdict.
Seer: Ramalan→Divination · Lempar Koin→Coin Toss · Intuisi→Intuition ·
Pengalihan→Misdirection · Langkah Licin→Slippery Step ·
Senyum Badut→Clown's Smile · Tukar Tempat→Swap Places ·
Kertas Pengganti→Paper Substitute · Wajah Lain→Another Face ·
Tubuh Lentur→Pliable Body · Ramalan Pasti→Certain Divination.
Party: Tembak Pistol Sita→Seizure Pistol Shot · Tusuk Buntung→
Severing Stab · Tabur Segel Garam→Scatter Sealing Salt.

### Crafting / gear / stasiun
Rakit→Craft/Forge (bengkel) · Racik→Mix/Brew (meja racik) ·
Bengkel Besi→Iron Workshop · Meja Racik→Mixing Table ·
Batu Asah→Whetstone · Asah pisau sita→Sharpen Seizure Knife ·
Pisau Sita (Tajam)→Seizure Knife (Sharp) · Rompi Garam→Salt Vest ·
Rantai Berduri Sela→Sela's Barbed Chain · Selendang Garam Sela→Sela's
Salt Shawl · Sarung Tangan Besi→Iron Gloves · Pisau Buru Hunter→
Hunter's Knife · Mantel Provoker→Provoker Cloak · Sumbu Api→Fire Wick ·
Jubah Bara→Ember Robe · Pena Besi→Iron Pen · Rompi Arsip→Archive Vest ·
Kaca Detective→Detective's Lens · Koin Rantai→Chain Coin ·
Topi Clown→Clown Hat · Kartu Besi→Iron Card · Belati Magma→Magma
Dagger · Mantel Salamander→Salamander Cloak · Pena Naga→Naga Pen ·
Jubah Kulit Naga→Naga-Hide Robe · Kartu Kabut→Mist Card ·
Jubah Kulit Bayangan→Shadow-Hide Robe · Jubah Arsip→Archive Robe ·
Topeng Wajah Lain→Another-Face Mask · mantel (armor awal)→patched cloak.
Halaman resep: Dasar→Basics · Party hero+Sela→Hero+Sela Party ·
Jalur Seq.9-6→Pathway Seq.9-6 · Artefak & Bahan→Artifacts & Materials.

### Musuh (display; nama internal ID tetap untuk save)
Penjaga→Guard, Sipir→Warden (bedakan!), Pemuja→Worshipper.
Penjaga Tudor→Tudor Guard · Pemuja Api→Fire Worshipper ·
Kepala Penjara Tudor→**Tudor Warden** (boss) · Anjing Penjara→Prison
Hound · Sipir Besi→Iron Warden · Gema Alista Tudor→Echo of Alista Tudor ·
Penakar Rantai→Chain Weigher · Sipir Sumur→Well Warden ·
Sipir Isolasi→Isolation Warden · Sipir Menara→Tower Warden ·
Sipir Cuci→Wash Warden · Sipir Kanal→Canal Warden ·
Tikus Kanal Tudor→Tudor Canal Rat · Laba-laba Hitam Tudor→Tudor Black
Spider · Gagak Arsip Tudor→Tudor Archive Raven · Juru Sita Pembaca→
Bailiff Reader · Pemuja Provoker→Provoker Worshipper · Sipir Clown
Kanal→Canal Clown Warden · Penjaga Hunter Labirin→Labyrinth Hunter
Guard · Tahanan Mengamuk→Rampaging Prisoner · Sela yang Kau
Tinggalkan→Sela, the One You Left Behind · pola Elite: "Penjaga Elite
Labirin"→"Elite Labyrinth Guard" (Elite di depan).
Limb: Kepala→Head · Rahang→Jaw · Torso · Tangan kanan/kiri→Right/Left
Hand · Kaki kanan/kiri→Right/Left Leg · kaki depan/belakang→front/hind
leg · Ekor sengat→Stinging Tail · Gelang kunci→Key Ring · Perisai
besi→Iron Shield · Rantai borgol→Shackle Chain · Panji di punggung→
Banner on its Back · Topeng Kepala Penjara→Warden's Mask ·
Kerudung wajah→Face Veil · Sayap kabut→Mist Wing · Ember sumur→Well
Bucket · Lentera lilin→Candle Lantern · Rantai Sela→Sela's Chain.

### NPC (proper tetap: Sela, Bram)
Pemuja→Worshipper · Petugas Sita→Seizure Officer · Tahanan Sel Baru→
New-Cell Prisoner · Pengikis Garam→Salt-Scraper · Tahanan Isolasi→
Isolation Prisoner · Pendengar→Listener · Juru Arsip→Archivist ·
"Sela, tahanan Tudor"→"Sela, Tudor prisoner" · "Bram, penjaga tua"→
"Bram, old guard". Role party: senapan tua→old rifle · pisau sel→cell
knife · garam segel→sealing salt.

### Zona (33; key internal tetap ID, display EN) & papan
Ruang Sita→Seizure Room · Arsip Sitaan→Seized Archive · Lorong
Labirin→Labyrinth Corridor · Gudang Timur→East Storeroom · Sel Baru→
New Cell · Ruang Jeruji→Barred Room · Labirin Jeruji→Barred Labyrinth ·
Lorong Bawah→Lower Corridor · Ruang Bawah Timur→East Lower Room ·
Sel Bawah→Lower Cell · Gudang Bawah→Lower Storeroom · Ruang Doa
Bawah→Lower Prayer Room · Arsip Bawah→Lower Archive · Dapur Bawah→
Lower Kitchen · Ruang Isolasi→Isolation Room · Kapel Garam→Salt Chapel ·
Sel Dengar→Listening Cell · Ruang Jamur Bawah→Lower Mushroom Room ·
Ruang Arang Bawah→Lower Charcoal Room · Ruang Lilin Bawah→Lower Candle
Room · Ruang Cuci Bawah→Lower Washroom · Gudang Garam→Salt Storeroom ·
Lubang Pembuangan→Drainage Pit · Ruang Timbang Bawah→Lower Weighing
Room · Sumur Bawah→Lower Well · Sumur Vertikal→Vertical Well · Labirin
Selatan→South Labyrinth · Ruang Tanpa Denah→Unmapped Room · Kanal
Bawah→Lower Canal · Altar Timur→East Altar · Gerbang Timur→East Gate ·
Sayap Arsip Timur→East Archive Wing · Menara Sipir→Warden's Tower.
Papan SIGNS = versi KAPITAL zona di atas (RUANG SITA→SEIZURE ROOM, dst;
BAWAH→LOWER, ARSIP→ARCHIVE, LABIRIN→LABYRINTH, GUDANG→STOREROOM,
SUMUR→WELL, KANAL→CANAL, PEMBUANGAN→DRAINAGE, KAPEL GARAM→SALT CHAPEL).
Landmark jurnal: Bengkel→Workshop · Racik→Mixing · Asah→Whetstone ·
Altar · Boss · Gerbang→Gate · Arsip Timur→East Archive.

### Ending / achievement / prolog (pola)
"KAU KELUAR"→"YOU GOT OUT" · "MANUSIA BIASA KELUAR"→"AN ORDINARY HUMAN
GOT OUT" · "PEMBAWA PANJI HANGUS"→"BEARER OF THE SCORCHED BANNER" ·
panji hangus→scorched banner (konsisten!) · "SAKSI NAMA UTUH"→"WITNESS
OF THE FULL NAME" · "PERTUNJUKAN TERAKHIR"→"THE LAST PERFORMANCE" ·
"PUTUSAN AGUNG"→"GRAND VERDICT" · "WAJAH YANG TIDAK DICATAT"→"THE
UNRECORDED FACE". Subjudul shell: "MANUSIA BIASA · IKUTI BUKTI · JANGAN
PERCAYA DINDING"→"AN ORDINARY HUMAN · FOLLOW THE EVIDENCE · DO NOT
TRUST THE WALLS".

## 5. Rekomendasi strategi implementasi aman

**Hibrida: ganti literal display + display-map untuk key yang bocor.**
Jangan bangun sistem i18n/translation-table penuh (monolit 23k baris,
satu bahasa target, Klein menyetujui EN penuh) — itu menambah lapisan
lookup di semua `_txt/_say` tanpa manfaat.

1. **Display-map dulu (kecil, aman)**: `_zone_display()`,
   `_foe_display_name()`, `_limb_display()`, `_armor_display()`,
   `_order_display()`, `_formation_display()` — key internal & save
   tidak berubah sama sekali, migrasi tidak perlu. Ini menutup risiko
   1–2 + semua bocoran lookup.
2. **Ganti literal visible per kategori** memakai daftar script audit
   (`--list <kategori>`), urutan: data registry (DOCS/EVIDENCE/
   SKILL_TREE/CRAFTS/ACHIEVEMENTS/ENDINGS/ACTING/HINTS) → dialog →
   battle/telegraph → menu/HUD/settings/title → explore/interact →
   shell.html + project.godot. Fragmen konkatenasi direstruktur jadi
   kalimat EN utuh saat disentuh.
3. **Jangan sentuh**: semua di §2. Grep pengaman sebelum commit:
   `git diff` hanya boleh mengubah nilai display; key/id/icon/action
   protocol identik.
4. **Sesuaikan cek yang membaca teks** (`_fase_dedup139`, autotest
   `begins_with/contains` teks ID) dalam commit yang sama.
5. **Gate**: `audit_english_v158.py --fail-over 0` harus hijau
   (whitelist proper name; judul diputuskan dulu), lalu autotest penuh
   + screenshot QC 844×390/740×360 (battle, dialog, loadout, coin,
   ritual, ending, loading shell) + uji save lama v157 dimuat di v158
   (checkpoint dengan miniboss_kills/visited116/foe name ID).
6. Komentar & nama variabel/fungsi ID dibiarkan — bukan teks pemain,
   mengutak-atiknya hanya memperbesar diff & risiko.

Catatan kejujuran audit: deteksi berbasis kamus ±1.400 kata + imbuhan
`-nya`; string ID satu kata di luar kamus bisa lolos dari hitungan
(batas bawah). Daftar `ambiguous` (63) sudah bersih dari ID; verifikasi
akhir tetap gate + main + screenshot, bukan angka script saja.
