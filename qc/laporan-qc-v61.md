# QC v61 — perluasan Ruang Cuci Bawah (siklus 28)

## Perubahan
- Zona Ruang Cuci Bawah (c<=7, r>=38) di barat Gudang Garam:
  papan nama RUANG CUCI, cuaca "air bak cuci" (tetes + suara
  sumur), latar battle garam. Koordinat lama tidak bergeser;
  pickup baru append-akhir (indeks checkpoint aman).
- Prop bak cuci batu (air garam ber-ripple, kain basah di
  bibir): sekali per tidur. Luka: perdarahan -1 tahap, laju
  infeksi berhenti, pikiran +6, jejak choices "cuci".
  Bersih: pikiran +5 (+Sela +4). Air keruh sesudahnya.
- Dokumen ke-18 "Catatan bak cuci" (indeks 17, append-akhir)
  + kain di sudut bak. Riset research/riset-v61-*.md.

## Tes
- Autotest: dokumen 18, zona, bak bisa dicapai, cuci luka
  tepat, tidak dobel, migrasi v60, roundtrip v61.
- Screenshot HP 844x390 qc/v61-after/ explore61 + title.

## Batas jujur
- Bak digambar vektor kode (bukan sheet pixel); rasa rute
  kembali-ke-bak menunggu playtest Klein.
