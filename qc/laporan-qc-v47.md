# QC v47 — balance + bug hunt + performa (siklus 14)

## Balance skill tree/pacing
- Lantai akurasi musuh 25% (`_foe_accuracy`): stack buta abu (-28%)
  + gentar api (-20%) + hasutan (-25%) tidak lagi melumpuhkan total;
  buta saja 82% -> 54%.
- Poin skill: Seq.9 awal 3, Seq.6 digestion penuh total 11 dari 12
  node berbayar — pilihan tetap ada di endgame (dulu semua terpelajari).
- Tantang SP5->6 (provokasi + JAGA), Samar SP6->7 CD3->4 (hindar
  pasti), Hasutan SP8->9; biaya def dan act disinkronkan + dites.
- Pacing: lapar Sela 0,07->0,06/dtk (38 awal = ~10,5 mnt seirama
  lentera 10,4 mnt), regen Spirituality eksplorasi 0,45->0,40/dtk.

## Bug hunt exhaustif (autotest v47)
- Semua pickup terjangkau BFS dari spawn, kecuali ruang portal
  rahasia Ruang Tanpa Denah + Ruang Timbang Bawah; rute Arang/
  Jamur/Pembuangan terhubung.
- 10 ending (manusia, kabur, berdua, pyromaniac, conspirer, gila,
  panji, panji_gila, panji_dibakar, pembuangan) tercatat tepat
  sekali, finish kedua tidak menimpa.
- Semua musuh: battle mulai valid, anggota torso/kepala, part
  telegraf ada di limbs, abu bekerja, battle berakhir bersih.
- Semua 14 skill Seq.6 dipakai berurutan tanpa crash/softlock
  (pending target diselesaikan, coin diselesaikan).
- Fuzz checkpoint: abu string, roti negatif, choices arang angka,
  blinded/deterred string disanitasi; checkpoint v44 migrasi ke v47.
- Assert lama v36/v41 diperbarui ke angka balance baru.

## Performa/audit HP
- Pickup terdekat dihitung sekali per frame gambar (dulu per pickup
  di loop draw = O(n^2)); zona dimemo per tile (lantai/tembok tiap
  frame tidak lagi rantai if penuh).
- Audit screenshot 844x390 qc/v47-after/: skill47, battle46,
  arang46, menu46, title, dialog46, explore45 — semua oob=0
  overlap=0, skill47 + title dilihat visual (poin 2, Hasutan bisa
  dipelajari, label v47).
- Frame explore headless berisik antar run (17-32 ms di mesin ini);
  bukan FPS HP.

## Tes
- Autotest PASS 1570 cek.

## Batas jujur
- Belum playtest HP fisik Klein v45-v47; balance/pacing menunggu
  verdict rasa. Sprite programmatic, satu penjara, ladder Seq.6.
