# QC v62 — balance + bug hunt + performa + audit HP (siklus 29)

## Perubahan/audit
- Balance bak cuci: sekali per tidur, TUDOR 3 tidur = maks
  4x seumur run, pikiran +24 total, perdarahan -1 tahap per
  cuci, infeksi TIDAK turun tahap (hanya laju berhenti).
  Kain/daun/garam tetap obat utama yang bisa dipakai kapan
  saja; bak adalah keputusan rute, bukan pengganti item.
- Bug hunt save: prop_used bak bertipe string ditolak saat
  load (tidak mengunci bak selamanya), choices cuci angka
  tidak dianggap "luka"; bak terpakai + jejak cuci sah
  dipertahankan lewat checkpoint.
- Performa: _zone_weather dimemo per nama zona (dipanggil
  tiap frame gambar cuaca + label zona); zona tak dikenal
  tetap jatuh ke debu koridor.

## Tes
- Autotest cek v62 + screenshot HP 844x390 qc/v62-after/
  (menu62 tab Buku 18 dokumen, title v62), oob/overlap audit.

## Batas jujur
- Angka balance dari audit aritmetika, bukan playtest HP.
