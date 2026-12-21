# QC v45 — poles visual+animasi+UI (siklus 12)

## Yang berubah
- Label dunia memudar menurut jarak (`_label_fade`): konsumabel penuh
  <190px, hilang >350px; NPC/bukti/kasur/panji penuh <300px, hilang
  >460px. Model tetap terlihat; tengah layar lebih bersih. Nameplate
  musuh jauh dan papan ruangan ikut meredup.
- Pickup terdekat: ring amber berdenyut + busur berputar + berlian
  melayang di atasnya — sasaran tombol AMBIL terbaca tanpa teks baru.
- Panel party ringkas: rantai Sela sebaris bar lapar/pikiran (bukan
  baris sendiri), tombol KENDALIKAN/perintah naik, ruang kanan lega.
- Pill zona fade masuk/keluar 0,45 dtk, tidak lagi muncul/hilang kasar
  menumpuk papan ruangan.
- Portrait battle: bust diperkecil + garis pemisah, label nama tidak
  lagi tertutup gambar (sebelumnya "Pemuja Jamur" separuh tertutup).
- Animasi battle: angka damage pop membesar-menyusut, naik melengkung,
  berbayangan; vignette darah tepi layar berdenyut saat HP <35% dan
  kilat saat baru kena.
- Chip ikon: bayangan bawah + berlian kilau berputar lambat; bayangan
  kontak aktor halo lembut + pantulan lentera di tepi.
- Checkpoint v45; save v44 ke bawah termigrasi (item/party/potion/
  Seq.7/eksplorasi/audio tidak berubah).

## Tes
- Autotest PASS 1512 cek (termasuk label fade konsumabel vs penting,
  damage float, checkpoint v45 roundtrip; matriks v27 tetap jalan).
- Screenshot HP 844x390 qc/v45-after/: explore45, battle45, title,
  menu44, dialog44, skilltree38 — audit semua oob=0 overlap=0,
  dilihat visual: ring pickup terlihat, panel party ringkas, label
  portrait utuh, vignette merah halus tidak menutup badan.

## Batas jujur
- Belum playtest HP fisik Klein; rasa fade label menunggu verdict.
  Sprite/model programmatic. Satu penjara, ladder Seq.6.
