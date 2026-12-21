# QC v58 — perluasan + riset (siklus 25)

## Perubahan
- Quest Pendengar tahap 7 Lonceng Terakhir: prop lonceng
  dinding di Ruang Lilin Bawah (append akhir, indeks
  checkpoint lama aman). Sesudah Lilin Terakhir (tahap 6),
  bunyikan sekali: madness -15, pikiran +15, Sela pikiran
  +10, epilog. Bunyi fisik manusia biasa, bukan api Seq.7.
- Konsekuensi bunyi (FnH): Penjaga Lilin yang masih hidup
  mendengar dan waspada (alert) — bunyikan sesudah ia
  tumbang atau siap lari. Terlalu awal (sebelum tahap 6):
  madness +6 + penjaga waspada, sekali per tidur, quest
  tidak selesai dan tidak terkunci.
- Dokumen ke-17 "Catatan lonceng lilin" di Ruang Lilin
  mengajarkan aturan di dunia. Dialog Pendengar menyebut
  quest tahap 7; portrait waspada selama belum berbunyi.
- Riset: research/riset-v58-fnh-lotm-lonceng.md (FnH
  mind/deteksi, LOTM api Seq.7; teks/aset orisinal).

## Tes
- Autotest PASS 1709 cek (14 baru v58: dokumen 17, prop+
  pickup ada, lonceng terjangkau, terlalu awal madness/
  alert/tidak dobel, tahap 7 hadiah/tidak dobel, epilog,
  migrasi v57, fuzz dengar7, roundtrip v58; ekspektasi
  lama props 9 + dokumen append-akhir diperbarui).
  Frame explore headless ~17,9 ms (bukan FPS HP).
- Audit HP 844x390 qc/v58-after/: explore58 (lonceng +
  chip ikon di Ruang Lilin), dialog58 (quest tahap 7 +
  portrait WASPADA), title v58 — oob=0 overlap=0,
  dilihat visual via Xvfb.

## Batas jujur
- Belum playtest HP fisik Klein v45-v58. Rantai Pendengar
  kini 7 tahap; apakah tahap 7 terasa penutup atau
  kepanjangan menunggu verdict Klein. Satu penjara,
  ladder Seq.6, api hanya Seq.7, sprite programmatic.
