# Riset v67 — Sipir Cuci + pencapaian (FnH/LOTM)

## Fear and Hunger (arah, bukan salinan)
- Sumber daya pemulihan yang dijaga adalah keputusan rute
  klasik dungeon: bak cuci v61 terlalu aman di sudut kosong.
  Sipir Cuci membuat cuci luka berisiko — lawan, hindari
  patroli, atau cuci saat ia jauh. Kind sipir yang sudah ada
  (perisai+rantai, telegraf) dipakai ulang agar counterplay
  terbaca; skala 1,35 di bawah Sipir Isolasi 1,55.
- Pencapaian menandai rantai panjang yang selesai (7 tahap
  Pendengar) dan pemakaian sistem baru (bak), bukan grind.

## LOTM / Red Priest
- Sipir adalah manusia penjara, bukan Beyonder: tidak ada
  api, tidak ada kekuatan Sequence. Ancaman fisik menjaga
  sumber daya fisik.
- Nama/identitas: "Sipir Cuci" dari pekerjaannya menjaga
  air bak, sejalan Penjaga Lilin/Penjaga Arang/Pemuja Jamur.

## Keputusan implementasi
- Append-akhir roster + spec checkpoint lama: save lama
  men-spawn Sipir Cuci, yang sudah mati tidak respawn
  (foes checkpoint menyimpan alive per nama).
- Pencapaian dicek dari choices yang sudah tersanitasi
  (dengar7/cuci), sekali saja via _achieve.
