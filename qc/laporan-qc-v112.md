# QC v112 — Reader playable (siklus 79)

Tanggal: 21 Des 2026. Persetujuan Klein repo terflag v111–v113 siklus 78–80 sampai 22:00 WIB.
Basis: `research/riset-v111-pathway-fondasi.md` + `qc/laporan-qc-v111.md`.

## Yang berubah

- **Pilihan jalur jelas di ritual potion**: bila jejak buku basah di Kanal Bawah
  (`choices.jalur_lain=jejak`) dan daftar arsip sitaan terbaca (`choices.arsip=daftar`,
  dari meja sita/rak arsip/dokumen daftar tahanan/meja arsip), layar ritual menampilkan
  dua kartu: **ALTAR — Hunter** (berburu, api nanti) vs **MEJA ARSIP — Reader**
  (baca jejak, tanpa api). Tanpa syarat itu kartu Reader tidak tampil; hanya petunjuk
  samar. Satu jalur per run. Karakter tetap mulai manusia biasa, kata Beyonder baru
  diajarkan diegetik saat potion diminum.
- **Reader Seq.9 → Student of Ratiocination Seq.8 → Detective Seq.7** playable penuh.
  Ritual + advance di prop baru **meja arsip sitaan** (ruang sita, daftar nama +
  kacamata rantai). Advance berhenti Seq.7 (tidak ke Seq.6). SP 30/38/48.
- **Pohon skill Reader sendiri** (8 node, 3 kolom tangga): Baca Jejak, Tanda Bukti,
  Ingatan Arsip, Simpulan, Bukti Kuat, Bantahan, Rekonstruksi, Nama Utuh. Terdaftar
  di menu Skill + slot battle yang sama. Node belum didapat tetap kosong polos.
  Skill jalur lain ditolak di `_act_skill`, bukan hanya UI. **Tanpa api sama sekali**:
  skill/dialog/efek/bara api digate Red Priest; Provoke/Hasut/Bakar Panji tersembunyi
  untuk Reader, diganti opsi dialog **Simpulan** (Bram/Petugas).
- **Digestion simpulan bukti**: dokumen baru, papan nama, simpulan meja arsip
  (sekali per tidur), dialog simpulan, skill battle yang kena. Acting Hunter/api
  tidak mencerna Reader (guard `_acting`). Bukan membunuh.
- **Mekanik battle Reader**: Baca Jejak menandai anggota pemicu telegraf/terapuh;
  Simpulan menumpuk berurutan ke anggota sama; Tanda Bukti +15% damage; Bukti Kuat
  membatalkan telegraf aktif atau menyiapkan pembatalan telegraf/spesial berikutnya
  sekali; Bantahan menggentarkan; Rekonstruksi berantai 40% ke maks 3 anggota
  terbaca; Nama Utuh memulihkan pikiran/madness dan — bila saksi siap — melewati
  boss dengan bukti (kunci jatuh, boss tidak dibunuh).
- **Ending SAKSI NAMA UTUH** (ending ke-12): Detective Seq.7 + dokumen ≥8 +
  nama tertulis di papan (atau dokumen ≥14). Tercapai via gerbang, pintu air kanal,
  dan jalan pembuangan. Pencapaian baru: Pembaca Jejak + Saksi Nama Utuh (29 total).
- **Identitas visual Reader**: kacamata rantai + buku rantai di sprite explore,
  sprite battle, bust party menu, portrait profil; label menu/profil/loadout
  pathway-aware (buku rantai/kacamata rantai, bukan perangkap Hunter); FX skill
  halaman simpulan + cincin mata/buku, tanpa api. Lentera gradien anti-pusing v111
  dipertahankan. Menu Loadout/Skill/Rakit tetap terpisah, bust party terlihat.
- **Checkpoint v112**: `pathway` tersimpan. Save lama Beyonder tanpa pathway
  termigrasi Red Priest (api utuh); manusia tetap manusia; pathway rusak/Seer,
  Reader Seq.6 editan, learned campuran jalur lain, choices jalur/arsip ngawur
  disanitasi. Seer tetap fondasi jejak untuk v113, tidak setengah playable.
- Bug hunt: pathway kosong+Beyonder = Red Priest efektif (test lama/manual tetap
  jalan), meja arsip dipindah ke tile bebas terjangkau, teks tungku/lilin Pyromaniac
  tidak terbaca Reader, objective advance Reader menunjuk meja arsip, epilog ending
  panjang tidak lagi menabrak tombol Kembali, label bust "Student" tidak kepotong.

## Verifikasi

- Autotest penuh: **2248 PASS** (v111: 2209), frame explore headless ~21,5 ms.
  Cek baru v112: eligibility jejak+arsip, ritual Reader, slot tanpa api, pohon aktif
  Reader saja, Baca Jejak/Simpulan/Bukti Kuat/Rekonstruksi/Nama Utuh boss, digestion
  dokumen/meja arsip vs acting Hunter, advance 9→8→7 berhenti, ending SAKSI,
  migrasi v111→Red Priest, roundtrip Reader, sanitasi save rusak/Seer, Red Priest
  api tidak regresi, menu terpisah + bust.
- Screenshot 844×390 di `qc/v112-after/` (audit tombol oob=0 overlap=0 semua):
  `shot-f112_ritual112.png` (kartu pilihan jalur, Reader terpilih),
  `shot-f112_skill112.png` (pohon Reader + bust Student/Sela, node Seq.7 kosong),
  `shot-f112_battle112.png` (slot skill Reader di battle, kacamata+buku terbaca),
  `shot-f112_loadout112.png` (loadout Detective + bust party),
  `shot-f112_saksi112.png` (ending SAKSI NAMA UTUH, akhir 3/12).

## Batas jujur

- Sprite/portrait masih programatik per pose; identitas Reader berupa overlay
  kacamata rantai + buku rantai, bukan sheet baru.
- Belum playtest HP fisik Klein — mata/telinga/HP Klein penilai akhir (rasa
  digestion Reader, kejelasan pilihan jalur, ukuran kacamata battle).
- Seer belum playable (fondasi v113 sesuai rencana). Reader berhenti Seq.7 di
  penjara ini; tangga lanjut di luar penjara.
- Judul/identitas Voice from the Other World tidak diganti.
