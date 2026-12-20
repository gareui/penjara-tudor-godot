# Laporan QC v20 siklus 5 — performa HP, audit layar, dialog skill, petunjuk, bug hunt, timing

## Performa HP
- Cache statis prop/obor/marker: `_draw_explore`, darkness, dan pixel-fx
  tidak lagi memindai MAP 56x34 (1904 sel) beberapa kali per frame;
  pickup/musuh di-cull sebelum sort kedalaman.
- Darkness: cincin falloff 30 -> 18, segmen arc 48 -> 36, kolam obor
  10 -> 6 lingkaran. Musuh jauh (>780px, tidak alert) tidur.
- Layar statis (title/menu/dialog/dokumen/pengaturan/ending) digambar
  30fps; eksplorasi/battle/loading/coin/ritual tetap tiap frame.
- Frame explore headless (metode sama, 90 frame): v19 26,2 ms ->
  v20 ~13,7-15,4 ms. Ini headless xvfb, bukan HP fisik.
- Preload dua tahap jujur: 34 aset inti di layar loading (3/frame),
  64 sisanya (sheet musuh lain, portrait NPC, model item, mask limb,
  sfx) menyusul 1/frame di background dan dimuat seketika bila
  dibutuhkan (dialog/battle/menu/sfx lazy). Title muncul lebih cepat;
  tidak ada aset hilang (autotest menuntaskan semua 98 job).
- Ukuran: export Web tidak lagi membawa `assets/piskel/*` (sumber
  edit tetap di repo) dan `tools/*`. PCK 3,3 MB -> 1,8 MB (-45%).
  Lisensi pixelfx (LICENSE + NOTICE .txt), fx.json, dan LDtk tetap
  di dalam PCK (diverifikasi strings). Wasm tetap 38 MB (engine).

## Audit layar 844x390 + 1280x720 + portrait terkunci
- HP kecil (sisi pendek <=430): base logis adaptif 960x540 (bukan
  1280x720) sehingga teks/tombol ~33% lebih besar fisik. 844x390 ->
  vp logis 1168x540; portrait 390x844 -> 960x540 landscape diputar
  (terkunci, tanpa gate); 1280x720 tetap 1280x720.
- Audit tombol otomatis di mode shot (semua layar: title, explore,
  battle, target, menu, dialog, petugas, settings, ritual, coin,
  profile, selabattle, sita, hint): oob=0, overlap=0 di ketiga
  ukuran. Screenshot 844x390 di `qc/shot-v20-*.png` dilihat manual.
- Perbaikan dari audit: party grid 2x2 (dulu kolom 4 menabrak
  AKSI/TAS), objective jurnal tidak terpotong (font menyusut),
  AKSI/TAS margin aman, battle bar + target dpad/SERANG/BALIK
  responsif (dulu offset tetap potong di vp 960), menu/profil
  spacing k + tab responsif, pengaturan teks tidak meluber,
  ritual syarat/langkah tidak tumpang, coin label tidak tumpang,
  font semua tombol menyusut agar label tidak potong. Teks diet:
  header target/Sela dipendekkan, pengaturan diringkas.

## Ruang sita + dialog portrait (skill)
- Dialog semua NPC kini komposisi skill: dunia tetap terlihat
  (posisi lawan bicara terbaca), bust tinta kanan atas (wajah di
  atas pilihan, bahu boleh tertutup), pilihan kanan tepat di atas
  panel narasi bawah arang keunguan, label pembicara kiri atas
  narasi, pilihan aktif hijau kelabu.
- Ruang sita nyata: sorot jendela jeruji jatuh bersudut di lantai
  menuju meja timbang, dipotong 3 bayang jeruji, bekas seretan
  peti di lantai. Hanya lapisan lantai; kontrol/tabrak/kedalaman
  tidak berubah. Dialog petugas terjadi di ruangan itu sendiri.

## Petunjuk opsional tidak menuntun
- Petunjuk kontrol sekali tampil (analog, AKSI, battle target, TAS,
  ritual) sebagai pill atas dengan tombol X; tanpa panah/tujuan.
  Pengaturan: PETUNJUK KONTROL NYALA/MATI; menyalakan lagi
  mengulang petunjuk sekali. Tersimpan di meta (save lama aman).

## Bug hunt input/party/potion
1. Modal stacking: tombol digambar terakhir (teratas) menang.
2. Ketuk badan musuh tidak lagi mengalahkan tombol di atasnya
   (SERANG/BALIK/dpad menang dari ketuk target).
3. Jari kedua tidak mencuri analog; analog tidak bocor ke
   modal/battle (reset saat battle mulai/selesai/modal).
4. Mouse-motion analog diperbaiki (cabang mati dihapus).
5. Perintah Sela roti/penenang/rantai-cooldown kosong tidak
   membuang giliran; Sela strike dijaga state/death/acted.
6. Minum potion: syarat diperiksa ulang saat minum (klik ganda /
   characteristic kurang tidak mengonsumsi apa pun).
7. Perak/peluru dari tas: bukan konsumsi, tanpa animasi/giliran.

## Timing animasi (skill)
- Idle 380/180/340/200 ms, walk siklus 720 ms (kontak F0/F3,
  phase detik gerak), attack 120/100/60/80/100/140 (kontak F3
  @280 ms), skill 880 ms, hit 360 ms, death 1020 ms frame akhir
  ditahan; dipetakan ke frame sheet yang ada. NPC/musuh idle
  memakai timing yang sama dengan offset per tokoh.

## Bukti uji
- Autotest headless: **PASS 574 cek** (32 cek v20 baru: cache,
  timing, stacking, analog dua jari, tombol-vs-badan, party,
  potion, petunjuk, audit tombol 12 layar).
- Screenshot: 14 shot 844x390 di `qc/shot-v20-*.png` + audit
  portrait 390x844 dan 1280x720 (oob/overlap 0), dilihat manual;
  bust tertutup pilihan, ritual tumpang, label party potong, dan
  header battle tumpang ditemukan dari screenshot dan diperbaiki.

## Batas jujur
- Belum diuji di HP fisik; frame time headless xvfb, bukan GPU HP.
  Wasm 38 MB tetap unduhan terbesar (engine Godot).
- Dialog bust memakai portrait tinta yang ada (bukan gambar ulang);
  proyeksi isometrik penuh tidak mengganti kamera utama — sorot
  jendela/bekas seretan diintegrasikan ke ruang sita nyata.
- Walk 6 frame memetakan tabel 8 frame skill; slip kaki <1px
  belum diukur di perangkat.
