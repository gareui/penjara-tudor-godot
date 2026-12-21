# QC v39 — bust gambar-ulang + Sel Dengar (siklus 6 mandat 21 Des 2026)

## Bust ekspresi gambar-ulang
- `tools/draw_v39.py`: bust netral/waspada/lelah digambar ulang per ekspresi
  (bukan lapisan alis/grade v38) untuk hero, Sela, boss, Sipir Sumur,
  Penakar Rantai, Penjaga/Anjing/Pemuja Elite, Sipir Isolasi.
  Waspada: kepala maju+naik, bahu terangkat, alis V curam, mata melebar
  menatap hero, mulut menyeringai bergigi, aksesori terangkat, cahaya keras.
  Lelah: kepala merosot+miring, bahu jatuh, kelopak berat+kantung mata,
  mulut turun, tatapan ke bawah, cahaya redup, lipatan kendur.
  Diff piksel vs netral 13,9–27,7% (dicetak generator, grid
  `qc/v39-after/bust-v39.png`). Identitas khas tiap tokoh dipertahankan.

## Ruangan kecil baru: Sel Dengar
- Diukir dari batu kosong timur Kapel Garam (kolom 35–42, baris 34–36),
  koordinat lama tidak bergeser; LDtk dibangun ulang dari MAP.
- Pendengar buta (quest kain → ritme langkah Sipir Isolasi: damage koin
  telegrafnya separuh + penenang + garam + epilog, sekali, di `choices`),
  corong dengar dinding barat (ketuk balik: madness+6, garam+1, epilog;
  diam mendengar: pikiran+10), dokumen ke-12 "Catatan pendengar",
  garam segel, kasur jerami.
- Visual zona: papan SEL DENGAR, pill "bisik dinding sel dengar", cuaca
  angin+rantai jauh, lantai lingkaran dengar kapur+garis corong, tint
  tembok dingin kuningan, latar battle jeruji, prop corong kuningan
  berdenyut gelombang + label aksi DENGAR/BICARA.

## Tes
- Autotest PASS 1324 cek (v38: 1296; +28 v39: bust 9x3 termuat, dokumen 12,
  zona/cuaca/denah Sel Dengar, BFS terjangkau dari spawn, quest pendengar
  anti-dobel, corong ketuk anti-dobel, epilog, checkpoint v39 roundtrip +
  migrasi v38). Cek lama disesuaikan: dokumen 11→12, props 7→8.
- Screenshot `qc/v39-after/`: bust-v39, shot-sel39/dialog39/battle39
  (1280x720) + shot-f39_* (HP 844x390, vp logis 1168x540) — audit tombol
  oob=0 overlap=0 semua, dilihat visual.
- Save/api Seq.7/party/potion/eksplorasi/audio tanpa static tidak disentuh;
  pickup baru append akhir (indeks checkpoint lama aman).

## Batas jujur
- Belum playtest HP fisik Klein: keterbacaan bust baru + Sel Dengar di
  perangkat nyata menunggu verdict-nya.
- Pendengar memakai sheet tahanan2 + portrait dialog tahanan2 (belum sheet
  khusus); bust programmatic per pose, bukan lukisan tangan.
- Frame headless bukan FPS HP.
