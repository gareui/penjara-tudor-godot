# Laporan QC v16 siklus 1

## Adegan pembanding ruang sita (qc/ruang_sita/)
- eksplorasi.png + dialog.png: kanvas logis 640x360, kamera sama, tile iso 48x24,
  dua dinding belakang, luar hitam #09090C, jendela jeruji + berkas cahaya pucat
  terpotong bayang jeruji, lemari arsip miring, meja timbang bersegel, bekas
  seretan, hero vs petugas berhadapan di ujung berkas. Scene QC terisolasi —
  kamera utama game TIDAK diganti (kontrol/logika dunia lama dipertahankan).
- dialog.png: bust tinta 192x224 kanan (432,12), pilihan 384,148 248x108 aktif
  hijau kelabu #34504D, label pembicara kiri, narasi 8,256 624x96 panel arang
  keunguan, teks terpanjang terbungkus utuh, kedua sprite dunia tetap terlihat.
- portrait-petugas-tinta.png: bidang tinta kontras, bayang sepia keunguan,
  arsiran tangan 1px mengikuti pipi/bahu, panel anggur kusam, rim amber lentera.
- Batas jujur: ruangan masih skematik (dinding/furnitur bidang datar, lemari
  miring kasar), sprite 56px terbaca massa tapi detail wajah hilang di ukuran
  ini, helm portrait masih mirip topi. Belum diuji di HP fisik.

## Roster awal
- hero/guard/sipir sheet eksplorasi 37 frame + battle 25 frame digambar ulang
  dengan rangka tubuh berbeda (lihat kartu-identitas.md), dimensi/pivot sama
  v15 sehingga target limb badan, animasi, save tidak berubah.
- Sisa roster (sela, tahanan, pemuja, boss, gema, sela wraith, anjing) masih
  tubuh v15 — siklus berikut.

## Gameplay
- Party: tombol GANTI (kontrol Sela/hero, kamera+analog ikut yang dikendalikan,
  hero mengikuti), perintah IKUT/TUNGGU/SERANG (serang = dekati musuh terdekat,
  tusuk melemahkan anggota, tidak membunuh di eksplorasi). Kunci C/1/2/3.
- Ritual potion: 4 langkah terbaca (periksa syarat nyata -> campur -> duduk ->
  minum/segel nasib), minum terkunci sebelum langkah 4, mundur kapan pun.
- Eksplorasi bebas: penanda bukti default MATI (tersimpan di meta), tujuan =
  jurnal samar, tanpa panah/sorotan kecuali bukti dekat (<200px) atau penanda
  dinyalakan (tombol ikon tujuan / Pengaturan / kunci G).
- Pacing: jalan 185->152 px/dtk, lapar 0.18->0.11/dtk, lentera 0.42->0.26/dtk,
  pikiran 0.08->0.05, kejar musuh 62->52 (anjing 92->78, boss 44->38),
  patroli 34->26, jarak lihat 215->190, lapar battle 1.2->0.8/giliran.
- Dipertahankan: mekanik limb badan, save/checkpoint lama (+field baru opsional),
  api hanya Pyromaniac Seq.7, lisensi pixelfx, landscape terkunci.

## Uji
- Autotest Godot headless: lihat hasil di commit (cek v16 baru termasuk switch
  kontrol, perintah, ritual terkunci, penanda, pacing, checkpoint party).
- Screenshot gameplay: qc/shot-*.png (partycontrol, ritualsteps, explore, battle).
- Belum diuji: HP fisik, rasa pacing/party di tangan Klein.
