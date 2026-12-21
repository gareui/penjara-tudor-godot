# QC v89 — siklus 56 (balance+bug hunt+performa+audit HP)

## Audit
- Sela mati sebelum namanya tertulis: baris kedua tertutup
  selamanya, garam tidak terkonsumsi, tanpa hukuman dobel.
- Nama berdua yang sudah tertulis tetap sah + epilog tetap
  walau Sela mati sesudahnya (checkpoint sela_dead).
- Fuzz choices papan ["berdua"] gugur, dokumen diklamp 20.
- Ekonomi garam total: 2 papan + 1 lunas + 1 pembuangan =
  4 kebutuhan berebut garam segel yang sama.
- Pikiran Sela diklamp 100 saat tulis nama.
- Save/api/Seq.7/party/potion/eksplorasi/audio tidak diubah
  kontraknya; checkpoint v89, save lama termigrasi.

## Tes
- Autotest cek v89 + screenshot HP qc/v89-after/
  (explore89 papan tertulis Sela mati, title v89),
  oob/overlap audit. Export, push + tag v89.

## Batas jujur
- Belum playtest HP fisik Klein.
