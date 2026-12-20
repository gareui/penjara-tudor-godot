# QC Penjara Tudor v23 (siklus 8)

## New Game+ / pengetahuan meta
- Ending apa pun membuka **RUN BARU+** di title (sebelumnya terkunci
  berikon gembok). Siklus naik tiap mulai NG+ (`ng_cycle`), musuh
  mengeras HP +18%/siklus (cap 5) dan damage +12%/siklus, lapar
  +5%/siklus. Tubuh/bukti/Sequence mulai manusia lagi.
- Pengetahuan meta yang dibawa: bukti yang pernah ditemukan tampil
  sebagai "Ingatan · nama — lokasi" di objective + tab Bukti (tanpa
  panah), resep penenang = +1 penenang, dokumen diketahui ≥5 = +1
  minyak, 6 bukti diingat = +1 kain. Peta gambar pemain + pencapaian
  + akhir tersimpan antar-run. Tab **Buku** = ringkasan pengetahuan.

## Kesulitan pilihan (layar bekal)
- SANTAI (HP musuh 0,85, damage 0,75, lapar 0,70, pikiran 0,75,
  jarak lihat 0,88, tidur 4) / TUDOR (1,0 semua, tidur 3) / HANGUS
  (1,20 / 1,30 / 1,25 / 1,30 / 1,12, tidur 2). Dipilih sebelum bekal,
  musuh ter-spawn diskala rasio bolak-balik tanpa drift, pilihan
  tersimpan sebagai default run berikutnya + di checkpoint.

## Peta jurnal gambar pemain
- Tab **Peta** baru: kertas kosong titik samar, sentuh+geser menggambar
  tinta, alat HAPUS / CAP X / LENTERA / BAHAYA / URUNGKAN /
  BERSIHKAN. Tanpa denah, tanpa posisi pemain, tanpa penanda tujuan —
  murni ingatan pemain. Tersimpan di meta (antar-run + NG+), dibatasi
  140 coretan/80 cap, save rusak disanitasi+clamp.

## Pencapaian
- 14 pencapaian (bukti, Seq.9/7/6, Sela, boss, kedua miniboss, dua
  rahasia, 10 dokumen, panji, manusia, NG+, ending HANGUS) dengan
  toast "Pencapaian · nama", daftar + syarat terbaca di tab Buku,
  terbuka sekali saja, tersimpan meta.

## Lingkungan labirin + props interaktif
- Variasi lantai per zona: kapur+checker Ruang Sita/Arsip, papan kayu
  Gudang, bayang jeruji+jerami Sel/Jeruji, lingkaran lilin Ruang Doa,
  basah berkilau Sumur/Timbang, lumut+goresan Labirin, noda merah
  Ruang Tanpa Denah. Deterministik hash, di bawah aktor.
- 6 props interaktif terjangkau jalan kaki (BFS): cermin retak
  (pikiran+12/madness+4, cooldown 45dtk), lilin doa (pikiran+18/
  madness-10, sekali per tidur), timba sumur (lapar+8/pikiran+6,
  cooldown 60dtk), rak cari arsip (perak+dokumen), rantai latih
  (tubuh+6 / acting Hunter), tong minyak gudang (lentera penuh,
  sekali). State props masuk checkpoint.

## Aksesibilitas
- Pengaturan: TEKS KECIL/SEDANG/BESAR (0,92/1,0/1,14, semua teks +
  tombol menyusut agar tidak terpotong), GETAR NYALA/MATI
  (`Input.vibrate_handheld` saat kena pukul/mati/koin/pencapaian;
  browser yang menolak = diam saja). Ikon tombol sempit disembunyikan
  agar tidak menimpa huruf.

## Bug hunt ending/Seq6/Panji
- **Bug ditemukan+diperbaiki:** panji diangkat utuh lalu madness naik
  ke 60–69 bisa keluar jadi ending berdua/manusia; sekarang panji
  madness ≥60 di gerbang = DIPIMPIN PANJI.
- 9 ending semua terjangkau di autotest; BAKAR PANJI terkunci Seq.7,
  terbuka Seq.6; skill Hasutan/Konspirasi/Transformasi Api terkunci
  Seq.7, bekerja Seq.6, digestion cap 100; panji/ending anti ganda.
- Checkpoint v23 menyimpan kesulitan/NG/props; musuh checkpoint
  dibangun `raw` (tidak diskala ganda kesulitan/NG — bug laten yang
  akan muncul begitu pengali ada); checkpoint v22 termigrasi default
  TUDOR/NG0. Title versi basi "v20" -> "v23".

## Bukti run
- `AUTOTEST PASS 769 cek` (v22: 681), frame explore rata-rata ~8,3 ms
  headless.
- Screenshot 1280x720 `qc/shot-v23-{title23,intro23,peta,buku,
  settings23,cermin,doa,jeruji,gudang}.png` audit tombol oob=0
  overlap=0; 844x390 (base 1168x540) peta/settings/intro juga 0/0.
  Dari screenshot diperbaiki: ikon tombol menimpa huruf pertama,
  judul Pencapaian/Peta menimpa baris/tab di layar pendek, status
  Pengaturan menimpa tombol saat teks besar, objective terpotong
  ikon jurnal saat teks besar.
- Export Web PCK 2.147.976 byte (v22 2.119.832); verifikasi terkuat:
  autotest dijalankan dari PCK hasil export (`--main-pack
  docs/index.pck -- --autotest`) = `AUTOTEST PASS 769 cek`.

## Batas jujur
- Getar bergantung browser/HP (Godot web `vibrate_handheld`); belum
  diuji di HP fisik Klein. Peta gambar bebas = tidak ada validasi
  "benar" — memang disengaja bukan penanda tuntun. NG+ mengeraskan
  angka musuh/lapar, bukan pola serangan baru. Kesulitan hanya bisa
  diganti di layar bekal awal run, bukan di tengah run.
