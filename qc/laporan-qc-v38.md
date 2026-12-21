# QC v38 — visual + UI (siklus 5 mandat 21 Des 2026)

## Visual
- Sipir Isolasi pose DARI NOL (`tools/draw_v38.py`, bukan turunan pose
  sipir seperti v37): badan miring mendengar dengan corong kuningan besar
  di helm tinggi sempit, satu mata pucat lelah + celah mata satunya gelap,
  bahu kiri anatomis turun, kuda-kuda lebar satu kaki menyeret,
  perisai-PINTU jeruji tertancap di lantai (jeruji vertikal + palang +
  cap segel + lubang kunci, menggantikan heater), rantai melilit lengan
  bawah berakhir kunci jeruji besar sebagai pemberat, kerak garam
  mahkota/perisai. Strip siluet hitam vs sipir biasa: tidak tertukar
  (`qc/v38-after/siluet-v38.png`). Mask digambar dari tag yang sama
  (alpha mask == alpha sheet), anchor khusus per anggota diverifikasi
  jatuh di piksel mask bagiannya di autotest (kaki kiri lama jatuh di
  transparan karena kuda lebar — diperbaiki).
- Portrait waspada/lelah NYATA untuk miniboss (Sipir Sumur, Penakar
  Rantai), elite (penjaga/anjing/pemuja), boss, Sipir Isolasi, hero,
  Sela: waspada = alis V turun + kilau mata + kontras hangat (helm: mata
  amber membesar); lelah = kelopak turun + kantung mata + grade dingin
  desaturasi (helm: kelopak turun + mata meredup). Battle kini memakai
  berkas ekspresi itu (`_battle_portrait_key`), tint runtime tinggal
  aksen tipis. Grid perbandingan `qc/v38-after/ekspresi-v38.png`.
- Hero/Sela/boss digambar ulang dengan detail + pose khas: hero alis
  tegas, bekas luka pipi, kaca lentera terang, idle lentera berayun;
  Sela kilau rambut, jepit bulan, untaian rantai kedua berbandul sabit,
  idle kepala berayun; boss retak topeng mata-ke-rahang, mata merah
  dalam, permata darah gagang, idle membungkuk mengancam perlahan.
  Poles kontras v37 diterapkan lagi agar tidak mundur.

## UI / ikon audit HP
- Label skill tree rapi total: geometri sel kolom/baris tetap
  (`_skill_tree_layout`), label node ber-pill selalu di dalam selnya
  (dulu label 124px di kolom ~90px menimpa berlian baris bawah dan nama
  kolom tertutup node), nama kolom utuh, panel detail membungkus teks,
  tombol PELAJARI/SLOT sejajar, slot berlabel pendek (Gagak/Trans. Api).
  Geometri label diuji autotest di 1280x720 dan 844x390: tanpa tumpang
  tindih, semua di dalam panel.
- Audit 28 layar (title, explore, battle biasa/isolasi/elite
  lelah/miniboss/boss, dialog quest, menu item/senjata/craft, profil,
  bukti, peta, buku, skill tree, pengaturan, koin, ritual, choice,
  intro NG+, ending) di vp logis HP 1168x540 (jendela 844x390) +
  7 layar utama di 1280x720: oob=0 overlap=0 semua. Montage
  `qc/v38-after/audit-844.png`, dilihat visual satu per satu.
- Perbaikan dari audit: tab Buku di layar kecil (header + 10 baris
  pencapaian tumpang tindih dan meluber tombol — kini geometri dari
  ruang tersedia), label portrait battle tidak terpotong (nama panjang
  dipendekkan, ekspresi WASPADA/LELAH tetap terbaca), judul skill tree
  kecil tidak menimpa tab.

## Quest kecil + performa + bug hunt
- Quest kecil "Nama di Dinding" tahap 2: setelah diberi roti, tahanan
  isolasi tetap bisa diajak bicara; beri 1 daun pahit untuk luka garam
  → minyak + penenang + lore kelemahan Sipir Isolasi (corong dengar,
  putuskan rantai/retakkan perisai). Sekali saja, tersimpan di
  `choices` (checkpoint lama aman tanpa field baru), baris epilog baru.
  Setelah direnggut sel tetap kosong seperti sebelumnya.
- Performa: `_limb_defs` di-cache (definisi anggota statis; dulu array+
  dict dibangun ulang tiap panggilan gambar/ketuk/target). Frame explore
  headless stabil ~14,2-14,4 ms (baseline v37 14,1 ms, dalam noise).
- Bug hunt playthrough: autotest penuh termasuk matriks acak 36 run,
  playthrough manusia→pembuangan, quest tahap 2 anti-dobel + checkpoint
  roundtrip, migrasi checkpoint v37→v38, anchor mask isolasi per
  anggota, kunci portrait ekspresi + fallback kind tanpa varian.
  Save/api Seq.7/party/potion/eksplorasi/audio tidak disentuh.

## Tes
- Autotest PASS 1296 cek (v37: 1234; +62 cek v38).
- Screenshot `qc/v38-after/`: aset-v38 (isolasi/hero/Sela/boss idle+
  serangan+portrait 3 ekspresi), siluet-v38, ekspresi-v38 (miniboss/
  elite/boss netral-waspada-lelah), audit-844 (23 layar HP),
  shot-battle38/lelah38/miniboss38/boss38/dialog38/explore38/
  skilltree38 (1280) + shot-f38_skilltree38/f38_battle38/f38_buku (HP).

## Batas jujur
- Belum playtest HP fisik Klein: keterbacaan pose isolasi baru, ekspresi
  portrait, dan label skill tree di perangkat nyata menunggu verdict-nya.
- Ekspresi portrait digambar sebagai lapisan alis/kelopak/grade di atas
  bust dasar (bentuk tengkorak tetap), bukan bust gambar-ulang per
  ekspresi; pada ukuran portrait battle kecil bedanya terbaca, di
  portrait besar lebih halus.
- Frame headless bukan FPS HP; cache limb_defs mengurangi alokasi tapi
  tidak terukur sebagai kenaikan FPS di headless.
