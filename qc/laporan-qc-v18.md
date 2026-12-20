# Laporan QC v18 siklus 3

## Research
- `research/riset-v18-fnh-lotm-koreksi.md` (wiki.gg Red Priest, Wikipedia/
  GameFAQs/Exputer Fear & Hunger). Koreksi diterapkan: characteristic hanya
  dari Beyonder, potion mengonsumsi characteristic+bahan, kabur memberi
  jarak nyata. Kanon api Seq.7 / Provoke Seq.8 / Hasutan-Konspirasi-
  Transformasi Api Seq.6 terkonfirmasi sumber.

## Bug ditemukan & diperbaiki (playthrough audit)
1. Evidence terkunci urutan: Sela ditemui sebelum bukti 1-2 = bukti 3 hilang
   permanen (softlock potion). Kini bukti bebas urutan apa pun, jurnal tetap
   urut 1-6, ritual butuh 6/6. Checkpoint menyimpan daftar bukti bebas,
   checkpoint lama termigrasi.
2. Sela hangus permanen bila pilihan roti diambil tanpa roti. Kini ditolak
   aman + dialog Sela punya opsi "Pergi dulu".
3. Kabur dari battle langsung memicu battle lagi frame berikut (jarak
   <52px). Kini tenggang 2,5 dtk + musuh kehilangan jejak; dialog juga
   memberi tenggang 1,2 dtk.
4. Musuh mengejar/memicu battle dari Sela yang ditinggal mode TUNGGU jauh.
   Kini pemicu = karakter aktif atau Sela mode SERANG.
5. Item tak terpakai (perak/peluru/kosong) di battle membuang giliran.
   Kini hanya item benar terpakai yang memicu giliran musuh; baris
   peluru/perak di tas nonaktif.
6. BALIK dari target membakar Spirituality Gagak/Indra. Kini refund penuh.
7. Skill Seq.8/7/6 tampil terbuka untuk manusia biasa (sequence 0).
   Kini terkunci ikon gembok sampai Beyonder + Sequence cukup.
8. Checkpoint mengembalikan skala musuh labirin salah (Pemuja Bawah 1,2 ->
   1,15). Kini dmg/skala tersimpan persis.
9. Sela tumbang saat dikendalikan: kontrol tidak kembali. Kini kembali hero.
10. Animasi musuh basi terbawa battle berikut (frame mati musuh lama).
    Kini reset di awal battle.
11. Statistik title "mati 1.0" (float JSON). Kini integer. LANJUT nonaktif
    tanpa checkpoint. Versi title v12 basi -> v18.

## Mask ID limb per frame (tools/draw_v18.py)
- `assets/mask/<kind>_battle_mask.png` 7 kind, ukuran/pivot identik sheet
  battle, ID warna per anggota (manifest `qc/manifest-v18.json`).
- Ketuk badan musuh dibaca dari mask frame aktif; ketuk ruang kosong dekat
  badan fallback anchor terdekat. Kiri/kanan anatomis terverifikasi centroid
  + autotest ketuk: tangan/kaki kanan musuh di kiri layar, topeng boss,
  rahang vs ekor anjing.
- Anchor diselaraskan ke centroid badan asli (lentera pemuja, perisai,
  sayap kabut, kerudung, rahang/ekor tidak melayang).
- Bukti: `qc/mask-overlay-v18.png`, `qc/mask-frames-v18.png`.
- Batas: mask partisi anchor (Voronoi berbobot), bukan segmentasi tangan
  per piksel; bagian khusus yang menutupi lengan (perisai/rantai) memang
  terpilih saat lengan diketuk di area tertutup itu.

## Poles visual
- Punggung boss: topeng pucat kosong -> tudung gelap belahan tengah,
  emblem berlian darah punggung, jahitan bahu (qc/shot-v18-bossback.png).
- Kerudung Sela wraith + gema: sisi tenggelam, bayang tudung, lipatan,
  ujung robek berumbai (qc/shot-v18-selawraith.png).
- Jendela jeruji: kaca malam biru-abu, bulan gerhana, siluet atap, jeruji
  berkarat + cincin (qc/shot-v18-sita.png) — tidak lagi ventilasi terang.

## UI profesional anti-duplikat
- Pill zona hanya 3,5 dtk (papan pintu yang menetap), alert HUD hanya
  berdarah/infeksi/bisikan (lapar/lentera/madness sudah bar), status battle
  tidak lagi "Hunter Seq.9 Hunter", akhir menu /9 (bukan /6), pesan panjang
  wrap 2 baris, battle_msg panjang mengecil, tombol party TUKAR (ikon tidak
  menimpa teks), kredit Pengaturan tidak tertutup tombol.

## Pacing / sumber daya
- Lapar 0,11->0,10/dtk, lentera 0,26->0,22/dtk, pikiran gelap 0,24->0,20;
  kejar musuh penjaga 52->62, anjing 78->92, boss 38->44 px/dtk.
- Acting anti-farm: jebak 8, indra 6, provoke/gagak 12, hasut/lompat 10,
  siasat 12 (digestion penuh tetap 6-7 battle per Sequence).
- Peluru otomatis hanya tembakan kepala/torso.
- +1 minyak +1 roti jalan buntu labirin selatan (append akhir, save aman).
  Persediaan peta: roti 5, minyak 4, penenang 3, peluru 3 (+loot/suap).

## Uji
- Autotest Godot headless: PASS 491 cek (457 v17 + 34 v18), termasuk
  playthrough fresh save bukti bebas -> potion -> party control -> labirin
  -> boss -> ending berdua, mask ketuk kiri-kanan, UI, ekonomi, checkpoint.
- Screenshot Xvfb 1280x720: qc/shot-v18-*.png (title/sita/bossbattle/
  bossback/selawraith/labirin/dialog).
- Belum diuji: HP fisik Klein (rasa mask ketuk, pacing, labirin),
  hunger/mind Sela terpisah (batas jujur), proyek Piskel belum diperbarui
  untuk sheet poles v18 (PNG game adalah sumber tampil).
