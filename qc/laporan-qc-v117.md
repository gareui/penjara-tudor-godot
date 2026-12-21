# QC v117 — Visual karakter/environment + onboarding tuntas

Tanggal: 21 Des 2026. Persetujuan eksplisit Klein: edit/uji/ekspor/commit/
tag/push/deploy repo penjara-tudor-godot terflag siklus berikutnya mandat
sampai 22:00 WIB; fitur dilengkapi tuntas, visual terutama karakter.
Basis audit screenshot v114–v116 (`qc/v117-before/`): badan slab datar satu
nilai, jubah/mantel tanpa lipatan, wajah kecil tenggelam, teks Loadout
terpotong di 844px ("Sumbu Api Pyroman…", deskripsi menimpa GANTI),
onboarding hanya analog/aksi/battle/tas/ritual tanpa bukti/limb/menu.

## Yang berubah

- **Karakter** (`tools/draw_v117.py`, sumber selalu original v116 git
  6bd1ef6 agar rerun tidak dobel): 38 sheet explore/battle semua tokoh
  (hero, Sela, guard + elite, cultist + elite, sipir/sumur/isolasi, dog +
  elite, wraith, Sela wraith, boss, NPC) diberi volume 3 nilai baked —
  gradien silinder puncak terang sisi lentera kiri, bayang tepi kanan/bawah,
  rim amber tipis, lipatan kain berpasangan gelap-terang di bidang datar
  jubah/mantel, wajah kulit diterangkan, posterisasi kelipatan 6 agar
  chunky. **Alpha dipertahankan persis** (assert per berkas) sehingga mask
  limb battle, pivot, dan animasi frame-by-frame walk/battle/hurt/death
  tetap selaras. Siluet hitam roster di `qc/v117-after/roster-siluet.png`,
  sebelum/sesudah `roster-sebelum.png` vs `roster-sesudah.png`.
- **Portrait bust** 62 berkas (semua tokoh + waspada/lelah): volume sama +
  arsiran tinta diagonal di bayangan, pusat wajah bersih — konsisten
  menu/dialog, bust party tetap.
- **Pathway Seq.9–6**: identitas Reader (kacamata/buku rantai, Polymath
  kerah halaman) dan Seer (topi robek/koin rantai, Faceless topeng separuh)
  diberi bayang kontak agar duduk di badan, bukan tempelan melayang;
  Red Priest tanpa api sebelum Pyromaniac Seq.7 tetap.
- **Environment/props**: lantai/tembok kontras + retak jarang + lumut kaki
  dinding + aus terang deterministik; 12 props (altar, tong, kasur, tulang,
  rantai, peti, jendela jeruji, lemari/meja sita, rak, sumur, obor) volume
  3 nilai sama — satu bahasa batu lembap/jelaga/linen. Ambang pintu: jejak
  aus + garis cahaya tumpah arah masuk-keluar. Lentera gradien anti-pusing
  v111 dipertahankan, tengah layar bersih.
- **Onboarding tuntas diegetik** registry `HINTS117` 12 petunjuk konteks
  nyata, masing-masing sekali saja: analog, aksi, bukti pertama (jurnal),
  battle, limb (tangan/kaki/kepala), Sela party, tas, Loadout, Skill,
  Rakit, ritual, lentera menipis. Pill hint ada tombol **LEWATI** (lewati
  semua) + X tutup satu; Pengaturan PETUNJUK mati→nyala mengulang sekali.
  Skill belum dipelajari tetap kosong, manusia→evidence tetap.
- **Aksesibilitas/teks**: deskripsi Loadout dipendekkan (audit truncasi
  v115), label gear panjang dipendekkan di tampilan, pill hint font
  fit-to-width, kontras CREAM_DIM naik. Audit geometri tombol
  844×390 **dan** 740×360 untuk explore/battle/loadout/skill/rakit/dialog.
- **Checkpoint v117**: save v116 termigrasi; fuzz `hints_seen` (id ngawur/
  tipe salah/dobel) disanitasi di `_load_meta`.

## Verifikasi

- Autotest penuh headless: **2430 PASS** (v116: 2405), frame explore
  ~17 ms headless. Baru: registry 12, hint sekali/tidak spam, LEWATI semua,
  ulang dari Pengaturan, playthrough awal manusia bukti→tab
  Loadout/Skill/Rakit→battle limb, skill kosong, checkpoint v117 +
  migrasi v116 + fuzz hints_seen, audit geometri 844+740 enam layar. Satu run sempat gagal 2 cek playthrough v110 (RNG), rerun PASS penuh.
- Screenshot 844×390 `qc/v117-after/`: explore117 (tutorial analog manusia
  baru), battle117 (limb guard + hint sasaran), loadout117 (teks utuh,
  bust party), skill117, rakit117, dialog117 (portrait Sela), roster
  sebelum/sesudah/siluet. Sebelum: `qc/v117-before/`.

- PCK web 3,97 MB (v116: 3,14 MB) sesudah kuantisasi palet 256 di
  `draw_v117.py`; tanpa kuantisasi sempat 5,68 MB.

## Batas jujur

- Shading baked di atas sheet v105/v108 — siluet/pose/animasi dasar sama,
  bukan redraw pose baru; identitas pathway masih digambar kode di atas
  sprite (kini berbayang kontak), belum sheet khusus per pathway.
- Belum playtest HP fisik Klein — rasa volume karakter, kejelasan
  onboarding, dan keterbacaan 740×360 menunggu verdictnya.
