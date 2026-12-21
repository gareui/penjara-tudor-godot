# QC v71 — balance+bug hunt+performa+audit HP (siklus 38)

## Audit
- Jalur perak: -1 perak, pikiran +10, madness -8.
  Jalur utang→lunas: pikiran +10 total, madness -1 total,
  biaya 1 garam. Perak tetap lebih baik; utang bukan pintas.
- Bug hunt: lunas tidak mengonsumsi garam dobel; choices
  "LUNAS" kapital dan cuci="lunas" gugur di checkpoint.
- Performa: memo cuaca/papan tetap <=40 entri.

## Tes
- Autotest cek v71 + screenshot HP 844x390 qc/v71-after/
  (menu71 Buku 22 pencapaian, explore71 sesudah lunas),
  oob/overlap audit. Export web -> docs/, push + tag v71.

## Batas jujur
- Belum playtest HP fisik Klein.
