# QC v54 — visual/animasi/UI/ikon/props (siklus 21)

## Perubahan
- Lingkungan/props: rantai langit-langit berayun halus, deterministik
  per tile (hash, bukan acak per frame), hanya tile terlihat; di zona
  basah (Sumur Bawah/Vertikal, Lubang Pembuangan, Ruang Jamur,
  Ruang Isolasi) ujung rantai menetes dan beripple di lantai.
  Digambar sebelum kegelapan: lentera tetap menentukan terbaca.
- Animasi: jejak langkah basah bergantian kiri/kanan pada frame
  kontak jalan (F0/F3), memudar habis 2,5 detik, cap 24. Visual
  saja — tidak disimpan di checkpoint, save/api tidak berubah.
- Ikon rantai baru (mata rantai saling kait) terdaftar di
  ICON_KINDS, dipakai tombol rantai latih (bukan rantai Sela).
- UI HP: chip hitung mundur/peringatan spesial battle diklamp aman
  tepi layar; ikon telinga Telinga Tudor kini di dalam chip (dulu
  di luar panel, terpotong tepi). Chip ekspresi dialog pindah dari
  atas wajah ke bahu portrait. Label "penanda" objective bermargin.
- Prefix screenshot fNN_ generik (844x390 + teks kecil) menggantikan
  daftar prefix manual per versi.

## Tes
- Autotest PASS 1650 cek (7 baru v54: ikon rantai, klamp chip kiri/
  kanan, alpha jejak memudar, rantai deterministik + sebaran wajar,
  cap jejak 24, migrasi checkpoint v53, roundtrip v54).
- Audit HP 844x390 qc/v54-after/: explore54 (rantai + jejak +
  Sumur Bawah), battle54 (chip spesial + telinga utuh), dialog54
  (chip WASPADA di bahu, wajah bersih), title (label v54) —
  oob=0 overlap=0, dilihat visual. Screenshot via Xvfb (headless
  murni tidak punya tekstur viewport).

## Batas jujur
- Belum playtest HP fisik Klein v45-v54. Rantai/jejak adalah lapisan
  visual kode, bukan sprite sheet baru; rasa ayunan rantai dan
  kejelasan jejak di HP nyata menunggu verdict Klein. Sprite
  programmatic, satu penjara, ladder Seq.6, api Seq.7.
