# QC v56 — balance + bug hunt + performa + audit HP (siklus 23)

## Perubahan
- Balance: ekonomi lilin diaudit — 3 bundel dunia, 1 dikonsumsi
  quest Lilin Terakhir, sisa 2 (lentera +50, pikiran +16 total),
  di bawah minyak penuh + penenang, jadi pilihan nyata bukan
  pengganti. Damage Penjaga Lilin terverifikasi wajar (7-12).
  Pakai lilin di battle memakan giliran seperti item lain.
- Bug hunt teks basi: pencapaian dokumen "Baca 13 dokumen" (sudah
  16) menjadi "Baca semua dokumen Tudor"; "tidur tersisa N/3"
  menjadi tanpa penyebut karena maks tidur beda per kesulitan
  (SANTAI 4, TUDOR 3, HANGUS 2, + Bram).
- Bug hunt epilog: dulu hanya 3 baris pertama jejak pilihan,
  sehingga epilog quest tahap akhir (Nama/Lilin Terakhir) bisa
  tertutup pilihan awal. Kini maks 4 baris: 2 awal + 2 akhir.
- Bug hunt save: fuzz lilin -5 -> 0, lilin 999 -> 99, choices
  dengar6 angka ditolak, docs 99 diklamp 16; Penjaga Lilin yang
  sudah mati di checkpoint tidak respawn dari roster lama.
- Performa: daftar tile rantai langit-langit di-cache per rect
  kamera terlihat (hash tile tidak dihitung ulang tiap frame
  selama kamera di rect yang sama).

## Tes
- Autotest PASS 1689 cek (18 baru v56: ekonomi lilin, damage
  Penjaga Lilin, teks pencapaian, epilog tahap akhir terbaca,
  fuzz save 4 kasus, anti-respawn, cache rantai stabil/berubah,
  migrasi checkpoint v55, roundtrip v56). Frame explore
  headless ~19,2 ms (bukan FPS HP).
- Audit HP 844x390 qc/v56-after/: explore56 (Ruang Lilin +
  model lilin + jejak), battle56 (target lentera lilin 15/15 +
  peringatan JARAK JAUH), menu56 (tab Buku pencapaian), title
  v56 — oob=0 overlap=0, dilihat visual via Xvfb.

## Batas jujur
- Belum playtest HP fisik Klein v45-v56; ini batas terbesar.
  Rasa rantai/jejak, chip battle, Ruang Lilin, ekonomi lilin,
  dan quest tahap 6 menunggu verdict Klein. Satu penjara,
  ladder Seq.6, api Seq.7, sprite programmatic per pose.
