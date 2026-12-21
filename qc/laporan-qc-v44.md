# QC v44 — Ruang Jamur Bawah + riset/balance/bug hunt (siklus 11)

## Yang berubah
- Ruangan baru Ruang Jamur Bawah diukir dari batu kosong selatan Sel
  Dengar (baris 37-38, tanpa menggeser koordinat lama): pintu dari Sel
  Dengar, terbuka ke Sumur Bawah di selatan = shortcut berisiko,
  dijaga Pemuja Jamur (cultist skala 1,28). Zona, cuaca spora, tint
  hijau, dekor rumpun lantai, papan RUANG JAMUR, latar battle jamur
  (rumpun raksasa siluet tepi + spora, tengah bersih). LDtk dibangun
  ulang dari MAP.
- Item Jamur Tudor (model tools/draw_v44.py + ikon vektor + Piskel):
  lapar +30, pikiran +6. Manusia belum tahu: 35% madness +10/
  pikiran -8 (makanan berisiko FnH). Hunter Seq.9+ selalu aman +
  acting membedakan makanan. Perut penuh: tidak dibuang.
- Quest Pendengar tahap 2: tunjukkan jamur, ia mencium dan mengajarkan
  yang aman (jamur tidak habis, sekali, choices + epilog).
- Dokumen ke-13 Catatan jamur bawah mengajarkan pengetahuan sama;
  pencapaian Arsip Lengkap jadi 13 dokumen.
- Tab Item jadi grid 2 kolom x 6 kartu (12 item, teks terbaca HP);
  grid item battle 9 item + KEMBALI muat di bar bawah (sebelumnya
  3 baris meluber di desktop).
- Riset: research/riset-v44-fnh-lotm-jamur.md (FnH makanan berisiko/
  periksa wadah, LOTM Hunter membedakan makanan; implementasi orisinal).
- Balance: 3 jamur = potensi lapar +90 di balik musuh/risiko, tidak
  menggeser ekonomi roti (+42) / daging (+72). Pemuja Jamur di antara
  pemuja biasa dan elite kapel.

## Bug hunt
- Akar flake autotest lama ditemukan: playthrough boss memakai
  seed() global yang tidak menyentuh rng game -> diganti rng.seed.
  Asersi v28 JAGA Sela diperbaiki (serangan normal memang tetap jalan
  sesudah telegraf ditahan; bukti koin tidak dilempar = state battle).
- Autotest/shot deterministik: rng.seed tetap, --seed=N untuk matriks.
- BFS spawn -> Ruang Jamur -> Sumur Bawah, denah/zona/cuaca/latar,
  pickup 3 jamur, quest anti-dobel, dokumen mengajarkan, Hunter
  aman+acting, battle/JAGA Pemuja Jamur, checkpoint v44 roundtrip +
  migrasi v43 tanpa item jamur. Semua musuh/skill/ending dari cek
  v41 tetap jalan di run yang sama.

## Tes
- Autotest PASS 1509 cek (seed default), matriks seed 1/42/777/2026
  PASS 1507-1511 cek. Matriks acak v27: 24/36 musuh tumbang.
- Frame explore headless 16,6-21,3 ms (bukan FPS HP fisik).
- Screenshot HP 844x390 qc/v44-after/: jamur44, dialog44, battle44,
  menu44, title, skilltree38 — audit semua oob=0 overlap=0, dilihat
  visual: ruangan terbaca, grid item rapi, dialog quest jelas.

## Batas jujur
- Belum playtest HP fisik Klein; rasa shortcut/balance jamur menunggu
  verdict. Sprite/model programmatic. Satu penjara, ladder Seq.6.
