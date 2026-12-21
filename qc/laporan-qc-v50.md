# QC v50 — poles visual/UI/animasi + balance + bug hunt + performa (siklus 17)

## Perubahan
- Ikon baru satu keluarga: ranged (panah lengkung lemparan) dan area
  (gelombang konsentris sapuan), dipakai chip peringatan v48 dan
  chip hitung mundur baru "nama spesial · N giliran" agar pemain
  bisa merencanakan patahkan pemicu / JAGA / lempar abu. Chip
  digeser ke kiri agar bebas nameplate boss/miniboss kanan.
- Lingkungan/animasi: debu lentera deterministik melayang di radius
  cahaya eksplorasi (14 partikel, tanpa alokasi per frame).
- Balance: ranged 0,90x -> 0,85x damage, peluang sasaran bergeser
  ke Sela 30% -> 25% (JAGA Sela tetap 65% menarik lemparan).
- Performa: memo spesial per kind+nama (chip digambar tiap frame
  tidak lagi membangun dictionary); frame explore headless ~17 ms
  di mesin ini (bukan FPS HP).
- Checkpoint v50; save v49 ke bawah termigrasi.

## Tes
- Autotest PASS 1599 cek (10 cek baru v50: ikon terdaftar, elite
  pemuja ranged, kind tanpa spesial kosong, memo spesial, area
  membunuh Sela bersih tanpa softlock, fuzz choices dengar4,
  checkpoint v50 + migrasi v49).
- Audit HP 844x390 qc/v50-after/: battle50 (chip hitung mundur,
  dilihat visual — awalnya tertutup nameplate boss, digeser),
  ranged48, area48, dialog49, explore45, title — oob=0 overlap=0.

## Batas jujur
- Belum playtest HP fisik Klein v45-v50; rasa spesial ranged/area,
  quest tahap 4, dan chip hitung mundur menunggu verdict.
  Sprite programmatic, satu penjara, ladder Seq.6, api Seq.7.
