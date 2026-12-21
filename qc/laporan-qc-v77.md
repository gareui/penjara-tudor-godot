# QC v77 — balance+bug hunt+performa+audit HP (siklus 44, penutup)

## Audit penutup siklus 36-44
- Fuzz final: choices timbang/cuci/bisik/dengar7 bertipe salah
  gugur, dokumen 999 diklamp 19, Nama Utuh tidak terbuka dari
  choices fuzz, pencapaian tak dikenal ditolak.
- Performa: memo cuaca/papan <=40, panah waspada maks 3,
  frame explore headless di bawah ambang autotest.
- Save/api/Seq.7/party/potion/eksplorasi/audio tidak diubah
  kontraknya; checkpoint v77, save lama termigrasi.

## Tes
- Autotest cek v77 + screenshot HP 844x390 qc/v77-after/
  (explore77 Sumur Bawah jejak nama utuh, title v77),
  oob/overlap audit. Export web -> docs/, push + tag v77.

## Batas jujur
- Sembilan versi siklus 36-44 belum playtest HP fisik Klein;
  verdict mata/tangan Klein tetap penentu rasa panah waspada,
  pelunasan utang, bisik sumur, dan Nama Utuh.
