# QC v115 — Loadout + Crafting + Party utuh

Tanggal: 21 Des 2026. Persetujuan eksplisit Klein: edit/uji/ekspor/commit/
tag/push/deploy repo penjara-tudor-godot terflag siklus berikutnya mandat
sampai 22:00 WIB; fitur dilengkapi tuntas, bukan asal tambah.
Basis: audit v114 (hero pisau+armor, Sela tanpa equip, gear jalur hanya
Seq.6 Jubah Arsip/Topeng Wajah Lain).

## Yang berubah

- **Inventori gear bersama hero+Sela**: registry `GEAR115`
  (slot/pemakai/pathway/Sequence/damage/armor/ikon/model). Sela kini
  equip senjata+armor sendiri dari tas bersama, tukar/lepas di Loadout,
  satu gear satu pemakai (pemakai salah/dobel ditolak logika), bust
  party + plat nama tetap, ikon gear terpasang di bust, cincin animasi
  equip/craft, suara ui_confirm/hit_metal yang ada (tanpa static).
- **Loadout perbandingan stat**: baris Pisau (DMG total), gear senjata
  hero (DMG +N, total), armor hero (luka -N%, ketuk ganti armor milik),
  senjata Sela, armor Sela, tas bersama + resep diingat, artefak, kunci.
  Tutorial diegetik di baris kosong ("rakit Rantai Berduri di Bengkel",
  "Selendang Garam di Meja Racik").
- **Crafting lengkap 3 halaman** (Dasar / Party hero+Sela / Jalur
  Seq.9-6): resep lama + Rantai Berduri Sela (tusukan/rantai +3),
  Selendang Garam Sela (luka Sela -20%), Sarung Tangan Besi hero (+2),
  dan gear bertahap tiap pathway — Seq.9 senjata, Seq.8 armor,
  Seq.7 senjata, Seq.6 armor: Red Priest Pisau Buru/Mantel Provoker/
  Sumbu Api (api hanya Seq.7)/Jubah Bara (-24%); Reader Pena Besi/
  Rompi Arsip/Kaca Detective/Jubah Arsip; Seer Koin Rantai/Topi Clown/
  Kartu Besi/Topeng Wajah Lain. Stasiun fisik jelas: senjata di Bengkel
  Besi, armor kain/garam di Meja Racik (gear Seq.6 lama tetap seperti
  v114). Tiap baris menampilkan hasil/efek, bahan dimiliki/dibutuhkan,
  dan asal bahan (pickup/elite/penjaga/pemuja/gudang/sipir/tong).
  Lintas pathway/Sequence ditolak di `_can_craft`/`_gear_legal115`,
  bukan hanya UI. Resep yang pernah dirakit tersimpan di meta.
- **Efek nyata**: damage hero +gear, armor hero sampai -24%, tusukan
  dan rantai Sela +3, luka Sela -20% di semua jalur damage battle
  (termasuk area). Explore: gear terlihat di bust menu + plat nama.
- **Ekonomi bahan anti-grind**: penjaga menjatuhkan besi, pemuja kain
  (deterministik, terhubung quest/map), elite besi+perak, miniboss
  perak/kain/garam, pickup besi/kain/garam/perak/minyak tetap. Satu
  jalur penuh + party Sela butuh besi ≤8, kain ≤9 — terjangkau run
  wajar tanpa farm; diaudit autotest.
- **Checkpoint v115**: gear/equip party tersimpan; save v114 termigrasi
  utuh; fuzz gear tak dikenal/lintas jalur/di atas Sequence/slot salah
  disanitasi. Manusia→evidence, skill kosong, lentera gradien nyaman,
  menu Loadout/Skill/Rakit terpisah dipertahankan.

## Verifikasi

- Autotest penuh headless: **2382 PASS** (v114: 2348), frame explore
  ~22 ms. Baru: rakit+pasang Rantai Berduri/Selendang/Sarung Besi,
  damage hero naik nyata, Sela lepas/pasang, pemakai salah ditolak,
  manusia ditolak gear jalur, tiga pathway Seq.9→8→7→6 rakit semua
  tahap + Seq.7 ditolak di Seq.9 + lintas pathway ditolak, playthrough
  craft→equip hero+Sela→battle tusukan Sela bergear ≥8,5, ekonomi
  bahan, checkpoint v115 roundtrip, migrasi v114, fuzz equip.
- Screenshot 844×390 di `qc/v115-after/` (audit oob=0 overlap=0):
  `shot-f115_loadout115.png` (Pyromaniac + Sumbu Api + gear Sela +
  bust/plat nama), `shot-f115_rakit115.png` (halaman Jalur Reader
  Seq.9-6, bahan+asal, RAKIT/terkunci Seq.6),
  `shot-f115_battle115.png` (Magician Kartu Besi + Sela bergear,
  tanpa api). Poles dari screenshot: deskripsi bahan dipendekkan,
  label HALAMAN→GANTI, teks baris tidak lagi menimpa tombol kanan.

## Batas jujur

- Ikon/model gear memakai keluarga item yang ada (besi/kain/garam/
  perak/pisau), bukan sheet item baru per gear.
- Gear Seq.6 lama (Jubah Arsip/Topeng) tetap bisa dirakit tanpa
  stasiun seperti v114; gear baru Seq.9-7 + party wajib stasiun.
- Belum playtest HP fisik Klein — rasa perbandingan stat, kejelasan
  halaman resep, dan balance gear menunggu verdictnya.
