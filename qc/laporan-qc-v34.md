# QC v34 — overhaul visual karakter (siklus 1 mandat 21 Des 2026)

## Audit sebelum (v33)
- Semua aktor template mantel persegi sama: kepala kecil wajah tak terbaca,
  lengan menyatu torso tanpa ruang negatif, kaki blok hitam pendek,
  senjata mungil, anjing persegi panjang, wraith seperti kupu-kupu.
- Portrait vektor datar separuh torso hitam + bingkai ganda (gambar + UI).
- Outline runtime 4 salinan offset 3px = blob hitam memakan detail.
- Eksplorasi karakter kekecilan vs tile 80px; battle hero kecil.
- Bukti: qc/v34-before/ (explore/target/dialog/bossbattle/party/skilltree).

## Perubahan (tools/draw_v34.py, gambar ulang total, bukan warp)
- 15 aktor (hero, Sela, guard, guard_elite, sipir, sipir_sumur, penakar,
  prisoner, cultist, cultist_elite, boss, wraith, sela_wraith, dog,
  dog_elite) proporsi sendiri: lebar bahu 32-62, tinggi 0.92-1.10,
  bungkuk 0-9, panjang mantel beda; strip siluet qc/siluet-v34.png.
- Kepala ~20% tinggi, wajah bidang terang bawah alis gelap (mata/hidung/
  mulut), identitas: topi+syal hero, rambut panjang+bulan sabit Sela,
  epaulet+gelang kunci guard, pauldron+sash+pedang elite, helm+perisai
  sipir, helm ember+ember lumut sumur, botak+monokel+celemek+rahang ukur
  penakar, bungkuk+janggut+belenggu prisoner, topeng tulang+emblem matahari
  cultist, mahkota+topeng belah+cape boss, hood hampa mata menyala+sayap
  kabut+panji wraith, veil+rantai sela_wraith, anjing moncong/rahang
  terbuka taring/kalung duri/ekor sengat (+plat elite).
- Lengan menekuk siku keluar (ruang negatif), mantel terbuka kaki
  melangkah + bot, shading 3-4 nilai bahan kusam, lipatan+ tambalan,
  outline bakar 1px + rim amber sisi lentera; halo runtime 2px alpha 0.55.
- Animasi frame-by-frame: idle 4, jalan bawah/atas/samping 6, serangan 6
  (antisipasi-ayun-kontak-ikut-recover), jurus 6, kena 3, mati 6
  (tersentak-ambruk-berlutut-jatuh-rebah-diam, senjata terlepas).
  Strip: qc/anim-{hero,guard,boss,dog}-v34.png.
- Portrait bust tinta 20 tokoh (termasuk Bram/petugas/tahanan2/pemuja/
  garam/anjing) kepala besar, bahu berkostum, arsiran terbatas, tanpa
  bingkai gambar. qc/portrait-v34.png.
- Mask battle 12 kind dari tag bagian yang sama dengan sprite:
  alpha mask == alpha sheet persis (manifest qc/manifest-v34.json +
  autotest). Anchor target per kind diverifikasi jatuh di piksel mask
  bagiannya (qc/anchor-v34.json); _foe_geom disamakan persis _draw_battle.
- Aktor tampil +12% eksplorasi (hero/Sela 99x132), battle hero 0.34,
  musuh 0.63/dog 0.38 tinggi layar, posisi musuh digeser agar kepala
  boss bebas nameplate/pesan atas.
- Dimensi sheet/portrait/mask tidak berubah; .piskel diperbarui;
  checkpoint v34, save lama termigrasi (autotest migrasi v29 lulus).

## Tes
- Autotest headless PASS (1162-1164 cek, variasi cek kondisional acak),
  frame explore ~11,8 ms. Termasuk cek baru v34: mask alpha sejajar
  6 kind, anchor ketuk 6 anggota tepat, frame serangan beda dari idle.
- Screenshot sesudah qc/v34-after/: explore, target, dialog portrait,
  bossbattle, party, skilltree (1280x720) + explore/target/dialog
  844x390; audit tombol oob/overlap 0 semua.
- Mekanik utuh per autotest: manusia→6 bukti→Beyonder, party control,
  potion, eksplorasi bebas, api terkunci <Seq.7, skill tree, audio
  tanpa static (tidak disentuh), save/checkpoint migrasi.

## Batas jujur
- Sprite masih prosedural polygon pixel (bukan hand-painted per piksel);
  gaya lebih tegas/terbaca tapi belum sekelas pixel art manual profesional.
- Eksplorasi tetap sangat gelap (identitas lentera); hero di sel awal
  sebagian tertutup tembok muka sesuai y-sort.
- Belum playtest HP Klein (mata/tangan final tetap Klein).
- Portrait wajah masih bidang datar besar; ekspresi per dialog belum ada.

## Saran siklus berikutnya
1. Lingkungan/props menyusul bahasa karakter baru (lantai/tembok/props
   masih gaya lama, kontras karakter-latar di eksplorasi).
2. VFX jurus + telegraf musuh diselaraskan pose serangan baru.
3. Portrait ekspresi (waspada/lelah) + sprite NPC Bram/petugas/garam
   khusus (sekarang memakai sheet aktor terdekat di dunia).
