# QC v114 — Reader Polymath Seq.6 + Seer Faceless Seq.6

Tanggal: 21 Des 2026. Persetujuan eksplisit Klein: edit/uji/ekspor/commit/
tag/push/deploy repo penjara-tudor-godot terflag siklus berikutnya mandat
sampai 22:00 WIB; fitur dilengkapi tuntas, bukan asal tambah.
Basis: `research/riset-v114-polymath-faceless-seq6.md` +
`qc/laporan-qc-v112.md` + `qc/laporan-qc-v113.md`.

## Yang berubah

- **Tangga tiga jalur setara Seq.9–6**: Red Priest Hunter→Provoker→
  Pyromaniac (api)→Conspirer; Reader→Student of Ratiocination→Detective→
  **Polymath**; Seer→Clown→Magician→**Faceless**. Manusia→evidence→potion
  tetap, satu jalur per run, kata Beyonder diajarkan diegetik.
- **Ritual Seq.7→6 berbahan khas + pilihan risiko**: digestion 100% +
  1 characteristic + bahan khas (Reader 1 kain jilid arsip, Seer 1 perak
  koin), keduanya dikonsumsi. Syarat jelas di jurnal Bukti, chip + langkah
  layar ritual, objective, pesan penolakan meja arsip/timbangan/altar/
  portabel. Tempat khas aman; lingkaran portabel lentera −15, madness +8.
  Kalah Segel Nasib tetap naik, madness melonjak (diuji).
- **3 skill Seq.6 tiap jalur** di pohon 4 kolom + slot battle SP/CD/FX/
  suara yang ada (tanpa static, tanpa api):
  - Polymath (SP 58): Tiru Jurus SP9/CD3 (berat vs telegraf/terbaca),
    Ensiklopedia Hidup SP10/CD4 (pikiran +20, madness −12, tanda +
    anggota terapuh tercatat), Putusan Agung SP12/CD4 (berantai anggota
    terbaca, telegraf urung, gentar, boss dilewati bila saksi siap).
  - Faceless (SP 56): Wajah Lain SP9/CD3 (tertipu 3 giliran + berjaga,
    boss dilewati bila pertunjukan siap), Tubuh Lentur SP10/CD4 (tubuh
    +12, anggota terlemah +10, darah/infeksi surut, madness +4),
    Ramalan Pasti SP12/CD4 (koin selalu sisi lentera, sangat berat).
    Kabur battle pasti SP10 lewat wajah berganti, setara Transformasi
    Api Conspirer tanpa api.
  - Skill belum didapat kosong polos; skill lintas jalur dan api ditolak
    di `_act_skill`, bukan hanya UI (diuji dua arah).
- **Acting/digestion khas**: meniru/ensiklopedia/putusan kena + menghafal
  di cermin retak (Polymath); wajah lain/tubuh lentur/ramalan pasti +
  berlatih wajah di cermin (Faceless). Salah tetap dicerna kecil.
  Tutorial diegetik: acting guide, objective, pesan digestion penuh, dan
  teks ritual menyebut syarat + nama baru bertahap.
- **Gear Seq.6 crafting/loadout terhubung**: Jubah Arsip Polymath
  (2 kain + 1 garam; luka −22%, SP pulih lebih cepat) dan Topeng Wajah
  Lain Faceless (1 kain + 1 perak; luka −20%). Hanya jalur+Sequence-nya
  yang bisa merakit; baris equip di Loadout, baris rakit di Rakit, bust
  party terlihat di menu. Gear lintas jalur save editan gugur.
- **Boss/ending/pencapaian**: Putusan Agung/Wajah Lain melewati boss
  (kunci jatuh, boss hidup, choices tercatat). Ending ke-14 **PUTUSAN
  AGUNG** + ke-15 **WAJAH YANG TIDAK DICATAT** via gerbang, pintu air
  kanal, jalan pembuangan; Sela tidak ditinggal, panji/madness tetap
  menghakimi lebih dulu. Pencapaian Polymath/Putusan Agung/Faceless/
  Wajah yang Tidak Dicatat (35 total), hitungan ending /15 di semua layar.
- **Identitas visual Seq.6**: Polymath kerah halaman + kacamata emas +
  halaman melayang; Faceless topeng separuh wajah pucat + mata koin +
  pita emas topi — overlay sama di sprite explore/battle, bust party,
  portrait profil. FX halaman/putusan + koin/wajah dari bahasa v112/v113.
  Lentera gradien nyaman v111 dipertahankan. Poles dari screenshot:
  label skill pendek di HP tidak menimpa node bawah, chip ritual advance
  menampilkan tempat khas (bukan Bukti 0/6 merah), teks langkah ritual
  tidak meluber, baris ending panjang tidak bertumpuk.
- **Balance**: damage dasar Seq.6 Reader/Seer 18 (13+2+3) setara
  Conspirer; SP 58/56; poin skill penuh 11 untuk 10 node berbayar,
  pilihan nyata di 6 slot battle dari 11 skill. Bahan ritual memakai
  kain/perak yang sudah beredar, tanpa ekonomi baru.
- **Checkpoint v114**: save v113 Reader/Seer/Red Priest termigrasi utuh;
  sequence editan di bawah Seq.6 diklamp Seq.6; choices putusan/wajah
  ngawur dan gear lintas jalur disanitasi.

## Verifikasi

- Autotest penuh headless: **2348 PASS** (v113: 2288), frame explore
  headless ~18 ms. Playthrough autotest baru: Reader 9→8→7→6 (bahan
  tertahan tanpa kain, portabel berisiko madness +8, characteristic+kain
  dikonsumsi, SP 58), belajar/daftar 3 skill Polymath, Tiru Jurus vs
  telegraf, Ensiklopedia, Putusan berantai+telegraf urung, tolak skill
  Faceless+api, rakit Jubah Arsip, boss Putusan Agung, ending PUTUSAN
  AGUNG; Seer ritual timbangan aman (tanpa perak ditolak, kalah koin
  tetap Faceless SP 56), Wajah Lain/Tubuh Lentur/Ramalan Pasti, tolak
  skill Polymath+api, kabur pasti, rakit Topeng, boss Wajah Lain, ending
  WAJAH YANG TIDAK DICATAT; acting cermin dua jalur, skill kosong sebelum
  Seq.6, damage setara, checkpoint v114 + migrasi v113 tiga jalur + fuzz.
- Screenshot 844×390 di `qc/v114-after/` (audit tombol oob=0 overlap=0):
  `shot-f114_ritual114.png` (ritual Seq.6 meja arsip + kain + digestion),
  `shot-f114_skill114.png` (pohon Reader 4 kolom s.d. Polymath + bust
  Polymath/Sela + detail Putusan Agung),
  `shot-f114_battle114.png` (Faceless topeng separuh wajah + slot skill
  Seq.6 di battle),
  `shot-f114_loadout114.png` (loadout Faceless + Topeng terpasang + bust),
  `shot-f114_putusan114.png` (ending PUTUSAN AGUNG).

## Batas jujur

- Sprite/portrait masih programatik per pose; identitas Seq.6 overlay
  kerah halaman/topeng separuh wajah, bukan sheet baru.
- Belum playtest HP fisik Klein — rasa digestion Seq.6, kejelasan syarat
  bahan ritual, ukuran topeng/kerah battle menunggu verdictnya.
- Tiga jalur berhenti Seq.6 di penjara ini; Seq.5 di luar penjara.
- Judul/identitas Voice from the Other World tidak diganti.
