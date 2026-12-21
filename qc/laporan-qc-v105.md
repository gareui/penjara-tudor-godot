# QC v105 — visual karakter siklus 72

## Audit v104 (sebelum ubah)
- Screenshot explore104 kamera Ruang Cuci + contact sheet: hero & Sela satu
  template badan recolor (bahu bantalan raksasa, lengan akimbo statis, kaki
  jalan nyaris tidak bergerak, wajah kartun marah, portrait flat mata besar
  putih). Guard template sama.
- Penyebab Klein "visual masih jelek terutama karakter": template + pose kaku.

## Perubahan
- `tools/draw_v105.py`: hero/Sela/guard fungsi gambar sendiri (bukan
  parametrik bersama), grid kasar 72x96/120x160 upscale NEAREST 2x.
  Hero ramping topi lebar/syal merah kusam kecil/mantel tambalan/lentera
  berayun/pisau; Sela lebih pendek, massa rambut ungu panjang asimetris,
  gaun melebar, liontin bulan, rantai+pisau; guard lebar, kumis, epaulette,
  gelang kunci besar di pinggul, tongkat.
- Animasi frame: idle napas, jalan kaki melangkah + lengan berlawanan +
  kelim/rambut menyusul, samping stride lebar, serangan antisipasi-kontak,
  kena, mati rebah. Tanpa api (lentera fisik saja; api tetap Seq.7).
- Aktor explore hero/Sela 99x132 -> 112x150 (+14%) terbaca HP, kaki tetap
  di titik telapak.
- Portrait hero/Sela (3 ekspresi): sklera digelapkan, bidang bayang
  pipi/bahu, arsiran tinta kerah/bahu.
- Mask guard digenerate dari tag bagian; kiri/kanan anatomis (tangan kanan
  guard di kiri layar, anchor gelang kunci cocok).

## Tes
- Autotest PASS 1996 cek (termasuk ukuran sheet, 7 anchor limb guard jatuh
  di piksel mask bagiannya, diff frame jalan hero F0 vs F3, checkpoint
  v104 termigrasi + v105 roundtrip).
- Screenshot HP 844x390 `qc/v105-after/` (explore105 kamera sama persis
  explore104, battle105 target gelang kunci, dialog105, title,
  contact-karakter-v105), audit oob/overlap 0.
- Export Web, docs diperbarui, push + tag v105.

## Batas jujur
- Roster lain (boss/cultist/sipir/dll) masih template lama — menyusul
  siklus visual berikut. Portrait masih bust lama yang ditintai, bukan
  gambar ulang penuh. Belum playtest HP fisik Klein.
