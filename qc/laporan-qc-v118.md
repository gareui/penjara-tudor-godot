# QC v118 — Sayap Arsip Timur + Menara Sipir tuntas

Tanggal: 21 Des 2026. Persetujuan eksplisit Klein: edit/uji/ekspor/commit/
tag/push/deploy repo penjara-tudor-godot terflag siklus berikutnya mandat
sampai 22:00 WIB; fitur dilengkapi tuntas jangan asal tambah, skala makin
megah. Basis v117 live (commit b37aa76, autotest 2430).

## Yang berubah

- **Area baru**: map 56x50 → **56x62**, 12 baris baru di selatan Kanal
  Bawah tanpa menggeser koordinat lama (indeks pickup/musuh lama aman).
  Pintu utama **ARSIP TIMUR** (kolom 48) + jalan pintas **SALIN BARAT**
  (kolom 10), maze rak salin/ruang salin barat/ruang baca/**Menara
  Sipir** tenggara, papan nama, zona + cuaca debu cahaya jendela,
  battle-bg arsip, lentera gradien anti-pusing v111 dipertahankan,
  tengah layar bersih. LDtk dibangun ulang 56x62 (171 entity, 856 decor).
- **Quest Juru Arsip Timur** (`quest_arsip118` 0–5): terima/tolak
  (tolak bisa kembali, bukan permanen) → beri 1 kain → 1 perak → beri
  1 garam → 1 minyak → tumbangkan Sipir Menara → 2 perak + gear
  `sela_rantai` (atau 2 besi bila sudah punya) + pikiran Sela +8.
  Miniboss mati sebelum tahap 3 tetap bisa klaim (anti-softlock),
  klaim tidak dobel. Dialog tease Beyonder bertahap menurut bukti/
  pathway/Sequence + kehadiran Sela, tanpa menyebut Beyonder ke
  manusia biasa. Acting quest per pathway (Reader/Seer/Red Priest),
  manusia tidak dapat digestion. Jurnal Bukti memuat langkah+hadiah,
  peta shortcut salin barat, epilog varian quest + arc Sela.
- **Party Sela**: arc meja salin keluarga di ruang salin barat (ibu
  Sela menyalin nama yang dicoret; pikiran Sela +12, hero +6; tanpa
  Sela dapat kain). Order **SERANG** explore kini menambah damage
  gear loadout Sela — loadout berefek nyata di explore dan battle.
  Tidak ada companion sementara setengah jadi.
- **Musuh/miniboss**: Penjaga Arsip Timur, Anjing Rak Salin, Pemuja
  Salin, Penjaga Elite Arsip, Pemuja Elite Menara, miniboss **Sipir
  Menara** (limb kepala/torso/tangan/kaki/perisai/rantai borgol,
  spesial area "Hantaman cap segel menara" pemicu perisai, counter
  di awal battle: patahkan perisai/rantai, JAGA, RANTAI Sela).
  Loot perak/besi/kain + characteristic. Loot area: roti/minyak/
  penenang/daun/garam/besi/kain/tong/lilin/peti/kasur + bengkel fisik.
- **Evidence/dokumen/pencapaian**: bukti alternatif tahap 3 "Sisa
  ritual" di ruang baca (sudah punya → persediaan, bukan dobel);
  dokumen 21 "Daftar salin timur" + 22 "Catatan Menara Sipir"
  (23 total); pencapaian `arsip_timur` + `menara_sipir` (39 total);
  hint onboarding `arsip_timur` (13 total).
- **Save**: checkpoint v118, `quest_arsip118` tersimpan/diklem 0–5,
  batas Y posisi/companion/musuh 62 baris, choices quest/arc
  disanitasi (quest selesai tanpa choice diturunkan ke tahap 3 —
  hadiah tidak gratis dari save editan), save v117 termigrasi dan
  roster musuh baru ter-spawn dari checkpoint lama.

## Verifikasi

- Autotest headless: **AUTOTEST PASS 2515–2517 cek (dua run)** (v117: 2430).
  Termasuk BFS sayap/menara/bengkel, quest tolak→terima→kain→garam→
  klaim anti-softlock tanpa dobel, arc Sela, rak salin, bukti
  alternatif, **playthrough manusia biasa + Sela menumbangkan Sipir
  Menara** dengan bekal pemulihan tanpa potion/api (characteristic
  +1), acting quest tiga pathway Seq.9, checkpoint roundtrip +
  migrasi v117 + fuzz, audit geometri 844x390 empat shot.
- Screenshot 844x390 (`qc/v118-after/`, audit tombol oob=0 overlap=0
  semua): `shot-f118_explore118.png` (sayap + Juru Arsip + Sela),
  `shot-f118_battle118.png` (Sipir Menara, limb perisai highlight
  amber, counter terbaca), `shot-f118_dialog118.png` (quest tahap
  garam, portrait + pilihan), `shot-f118_jurnal118.png` (jurnal
  Bukti quest samping + bust party). Teks counter battle dan label
  pilihan dialog dipendekkan sesudah shot pertama terpotong.

## Batas jujur

- Juru Arsip memakai sheet petugas + tint sepia + buku salin gambar
  kode; rak/meja salin memakai art rak arsip lama — belum sheet
  khusus. Sprite tetap programmatic per pose, bukan hand-painted.
- Jurnal Bukti baris boss paling bawah mepet tombol PENGATURAN/TUTUP
  di 844x390 (warisan layout v116, quest line menambah satu baris).
- Belum diuji Klein di HP fisik; verdict analog/lentera/balance
  Sipir Menara menunggu playtest beliau. Autotest membuktikan
  logika, bukan rasa.
