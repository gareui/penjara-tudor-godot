# QC v68 — balance + bug hunt + performa + audit HP (siklus 35, penutup)

## Perubahan/audit
- Skala Sipir Cuci 1,35 diaudit di antara Penjaga Arang
  1,22 (penjaga sumber daya) dan Sipir Isolasi 1,55
  (penjaga ending pembuangan): bak berisiko, bukan tembok.
- Bug hunt: Sipir Cuci yang mati di checkpoint tidak
  respawn dari roster lama; fuzz final choices timbang/
  cuci bertipe salah gugur, dokumen 999 diklamp 19,
  pencapaian tak dikenal ditolak.
- Performa: memo cuaca zona + lebar papan nama terbatas
  (<=40 entri, kunci dari daftar zona/papan tetap).

## Tes
- Autotest cek v68 + screenshot HP 844x390 qc/v68-after/
  (explore68 Ruang Cuci + Sipir Cuci, title v68),
  oob/overlap audit. Export web -> docs/, push + tag v68.

## Batas jujur
- Sembilan versi siklus 27-35 belum playtest HP fisik
  Klein; verdict mata/tangan Klein tetap penentu rasa
  rim, bak, timbangan, dan Sipir Cuci.
