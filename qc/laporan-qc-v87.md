# QC v87 — siklus 54 (visual lingkungan/karakter)

## Perubahan
- Sesudah namamu tertulis (v85), papan nama Ruang Cuci kini
  menunjukkan baris kosong kedua: garis putus-putus kapur di
  bawah nama utuh, berdenyut hijau + berlian kecil bila Sela
  menemani, redup bila sendiri. Isyarat visual tanpa teks baru.
- Jejak titik garam di lantai dari papan ke arah bak cuci,
  berdenyut halus deterministik.
- Helper _papan_baris87() jadi sumber kebenaran baris utuh
  (0/1/2) untuk versi berikutnya; save/api/Seq.7/party/
  potion/eksplorasi/audio tidak diubah kontraknya.

## Tes
- Autotest cek v87 + screenshot HP qc/v87-after/
  (explore87 papan tertulis + Sela, title v87), oob/overlap
  audit. Export, push + tag v87.

## Batas jujur
- Belum playtest HP fisik Klein; denyut baris kedua dinilai
  dari screenshot 844x390 saja.
