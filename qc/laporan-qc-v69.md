# QC v69 — visual/animasi/UI (siklus 36)

## Perubahan
- Panah waspada tepi layar: musuh `alert` di luar layar ditunjuk
  panah merah berdenyut + ikon mata di tepi aman HUD (maks 3).
  Musuh yang terlihat tidak ditunjuk; tengah layar bersih.
- Helper murni `_alert_arrow69` diklamp margin HUD atas.

## Tes
- Autotest cek v69 (terlihat=INF, klamp dua sudut, migrasi v68,
  roundtrip v69) + screenshot HP 844x390 qc/v69-after/
  (explore69 Sumur Vertikal + title v69), oob/overlap audit.
- Export web -> docs/, push + tag v69.

## Batas jujur
- Belum playtest HP fisik Klein; rasa panah waspada menunggu
  verdict mata/tangan Klein.
