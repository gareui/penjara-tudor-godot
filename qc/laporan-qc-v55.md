# QC v55 — perluasan Ruang Lilin + quest tahap 6 (siklus 22)

## Perubahan
- Ruang Lilin Bawah diukir dari batu kosong cols 51-54 rows 34-37
  timur Sumur Vertikal, pintu dari sumur, tanpa menggeser koordinat
  lama (pickup/musuh append akhir, indeks checkpoint lama aman).
  Papan nama RUANG LILIN, zona + cuaca "leleh lilin segel", tint
  tembok hangat, lantai lingkaran leleh wax, latar battle rak
  lilin siluet tepi. Level LDtk dibangun ulang (entities 116,
  decor 570) dan cocok MAP.
- Item Lilin Segel: model pixel orisinal tools/draw_v55.py
  (32x32 upscale NEAREST, palet skill). Pakai: lentera +25,
  pikiran +8, Sela pikiran +4; di battle memakan giliran seperti
  item lain. Ini api fisik gudang penjara untuk manusia biasa —
  jurus api tetap terkunci Pyromaniac Seq.7. Tidak terbuang bila
  lentera + pikiran penuh. Tab Item 14 (grid 2x7), grid battle 11
  item + KEMBALI kolom akhir.
- Penjaga Lilin (pemuja, skala 1,30) menjaga 3 bundel lilin +
  dokumen ke-16 "Catatan gudang lilin". Spesial ranged lempar
  sumbu tiap giliran ke-4; counterplay patahkan lentera lilinnya,
  JAGA, abu, Telinga Tudor.
- Quest Pendengar tahap 6 Lilin Terakhir, hanya setelah Nama
  Terakhir: beri 1 lilin segel (dikonsumsi), madness -10,
  pikiran +10, penenang, epilog; portrait waspada saat siap;
  tidak bisa dobel. Riset research/riset-v55-fnh-lotm-lilin.md.

## Tes
- Autotest PASS 1671 cek (21 baru v55: dokumen 16, ukiran peta +
  dinding timur, zona, 3 lilin, append-akhir, Penjaga Lilin
  ranged, BFS terjangkau, efek item manusia biasa + anti-buang,
  quest terkunci/selesai/tidak dobel, epilog, migrasi checkpoint
  v54 + roster Penjaga Lilin + lilin default 0, roundtrip v55;
  cek LDtk == MAP dan dokumen 15 lama diperbaiki).
- Audit HP 844x390 qc/v55-after/: lilin55, battle55 (grid item
  11 + peringatan JARAK JAUH), dialog55 (tahap 6), menu55
  (Item 14 + model lilin), title v55 — oob=0 overlap=0, dilihat
  visual via Xvfb.

## Batas jujur
- Belum playtest HP fisik Klein v45-v55; rasa Ruang Lilin,
  ekonomi lilin (3 bundel, 1 untuk quest), dan Penjaga Lilin
  menunggu verdict. Satu penjara, ladder Seq.6, api Seq.7,
  sprite programmatic.
