# QC v51 — visual/animasi/UI (siklus 18)

## Perubahan
- Ikon baru satu keluarga: telinga + gelombang dengar. Chip HUD
  eksplorasi "Telinga Tudor" saat buff permanen tahap 4 aktif
  (sebelumnya buff tak terlihat); chip status satu sumber
  `_hud_alerts51()` (berdarah/infeksi/bisikan/telinga).
- Battle: penanda telinga di kiri chip hitung mundur spesial;
  chip digeser ke 0,36 lebar layar agar bebas nameplate boss
  (screenshot pertama menabrak nameplate, diperbaiki + shot ulang).
- Lingkungan/animasi: bayangan aktor memanjang menjauhi lentera
  menurut jarak (maks 18px, kontak telapak tetap), gelombang
  lingkaran dengar Sel Dengar berdenyut, kolam cahaya lentera
  bernafas halus dua frekuensi.
- Checkpoint v51; save v50 ke bawah termigrasi.

## Tes
- Autotest PASS 1607 cek (8 baru v51: ikon, arah/batas bayangan,
  chip telinga bersama luka, chip kosong tanpa status, migrasi
  v50, roundtrip v51). Frame explore headless ~16,4 ms.
- Audit HP 844x390 qc/v51-after/: explore51, battle51, title —
  oob=0 overlap=0, dilihat visual.

## Batas jujur
- Belum playtest HP fisik Klein v45-v51. Sprite programmatic,
  satu penjara, ladder Seq.6, api Seq.7.
