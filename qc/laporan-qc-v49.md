# QC v49 — quest rantai tahap 4 + portrait dialog (siklus 16)

## Perubahan
- Quest Pendengar tahap 4 "Ramuan Dengar": syarat rantai tahap 1-3
  (ritme kain + jamur aman + abu ahli, dari Pendengar/dokumen),
  bawa 1 jamur + 1 abu bersamaan; keduanya dikonsumsi sekali.
- Hadiah: Telinga Tudor permanen (damage ranged/area musuh v48
  -25%, mendengar lemparan/sapuan datang), +1 penenang, +1 minyak,
  pikiran +10, baris epilog ending. Opsi+quest tampil di dialog,
  hilang setelah selesai; label opsi dipendekkan agar muat HP.
- Portrait dialog poles: bayangan jatuh bust, latar bergradasi
  tinta gelap->sepia, bingkai ganda amber + berlian sudut, chip
  ekspresi NETRAL/WASPADA/LELAH, aksen amber + berlian panel
  narasi. Pendengar tampil WASPADA saat tahap 4 siap dibuat.
- Checkpoint v49; save v48 ke bawah termigrasi (choices lama aman).

## Tes
- Autotest PASS 1591 cek (9 cek baru v49: konsumsi+hadiah, tidak
  dobel, terkunci sebelum rantai lengkap/kedua item, opsi dialog
  tampil/hilang, portrait waspada tahap 4, damage ranged berkurang
  seed sama, checkpoint v49 + migrasi v48).
- Screenshot 844x390 qc/v49-after/: dialog49 (dilihat visual: chip
  WASPADA, bingkai bust, opsi Ramuan Dengar utuh, quest terbaca),
  dialog46, title — audit oob=0 overlap=0.

## Batas jujur
- Belum playtest HP fisik Klein v45-v49. Tahap 4 butuh ritme kain
  (rantai Pendengar), belajar jamur/abu via dokumen saja tidak
  membuka tahap 4 tanpa kain. Sprite programmatic, Seq.6.
