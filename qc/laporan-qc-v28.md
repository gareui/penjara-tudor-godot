# QC Penjara Tudor v28 (siklus 14 — riset v27 diterapkan)

Riset: `research/riset-v27-fnh-lotm-acak.md` — tiga prinsip yang di v27
baru diuji, sekarang diterapkan sebagai mekanik. Tanpa sistem baru besar.

## 1. Guard mencegah coin/limb (FnH)
- Dulu hanya JAGA hero yang menahan serangan nasib; JAGA HERO Sela
  diabaikan jalur telegraf → koin tetap dilempar, anggota hero bisa
  terpotong walau Sela berjaga di depan. Sekarang keduanya mencegah
  koin: hero utuh, atau Sela menahan dengan rantai (HP Sela
  −0,4×damage musuh, bisa tumbang karenanya).
- Status anggota yang dulu tembus JAGA ditutup: sengat ekor + gigitan
  rahang (infeksi/perdarahan), serangan pola NG+/elite (infeksi anjing
  & sipir sumur, perdarahan pola dasar), bisikan pola pemuja/gema
  separuh, guncangan lentera pola boss separuh. Damage biasa tetap
  ×0,35 saat JAGA (sudah ada).
- Bukti autotest: JAGA Sela vs telegraf (state tetap battle, bukan
  coin; anggota hero persis sama; HP Sela turun); 30 seed anjing NG+
  pola genap saat JAGA — infeksi/perdarahan tidak pernah masuk.

## 2. Provoker tepat sasaran digestion (LOTM)
- Dulu Provoke selalu +12 digestion. Sekarang `_provoke_quality()`:
  asal memancing musuh biasa segar = 3 (nyaris tidak mencerna, sesuai
  kanon), kenal target (telegraf terbaca / tubuhnya sudah dilukai /
  berdarah) = 7, yang lebih kuat (boss/miniboss/elite) = 8, keduanya
  (tepat sasaran) = 12, mengulang ke sasaran yang masih terprovokasi
  = 1. Pesan battle menjelaskan alasannya; umpan balik musuh
  terprovokasi menyerang tetap +4/giliran.
- Loop acting Provoker autotest kini menyimulasikan tepat sasaran
  (kenal target, sasaran segar) dan tetap penuh ≤8 battle.
- Provoke dialog Bram/petugas tetap 14: sasaran dikenal + rumor,
  memang tepat sasaran secara cerita.

## 3. Pyromaniac deterensi (LOTM)
- Gagak Api kena → musuh `deterred` 2 giliran (boss/elite 1): damage
  ×0,75, akurasi −0,20, kabur 55%→85%. Telegraf aktif urung karena ia
  mundur dari nyala (+4 acting deterensi) — kecuali anggota pemicunya
  hancur (jalur batal biasa). Api + jebakan terpasang: damage ×1,3
  dan musuh terikat 1 giliran dalam nyala.
- Api tetap terkunci sebelum Seq.7 (uji v26 tetap hijau).
- `deterred` tersimpan di checkpoint v28 + disanitasi fuzz tipe.

## Bug hunt lain
- Koin battle kalah vs elite dulu jatuh ke efek generik (anjing elite
  tidak menginfeksi kaki) → sekarang memakai kind dasar.
- Terikat (jebakan besi/api+jebakan) kini membatalkan telegraf,
  konsisten rantai Sela/Konspirasi/Transformasi Api.
- Skill battle + kabur saat foe kosong tidak crash; pesan "Sela
  menunggu jauh" tidak lagi tertimpa pesan battle generik.
- Uji Transformasi Api diperkuat terhadap fase perintah Sela
  (sebelumnya lolos/ gagal tergantung posisi Sela).

## Poles visual (844×390 teks kecil)
- Chip status musuh jadi kolom vertikal di sisi kiri musuh (dulu baris
  di atas kepala menabrak panel pesan/nameplate) + chip api deterensi.
- Garis bara di kaki musuh yang gentar; perisai busur JAGA hero/Sela
  terbaca terus selama berjaga (dulu hanya kilat sesaat).
- Label versi title v28 diperbesar+diterangkan: di teks kecil angka 8
  sebelumnya terbaca "v20" pada screenshot.
- Screenshot: `qc/shot-v28-{title,explore,target,deter28,dialog,
  labirin}.png`, audit tombol oob=0 overlap=0 semua (xvfb).

## Bukti run
- `AUTOTEST PASS 1091 cek` (v27: 1078), matriks acak v27 tetap
  36 run, musuh tumbang 25, hero mati 11.
- Checkpoint versi 28 (v27 ke bawah termigrasi; fuzz v27/v28 hijau).

## Batas jujur
- Angka deterensi/tepat sasaran adalah tuning meja, belum verdict
  playtest HP Klein; rasa "gentar" dan grind Provoker perlu telinga/
  tangan Klein.
- Label target anggota atas masih di torso atas musuh (kepala terbaca,
  label tidak dipindah ke kaki karena menabrak bar perintah).
- Sprite/portrait prosedural per pose; kamera utama top-down; ladder
  berhenti Seq.6; satu penjara; BELUM DIUJI di perangkat fisik.
