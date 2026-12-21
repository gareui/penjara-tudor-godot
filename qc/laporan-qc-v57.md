# QC v57 — visual/animasi/UI/ikon/props (siklus 24)

## Perubahan
- Papan nama dunia: hilang saat rect-nya beririsan HUD atas
  (objective tengah, panel status kiri, panel party kanan).
  Di screenshot v56 papan "RUANG LILIN" setengah tertutup pill
  objective; kini bersih, papan jauh tetap meredup (v45).
- Label zona battle: pill dinding kiri di bawah chip
  peringatan/hitung mundur, nama zona saja (diet teks; cuaca
  tetap terbaca dari ikon + partikel zona). Dulu teks zona
  tertutup chip JARAK JAUH.
- Ikon lonceng baru satu keluarga (kubah, bibir amber,
  pemukul) + lonceng kecil di ujung sebagian rantai
  langit-langit, ikut ayunan rantai.
- Ayunan lentera hero: titik lentera + kolam cahaya bergeser
  halus, lebih besar saat berjalan, terbatas (uji <=7px).
- Chip status HUD (berdarah/infeksi/bisikan/Telinga Tudor)
  kini di atas pill latar agar terbaca di lantai terang.

## Tes
- Autotest PASS 1695 cek (10 baru v57: papan tertutup HUD
  hilang x2, papan tengah terbaca, ikon lonceng terdaftar,
  rect label zona bebas chip, ayunan terbatas, migrasi
  checkpoint v56, roundtrip v57). Frame explore headless
  ~17,5 ms (bukan FPS HP).
- Audit HP 844x390 qc/v57-after/: explore57 (papan tertutup
  HUD hilang, chip berdarah ber-pill, TIMBANG BAWAH terbaca),
  battle57 (pill RUANG LILIN BAWAH utuh di bawah chip),
  title v57 — oob=0 overlap=0, dilihat visual via Xvfb.
  Iterasi: pill zona sempat di garis lantai tertutup hero,
  dipindah; teks zona+cuaca terpotong, dipersingkat.

## Batas jujur
- Belum playtest HP fisik Klein v45-v57; batas terbesar.
  Sprite programmatic per pose, satu penjara, ladder Seq.6,
  api hanya Seq.7. Lonceng rantai kecil di HP — verdict Klein.
