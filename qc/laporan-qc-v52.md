# QC v52 — perluasan quest/dokumen + riset (siklus 19)

## Perubahan
- Quest rantai Pendengar tahap 5 "Nama Terakhir": setelah Telinga
  Tudor (tahap 4), bawa 1 garam segel — dikonsumsi (pilihan nyata
  vs jeruji Lubang Pembuangan). Hadiah: madness -15, pikiran +12,
  penenang +1, pikiran terkuras 20% lebih lambat permanen
  (`_mind_rate52`, terang+gelap), baris epilog. Sekali saja,
  tersimpan di choices (save lama aman).
- Dokumen ke-15 "Nama yang tidak dicoret" (ikon telinga) di Sel
  Dengar, pickup append-akhir agar indeks checkpoint lama aman;
  mengajarkan syarat tahap 5 di dunia, bukan tutorial UI.
- Portrait Pendengar waspada saat tahap 5 siap (garam di tas).
- Riset FnH/LOTM: research/riset-v52-fnh-lotm-nama.md (4 sumber,
  arah saja, semua teks/aset orisinal; api tetap Seq.7).
- Checkpoint v52; save v51 ke bawah termigrasi.

## Tes
- Autotest PASS 1617 cek (10 baru v52: dokumen 15, tahap 5
  terkunci sebelum tahap 4, konsumsi+hadiah persis, tidak dobel,
  rasio kuras pikiran 0,80, opsi hilang, fuzz dengar5, migrasi
  v51, roundtrip). BFS pickup/ending lama tetap lolos.
- Audit HP 844x390 qc/v52-after/: dialog52, explore51 —
  oob=0 overlap=0, dilihat visual.

## Batas jujur
- Belum playtest HP fisik Klein v45-v52; rasa rantai quest 5 tahap
  dan harga garam menunggu verdict. Satu penjara, ladder Seq.6.
