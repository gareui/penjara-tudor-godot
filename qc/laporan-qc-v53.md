# QC v53 — balance + bug hunt + performa + audit HP (siklus 20)

## Perubahan
- Bug hunt save kontradiktif (kelas baru): sela_dead+companion,
  banner+panji dibakar, companion+sela_wraith, boss/gema flag mati
  tapi foe roster hidup — kini satu keadaan menang saat load,
  tanpa party hantu / ending panji ganda.
- Checkpoint lama (<v44/<v46) kini men-spawn Pemuja Jamur +
  Penjaga Arang seperti roster lain; Ruang Jamur/Arang tidak
  kosong dari save lama.
- Balance: damage area 0,62x -> 0,58x (area tidak bisa dihindari
  akurasi; counterplay tetap JAGA/patahkan pemicu/Telinga Tudor).
  Ekonomi garam diaudit: 3 pickup dunia + quest, cukup untuk
  tahap 5 + jeruji pembuangan + cadangan satu run.
- Performa: memo chip HUD per tanda tangan status (tidak membangun
  array tiap frame); frame explore headless ~16,9 ms (bukan FPS HP).
- Checkpoint v53; save v52 ke bawah termigrasi.

## Tes
- Autotest PASS 1641 cek (24 baru v53: 4 sanitasi kontradiksi,
  migrasi v43 + roster jamur/arang/boss, ekonomi garam, dokumen
  15 append-akhir, epilog dengar5 di 10 ending, memo chip,
  migrasi v52, roundtrip). Matriks seed/kesulitan/NG+ lama lolos.
- Audit HP 844x390 qc/v53-after/: title (label v53), explore51,
  battle51, dialog52 — oob=0 overlap=0, dilihat visual.

## Batas jujur
- Belum playtest HP fisik Klein v45-v53; rasa spesial ranged/area,
  rantai quest 5 tahap, chip telinga/hitung mundur menunggu
  verdict. Sprite programmatic, satu penjara, ladder Seq.6,
  api Seq.7, epilog dibatasi 3 baris pertama jejak.
