# QC v59 — balance + bug hunt + performa + audit HP (siklus 26)

## Perubahan
- Bug hunt save: rantai quest Pendengar kontradiktif kini
  disanitasi saat load — dengar4 tanpa ritme kain + jamur +
  abu, dengar5 tanpa dengar4, dengar6 tanpa dengar5, dan
  dengar7 tanpa dengar6 gugur berjenjang. Checkpoint asli
  selalu punya prasyaratnya (dialog mengunci urutan), jadi
  migrasi save sah tidak berubah; 8 checkpoint sintetis
  tes lama dilengkapi prasyaratnya.
- Balance: hadiah madness tahap 5-7 total -40
  (-15 Nama, -10 Lilin, -15 Lonceng) berbiaya 1 garam
  segel + 1 lilin segel + bunyi menarik Penjaga Lilin.
  Diaudit wajar: sekali seumur run, di bawah manajemen
  tidur/penenang berulang.
- Performa: _sign_alpha57 tidak lagi mengalokasi array
  Rect2 untuk tiap papan nama tiap frame.

## Tes
- Autotest PASS 1714 cek (5 baru v59: dengar7 yatim gugur,
  rantai tanpa dengar4 gugur berjenjang, rantai utuh
  dipertahankan + Telinga Tudor, audit balance/dokumen 17,
  papan tengah terbaca, migrasi v58, roundtrip v59).
  Frame explore headless ~17,7 ms (bukan FPS HP).
- Audit HP 844x390 qc/v59-after/: explore59 (Ruang Lilin,
  papan anti-HUD), menu59 (tab Buku, dokumen /17),
  title v59 — oob=0 overlap=0, dilihat visual via Xvfb.

## Batas jujur
- Belum playtest HP fisik Klein v45-v59; batas terbesar.
  Rantai Pendengar 7 tahap, lonceng kecil di HP, dan rasa
  alert penjaga menunggu verdict Klein. Satu penjara,
  ladder Seq.6, api hanya Seq.7, sprite programmatic.
