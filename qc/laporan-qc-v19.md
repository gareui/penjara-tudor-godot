# Laporan QC v19 siklus 4 — kedalaman cerita/party

## Sela: kebutuhan terpisah
- `sela_hunger` / `sela_mind` sendiri (awal rekrut 74/68), berjalan di
  eksplorasi (lapar 0,07/dtk, pikiran 0,03 terang / 0,12 gelap) dan battle
  (0,6 / 0,8 per giliran musuh). HUD chip + battle + profil + dialog party
  menampilkan tubuh/lapar/pikiran/rantai.
- Lapar <25: tusukan & rantai Sela setengah damage, ia mengeluh; lapar 0:
  tubuhnya terkikis dan ia bisa mati kelaparan (`sela_dead` tercatat).
  Pikiran <25: tusukan 30% / rantai 35% meleset; pikiran 0: menolak perintah
  SERANG, madness hero naik.
- AKSI di dekat Sela = dialog party: beri roti (+42 lapar), daging (+60),
  penenang (+34 pikiran), Bicara (4 lore bergilir, pikiran Sela +5 / hero +3
  untuk 4 pertama). Tidur checkpoint memulihkan Sela juga.

## Perintah party di battle (dikendalikan pemain)
- Auto-stab acak + auto-rantai tiap 3 giliran DIHAPUS. Setelah aksi hero
  (serang/skill/jaga/item/kabur gagal) masuk fase perintah Sela:
  SASAR (pilih anggota langsung di badan musuh: analog/arah/ketuk, label
  "SELA SERANG", BALIK kembali ke fase perintah), RANTAI (cd 3, membatalkan
  telegraf nasib), JAGA HERO (intersepsi 65%, damage ke Sela setengah),
  ROTI/TENANG untuk Sela, TUNGGU (pikiran +6, cd -1). Keyboard 1-4.
- Sela mode TUNGGU jauh (>300px) tidak hadir di battle; dekat tetap ikut.
- Screenshot: `qc/shot-v19-selabattle.png`, `shot-v19-selatarget.png`,
  `shot-v19-selaparty.png` (label tombol dipendekkan agar tidak kepotong,
  bar lapar/pikiran Sela di atas kepalanya).

## Portrait tinta semua NPC + props/ikon
- `tools/draw_v19.py` (basis gaya v17: bust 192x224 -> file game 288x360,
  arsiran tangan, rim amber): Bram (topi penjaga tua, janggut abu, gelang
  kunci), petugas sita (kacamata juru catat, ledger, timbangan), tahanan
  sel baru (rambut cukur kasar, bekas luka, tambalan, belenggu), pemuja
  sekarat (lelehan lilin dahi, mata cekung, lilin padam — tanpa nyala,
  api tetap Seq.7). Dialog tidak lagi meminjam portrait musuh generik.
- Model `item_dokumen` (lembar lipat sudut sobek + segel) menggantikan chip
  ikon pickup dokumen; prop `rak_arsip` untuk lemari; poles item roti
  (garis belah dua) + penenang (simpul ungu Sela). Ikon vektor baru:
  rantai_sela, janji, dokumen. Proyek Piskel diperbarui untuk semua aset
  baru/berubah. Strip: `qc/npc-props-v19.png`,
  `qc/portrait-tinta-npc-v19.png`; dialog: `qc/shot-v19-bram.png`,
  `shot-v19-petugas.png`, `shot-v19-pemuja.png`.
- Baris dialog ke-4 tidak lagi tertutup tombol saat 5 opsi (jarak baris
  menyesuaikan).

## Dokumen/lore bebas
- 4 dokumen baru append akhir (indeks lama aman), ditemukan urutan apa pun:
  Surat Sela yang tak terkirim (sel bawah), Catatan Bram 20 tahun (ruang
  jaga), Resep penenang dapur bawah (labirin selatan), Coretan labirin
  tahanan (labirin jeruji). Total 9; penghitung /9 di dokumen/menu/ending.
  Arsip konspirasi tetap dokumen indeks 4.

## Pilihan konsekuensi jangka panjang (`choices` + menu Buku "Jejak pilihan")
- Bram diberi roti: +1 tidur terjaga (maks 4). Bram diprovokasi/dihasut:
  jarak lihat penjaga +15% selamanya.
- Pemuja diberi penenang: ajaran acting permanen, digestion +10%.
- Merenggut characteristic (Sela/pemuja/tahanan2): tercatat; tiap renggut
  saat Sela party = pikiran Sela -12; renggut >=2 = suap petugas 1->2 perak,
  bisikan madness mulai di 50 (bukan 60), epilog menyebutnya.
- Tahanan sel baru diberi roti: titipan penenang saat Kepala Penjara tumbang.

## Ending diperjelas
- Epilog otomatis dari jejak: keadaan Sela (keluar bersama + lapar/pikiran,
  mati, wraith), Bram, dokumen 9/9 atau sebagian, pemuja, renggut >=2
  (maks 3 baris, panel ending menyesuaikan jumlah baris).
  `qc/shot-v19-ending19.png`.

## Bug hunt save/load/checkpoint/death/ending
1. Checkpoint v19 menyimpan sela_hunger/mind/talk/dead, choices, renggut,
   pemuja_ajar. Checkpoint lama termigrasi nilai wajar (62/68 bila party).
2. Sanitasti load: Sela party dengan HP<=0 -> mati tercatat; posisi di
   dinding -> spawn; posisi Sela invalid -> dekat hero; indeks taken/dead
   negatif/raksasa diabaikan; docs/sleep/items di-clamp; sela_order invalid
   -> ikut.
3. Death/ending anti tercatat ganda (guard berbasis ending run ini, run
   baru tetap bisa ending lagi); checkpoint bersih saat mati/ending.
4. Ronde coin battle membersihkan fase Sela; rantai Sela membatalkan
   telegraf; guard Sela tidak bocor ke giliran berikutnya.
5. Semua jalur ending diuji: manusia, kabur, pyromaniac, conspirer, gila,
   panji, berdua (+ panji_gila/panji_dibakar dari tes lama).

## Bukti uji
- Autotest headless: **PASS 542 cek** (termasuk ~45 cek v19 baru), frame
  explore rata-rata ~26 ms headless.
- Screenshot 1280x720 xvfb: 8 shot v19 di `qc/` dilihat manual; label
  kepotong + bar tertutup panel + baris dialog tertutup ditemukan dari
  screenshot dan diperbaiki sebelum export.

## Batas jujur
- Portrait NPC memakai rangka bust tinta v17 dengan kartu identitas +
  overlay khas per tokoh, bukan gambar ulang rangka dari nol.
- Bicara Sela 4 lore; setelah habis mengulang yang terakhir tanpa bonus.
- Epilog maks 3 baris jejak (prioritas Sela > Bram > dokumen > pemuja >
  renggut); jejak penuh tetap terbaca di menu Buku selama run.
- Belum diuji di HP fisik; landscape/portrait logis diuji autotest lama.
