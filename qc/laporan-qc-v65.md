# QC v65 — balance + bug hunt + performa + audit HP (siklus 32)

## Perubahan/audit
- Ekonomi perak: sumber perak banyak (rak arsip, loot sipir/
  elite, quest garam, Bram), timbangan hanya mengambil 1
  perak sekali per run untuk madness -8/pikiran +10. Murah
  tetapi tidak bisa diulang; cabang utang tetap pilihan
  nyata bagi yang menyimpan perak untuk peluru perak bengkel.
- Bug hunt save: choices timbang/cuci bernilai ngawur kini
  gugur saat load. Sebelumnya nilai apa pun mengunci prop
  timbangan selamanya tanpa epilog. Nilai sah dipertahankan.
- Performa: lebar papan nama dunia dimemo per teks (23 papan
  diukur font tiap frame sebelumnya).

## Tes
- Autotest cek v65 + screenshot HP 844x390 qc/v65-after/
  (menu65 Buku 19 dokumen, title v65), oob/overlap audit.

## Batas jujur
- Frame headless bervariasi antar-run mesin; bukan FPS HP.
