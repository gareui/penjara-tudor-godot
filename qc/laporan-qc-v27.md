# QC Penjara Tudor v27 (siklus 13 — bug hunt acak + poles terlemah)

Riset: `research/riset-v27-fnh-lotm-acak.md` (FnH guard/anggota penyerang/
hunger-mind party/permadeath pengetahuan; LOTM Hunter lingkungan, Provoker
tepat sasaran, Pyromaniac api=deterensi+jebakan, api terkunci <Seq.7).
Tidak ada sistem baru.

## Matriks playthrough acak (baru, di autotest)
- 36 run: kesulitan SANTAI/TUDOR/HANGUS × Run Baru+ 0/1/3/5 × seed
  27013/7/99991. Hero Seq.9/8/7/6 bergantian, Sela party separuh run,
  musuh penjaga/pemuja/anjing/sipir/elite/boss bergantian.
- Koin Segel Nasib JUJUR (pilihan acak, menang/kalah apa adanya — beda
  dari playthrough v26 yang koinnya dimenangkan deterministik), anggota
  sasaran acak (bias torso + anggota pemicu telegraf), JAGA vs potong
  anggota pemicu acak, perintah Sela acak (rantai/jaga/tunggu/roti),
  makan roti saat tubuh rendah.
- Hasil: 36/36 terminasi <160 giliran, state akhir explore/dead, HP
  anggota musuh 0..max tanpa NaN, item 0..99, tubuh/lapar/pikiran/madness
  dalam rentang. Musuh tumbang 25/36, hero mati 11/36 — kematian
  terpusat di boss NG≥1 (target acak memang tidak efisien; NG0 semua
  kesulitan boss tumbang). Kalah di HANGUS/NG tinggi itu sah, bukan bug.
- Tiap run yang hidup: checkpoint round-trip — kesulitan/NG/Sequence
  pulih persis walau diubah sebelum load, jumlah musuh + damage musuh
  pertama persis (tanpa skala ganda). Run yang mati: checkpoint bersih
  (permadeath), pengetahuan meta tetap.

## Bug nyata ditemukan & diperbaiki
Sisa kelas crash v26 (`bool("ya")` tidak ada di GDScript) masih ada di
jalur save lain:
- `foes` checkpoint: `alive`/`elite`/`bleeding` bertipe string crash
  saat LANJUT → `_bool()` aman-tipe (alive default true).
- Meta: `ng_unlocked`/`guide_on` string crash saat boot → `_bool()`;
  `docs_known`/`evidence_known` string crash di `int()` layar Buku →
  disanitasi `_int()`; `hints_on`/`vibrate_on` disanitasi `_bool()`.
- Fuzz baru di autotest: checkpoint foes bool-string + dmg/limb rusak
  tidak crash.

## Poles terlemah dari screenshot final v26 (844×390 teks kecil)
- Sublabel tombol lingkaran AKSI/TAS ("dekat"/"menu", juga "segel nasib"
  dll) dulu di c+46 dengan radius 52–56 → terpotong lengkung lingkaran.
  Blok ikon/label/sublabel dinaikkan, sublabel mengecil mengikuti lebar
  chord lingkaran pada ketinggiannya. Terbukti di `qc/shot-v27-explore.png`.
- Baris equipment profil: ikon 34px tetap tidak diskala `k` sehingga di
  layar pendek menabrak teks/ikon berikut → ikon+font diskala `k`, jarak
  dari lebar teks asli. Terbukti di `qc/shot-v27-profile.png`.
- Label versi title v26→v27; checkpoint versi 27 (v26 ke bawah termigrasi).

## Bukti run
- `AUTOTEST PASS 1078 cek` (v26: 988), frame explore rata-rata ~9–10 ms
  headless, `V27 MATRIKS runs=36 foe_tumbang=25 hero_mati=11`.
- Screenshot 844×390 teks kecil: `qc/shot-v27-{title,explore,profile,
  target,dialog,labirin}.png`, audit tombol oob=0 overlap=0 semua
  (xvfb; `--headless` murni menggantung di capture viewport).

## Batas jujur
- Matriks acak adalah battle gauntlet per kombinasi, bukan 36 playthrough
  penuh fresh→ending (itu tetap satu run v26 seed tetap). Target acak
  bukan pemain manusia; angka mati boss NG≥1 tidak membuktikan balance
  untuk Klein.
- Sprite/portrait prosedural per pose, bukan lukisan tangan; kamera utama
  top-down, ruang isometrik skill hanya scene QC.
- Ladder berhenti Seq.6; satu penjara; verdict HP fisik Klein tetap
  penentu rasa/gerak (BELUM DIUJI di perangkat fisik).
