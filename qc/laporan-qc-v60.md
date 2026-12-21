# QC v60 — visual/animasi/UI (siklus 27)

## Perubahan
- Rim amber tipis di sisi badan hero/Sela/musuh yang menghadap
  lentera hero (ikut ayunan lentera v57), alpha meluruh menurut
  jarak: 0,60 di dekat cahaya, 0 di 430px. Aktor terbaca dari
  latar gelap tanpa halo blob/outline penuh (skill: rim 1px sisi
  lentera, putus di bidang tertutup).
- Cincin denyut ganda pickup penting (bukti, kunci, dokumen,
  artefak, panji, lonceng) dalam 390px; pickup biasa tetap
  hanya ring terdekat v45 agar tengah layar bersih.
- Ikon "sumbu" baru satu keluarga (batang lilin + sumbu
  melengkung + nyala fisik amber) menggantikan ikon candle
  generik untuk Lilin Segel di tab Item, grid battle, tombol
  aksi. Api fisik manusia biasa, bukan api Seq.7.

## Tes
- Autotest + screenshot HP 844x390 qc/v60-after/ (explore60
  Ruang Lilin, menu60 tab Item, title v60), audit oob/overlap.
- Save/api/Seq.7/party/potion/audio tidak disentuh; checkpoint
  v60, v59 termigrasi (cek autotest).

## Batas jujur
- Rim digambar busur di siluet, bukan per-piksel sprite;
  verdict mata Klein di HP fisik tetap penentu.
