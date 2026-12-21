# Riset v61 — bak cuci luka (FnH/LOTM)

## Fear and Hunger (arah, bukan salinan)
- Status tubuh bertahap menuntut counterplay yang terlihat di
  dunia, bukan menu obat abstrak: luka berdarah/infeksi di
  Penjara Tudor sudah bertahap (v21), tetapi obatnya hanya
  item (kain/daun/garam). Prop lingkungan yang bisa dipakai
  sekali per tidur memberi keputusan rute: kembali ke bak
  atau lanjut dengan luka.
- Sumber daya langka yang pulih sesudah tidur (kasur v21,
  lilin doa, lonceng awal v58) adalah pola Tudor yang sudah
  terbukti; bak mengikuti pola yang sama agar tidak jadi
  penyembuhan gratis tanpa batas.

## LOTM / Red Priest
- Hunter membaca lingkungan (acting): bak cuci adalah alat
  orang biasa, bukan kekuatan Beyonder. Tidak ada api, tidak
  ada Sequence gate — manusia biasa pun bisa mencuci luka,
  sesuai kunci progres skill (api hanya Seq.7).
- Garam segel sudah jadi bahasa bahan penjara (kapel/gudang);
  air bak garam menyambung lore tanpa sistem baru.

## Keputusan implementasi
- Sekali per tidur (prop_used "bak", direset saat tidur
  seperti lilin doa/lonceng awal).
- Perdarahan -1 tahap (bukan sembuh total), infeksi tidak
  turun tahap — hanya lajunya berhenti (infect_t=0), daun
  pahit/garam tetap obat infeksi yang sebenarnya.
- Dokumen ke-18 mengajarkan aturan di dunia sebelum pemain
  membuang kesempatan cuci saat bersih.
