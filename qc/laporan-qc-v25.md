# QC Penjara Tudor v25 (siklus 10)

## Sheet elite khusus
- 3 elite labirin kini kind sendiri (`guard_elite`, `dog_elite`,
  `cultist_elite`) dengan explore/battle sheet, portrait, dan mask
  limb KHUSUS (`tools/draw_v25.py`, proyek Piskel di
  `assets/piskel/*_elite_*.piskel`); tint oranye v24 dihapus.
- Penjaga Elite: tegak disiplin, pauldron besi, crest merah helm,
  gelang kunci besar (anggota khusus), selempang merah, segel amber.
- Anjing Elite: plat armor punggung bergerigi, kalung duri besi,
  pelat rahang bawah besi (anggota khusus rahang), ujung ekor amber.
- Pemuja Elite: jangkung-kurus, tudung runcing tinggi, emblem
  matahari tulang, lentera lilin sangkar (anggota khusus).
- Dimensi/pivot sama roster (explore 72x96 / anjing 96x72, battle
  120x160 / 160x120, portrait 288x360); telegraf dua pola elite
  memakai anggota khusus masing-masing. Checkpoint lama berkind
  dasar termigrasi per nama ke kind elite.
- Keseimbangan: skala Anjing Elite 0,95 -> 0,88 dan Pemuja Elite
  1,50 -> 1,42 (pola elite + kecepatan/mind-drain terlalu keras);
  Penjaga Elite tetap 1,35.

## Stasiun crafting fisik
- **Bengkel Besi** (Gudang Timur): jebakan besi dan peluru perak
  (resep baru 1 perak + 1 besi = 4 peluru) hanya bisa dirakit di
  sana; peluru biasa hasil 3 di bengkel (2 di menu biasa).
- **Meja Racik** (Ruang Doa Bawah): penenang hasil 3 (2 di biasa).
- **Batu Asah** (Ruang Sita): asah Pisau Sita (juga bisa di bengkel).
- Konteks stasiun gugur saat menu ditutup, berjalan menjauh
  (>170px), atau battle mulai; tidak disimpan di checkpoint.
- Props stasiun digambar fisik (landasan+palu+tungku, meja
  lumpang+botol, batu asah berputar+percik) + label terbaca.
- Pencapaian "Bengkel Penjara" (total 18 pencapaian).

## Quest samping Pengikis Garam
- NPC baru di labirin selatan (portrait khusus + karung garam),
  quest bebas 3 tahap, tidak menuntun bukti utama: beri 1 daun
  pahit -> hadiah 1 besi; beri 2 besi -> jebakan besi jadi;
  tumbangkan 1 elite labirin -> 2 perak + 1 minyak. Hadiah sekali
  per tahap, anti klaim ganda, pencapaian "Garam Terakhir".
- Elite yang sudah mati di checkpoint lama (sebelum penghitung
  ada) tetap dihitung — quest tidak softlock.

## Cuaca + suara per zona
- Cuaca bawah tanah per zona: debu cahaya jendela (sita/arsip),
  debu gudang, angin jeruji, bara lilin doa, tetes air sumur,
  kabut lumut (labirin), kabut panji (tanpa denah), debu koridor.
- Partikel deterministik (tetes jatuh, debu melayang, kabut
  bergeser, bara naik, angin mendatar) di eksplorasi dan latar
  battle; label cuaca di pill zona.
- SFX zona teredam berkala hanya di eksplorasi (tetes sumur,
  derit pintu gudang, dering rantai jeruji/labirin).

## Bug hunt crafting/elite/acting
- Craft di tengah battle ditolak; craft yang menembus cap tas 99
  ditolak tanpa membuang bahan.
- Acting saat digestion penuh tidak lagi meracuni streak kunci
  berikutnya; acting negatif ditolak; craft memberi acting Hunter
  dengan anti-grind pengulangan yang sama.
- Checkpoint v25 menyimpan quest garam + hitungan elite;
  checkpoint v24 termigrasi (kind elite + quest tidak softlock).

## Bukti run
- `AUTOTEST PASS 903 cek` (v24: 837), frame explore rata-rata
  ~8,5 ms headless. Termasuk cek v25: aset elite lengkap 3 kind,
  telegraf dua pola + anggota ada, damage elite seimbang, stasiun
  terjangkau BFS, gate/bonus/cap/battle crafting, konteks stasiun
  gugur, quest garam 3 tahap anti klaim ganda, cuaca/suara semua
  zona, acting penuh/negatif/anti-grind craft, checkpoint v25 +
  migrasi elite lama, audit tombol 10 layar v25 teks besar.
- Perbaikan saat menyelesaikan v25 yang terputus: parse error
  inferensi Variant `out_item` di `_can_craft` (script gagal
  dimuat), cek mask diperbarui 9 -> 12 kind, aset elite diimpor
  editor, overlap msg menu Senjata 10 baris (ruang msg disisakan)
  dan font judul/deskripsi baris menu diskala dari tinggi baris
  agar 844x390 tidak tumpang tindih.
- Screenshot 1280x720 `qc/shot-v25-{elite25,dogelite25,
  cultelite25,eliteexplore25,bengkel25,racik25,asah25,garam25,
  cuaca25,craftstation25}.png` + craftstation25 844x390, audit
  tombol oob=0 overlap=0 semua. Contact sheet elite:
  `qc/contact-elite-v25-2x.png`, manifest `qc/manifest-v25.json`.
- Export Web PCK 2.385.832 byte (v24 2.172.148); verifikasi
  terkuat: autotest dari PCK hasil export (`--main-pack
  build/web/index.pck -- --autotest`) = `AUTOTEST PASS 903 cek`,
  lalu PCK+HTML disalin ke `docs/` untuk GitHub Pages.

## Batas jujur
- Stasiun/props/NPC garam digambar vektor prosedural di eksplorasi
  (bukan sheet pixel baru); NPC garam memakai sheet tahanan dengan
  tint + karung garam, portrait-nya khusus. Cuaca adalah partikel
  layar deterministik, bukan simulasi; SFX zona memakai bunyi lama
  yang teredam. Belum diuji di HP fisik Klein.
