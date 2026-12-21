# QC v116 — Boss + Quest + Map arc utuh

Tanggal: 21 Des 2026. Persetujuan eksplisit Klein: edit/uji/ekspor/commit/
tag/push/deploy repo penjara-tudor-godot terflag siklus berikutnya mandat
sampai 22:00 WIB; fitur dilengkapi tuntas, bukan asal tambah.
Basis: audit v115 (boss 1 transisi fase tanpa nama/pemicu berganti, quest
samping tidak terbaca di jurnal, peta gambar sendiri tanpa ingatan zona/
landmark, arena boss/altar tanpa zona/papan).

## Yang berubah

- **Boss Kepala Penjara 3 fase**: I Tatapan topeng (pemicu topeng),
  II Tangan gerbang (HP <65% atau topeng hancur; telegraf+area dipicu
  tangan kanan, damage +20%), III Coretan nama (HP <32%; telegraf+area
  dipicu tangan kiri pencoret, damage +18%). Transisi sekali per fase
  dari serangan hero, tusukan Sela, bleed, maupun hasutan; nama fase
  terbaca di nameplate battle + pill telegraf + jurnal. Bagian khusus
  berefek nyata: topeng hancur akurasi boss -12%, tangan kanan hancur
  area fase II berhenti, tangan kiri hancur coretan fase III berhenti.
  Memo spesial kini per fase (tidak basi antar-fase).
- **Counter per keadaan pemain**: awal battle + transisi fase + jurnal
  menyebut counter manusia (jebakan/garam/abu, tanpa istilah jalur —
  karakter belum tahu), Hunter (api belum terbuka), Provoker,
  Pyromaniac Seq.7 (api deterensi), Conspirer, Reader (Baca Jejak/
  Bukti Kuat/Nama Utuh, tanpa api), Seer (Ramalan/Kertas Pengganti/
  Tukar Tempat, tanpa api), dan Sela (RANTAI ikat pemicu / JAGA HERO).
  Reward boss terhubung loadout/crafting: kunci gerbang + characteristic
  + 2 besi + 1 perak + 1 minyak. Elite/miniboss (Sipir Sumur, Penakar,
  Sipir Isolasi) kini pola telegraf kedua bergantian + counter miniboss
  di pesan awal battle.
- **Quest jurnal terpadu**: tab Bukti menambah baris Quest samping
  (Garam tahap+hadiah, Pendengar, Nama papan/timbangan) dan Kepala
  Penjara (fase + counter ringkas + hadiah), tanpa marker berlebihan.
  Cabang baru: quest Garam bisa ditolak (tahap 5) dan diterima lagi
  kapan pun — gagal/cabang tanpa softlock, tercatat di jurnal.
- **Map ingatan**: zona yang benar-benar dikunjungi dan landmark yang
  benar-benar ditemui (Bengkel/Racik/Asah/Altar/Boss/Gerbang) terbaca
  di strip bawah peta gambar sendiri (bukan denah, bukan marker tujuan),
  plus arah jalan pintas kanal (masuk Cuci/Pembuangan, keluar pintu air
  timur), pembuangan, atau retak altar sesuai yang sudah ditemukan.
  Zona + papan pintu baru Altar Timur dan Gerbang Timur (arena boss),
  cuaca bara altar/angin gerbang; lentera gradien nyaman dipertahankan.
- **Pencapaian**: Fase Terakhir (paksa boss fase III) + Peta Ingatan
  (8 zona terkunjungi), 37 total.
- **Checkpoint v116**: visited/landmark/boss_seen/fase/quest tersimpan;
  save v115 termigrasi utuh; fuzz zona/landmark ngawur, boss_phase 99,
  quest 99 disanitasi/diklamp. Manusia→evidence, skill kosong, bust
  party menu terpisah dipertahankan.

## Verifikasi

- Autotest penuh headless: **2405 PASS** (v115: 2382), frame explore
  ~21 ms. Baru: fase I/II/III pemicu telegraf+spesial, transisi tidak
  dobel, counter manusia/Hunter/Pyromaniac/Reader/Seer+Sela (api
  terkunci sebelum Seq.7, Reader/Seer tanpa api), quest tolak→terima
  lagi, zona altar/gerbang, ingatan peta dedup, boss/gerbang/altar
  terjangkau BFS, playthrough boss tumbang manusia + Red Priest/
  Reader/Seer Seq.7 + Sela bergear (kunci+reward crafting, hero hidup),
  checkpoint v116 roundtrip, migrasi v115, fuzz ingatan/fase/quest.
- Screenshot 844×390 di `qc/v116-after/` (audit oob=0 overlap=0):
  `shot-f116_boss116.png` (fase III Detective, telegraf coretan nama,
  nameplate fase, zona Gerbang Timur), `shot-f116_jurnal116.png`
  (jurnal Bukti quest samping + boss), `shot-f116_peta116.png` (peta
  gambar sendiri + strip ingatan 10 zona/landmark + jalan pintas kanal),
  `shot-f116_battle116.png` (fase II Pyromaniac, telegraf tangan
  gerbang). Poles dari screenshot: teks quest/boss jurnal dipendekkan
  agar tidak terpotong tepi kanan HP.

## Batas jujur

- Fase boss memakai sprite/topeng yang ada; tidak ada sheet fase baru,
  pembeda fase dari nameplate/telegraf/pesan dan topeng hancur.
- Ingatan peta berupa daftar zona/landmark, bukan denah — sesuai kunci
  peta gambar pemain; arah jalan pintas teks, bukan panah tujuan.
- Belum playtest HP fisik Klein — rasa fase III, kejelasan jurnal
  quest, dan balance boss manusia menunggu verdictnya.
