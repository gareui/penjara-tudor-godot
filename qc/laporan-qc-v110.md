# QC v110 — UI/props/lighting polish + bug hunt playthrough (siklus 77)

UI battle (temuan screenshot v108):
- Foe humanoid 0.63->0.57 tinggi viewport, titik kaki 0.735->0.755:
  kepala boss/wraith tidak lagi tertutup banner pesan/telegraf/nameplate.
  _draw_battle dan _foe_geom diubah bersama, anchor/mask tetap sejajar.
- Pill telegraf digeser ke kiri-tengah (pusat 0.36vp, lebar maks 0.44vp),
  nameplate boss/elite dirampingkan 372->308.
- Label target dog kini di atas punggung, tidak menimpa kaki/label lain.
- Bug hunt: kuantisasi float _mask_limb_at bisa menggeser sampel 1 piksel
  mask pada geometri baru (anchor boss tangan kiri) — ditambah epsilon
  0.01 piksel, ketuk anggota kembali tepat.

Props/lighting:
- Lorong Kanal Bawah (baris 47-48) lantai air teal mengalir pelan ke
  timur (arus lambat, tanpa flicker/dither, anti-pusing v106 utuh),
  ruang kanal basah ber-genangan, latar battle zona kanal bertint air.

Playthrough penuh + balance + performa (autotest):
- Manusia biasa (tanpa potion) + Sela menumbangkan Anjing Kanal,
  Pemuja Air, Sipir Kanal berurutan lewat sistem battle asli
  (target anggota, JAGA telegraf, perintah Sela), pemulihan bekal
  antar-pertarungan, lalu membuka pintu air dan keluar ending
  Jalan Kanal. Menang dengan biaya, tidak mustahil; angka balance
  tidak diubah tanpa bukti.
- BFS map 56x50 x20 ringan; frame explore headless ~17 ms.
- Manusia->evidence->potion->Beyonder, api Seq.7 saja, party
  controllable, menu terpisah/loadout, skill kosong sebelum didapat,
  lentera anti-pusing, audio tanpa static, text diet: tidak berubah.

Autotest: 2188 PASS. Screenshot 844x390 audit oob=0 overlap=0:
boss110, dog110, wraith110, kanal110, title.

Batas jujur: sprite programatik per pose, bukan hand-painted;
belum playtest HP fisik Klein (mata/telinga/HP Klein QC akhir).
