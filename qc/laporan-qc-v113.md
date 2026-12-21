# QC v113 — Seer playable + integrasi megah penutup (siklus 80)

Tanggal: 21 Des 2026. Persetujuan Klein repo terflag v111–v113 siklus 78–80 sampai 22:00 WIB.
Basis: `research/riset-v111-pathway-fondasi.md` + `qc/laporan-qc-v112.md`.

## Yang berubah

- **Pilihan jalur ketiga jelas di ritual potion**: bila jejak di Kanal Bawah
  ditemukan (`choices.jalur_lain=jejak`) dan koin perak kanal diambil dari air
  (interaksi kedua di prop jejak, `choices.koin_kanal=diambil`, perak +1),
  layar ritual menampilkan kartu jalur yang syaratnya terpenuhi saja:
  **ALTAR Hunter** (berburu, api nanti) vs **ARSIP Reader** (tanpa api) vs
  **TIMBANG Seer** (koin nasib). Satu jalur per run. Karakter tetap mulai
  manusia biasa, kata Beyonder baru diajarkan diegetik saat potion diminum.
- **Seer Seq.9 → Clown Seq.8 → Magician Seq.7** playable penuh. Ritual +
  advance di **timbangan nasib** yang sudah ada (Sumur Vertikal) dengan koin
  kanal; advance berhenti Seq.7. SP 28/36/46.
- **Pohon skill Seer sendiri** (8 node, 3 kolom tangga): Ramalan, Lempar Koin,
  Intuisi, Pengalihan, Langkah Licin, Senyum Badut, Tukar Tempat, Kertas
  Pengganti. Terdaftar di menu Skill + slot battle yang sama. Node belum
  didapat tetap kosong polos. Skill jalur lain ditolak di `_act_skill`, bukan
  hanya UI. **Tanpa api sama sekali**: skill/dialog/efek/bara api digate Red
  Priest; Provoke/Hasut/Bakar Panji tersembunyi untuk Seer, diganti opsi
  dialog **Pertunjukan** (Bram/Petugas).
- **Koin nasib mekanik inti yang terbaca**: Lempar Koin mengumumkan
  KEPALA lentera (serangan berat x1,6) atau EKOR gerhana padam (ringan x0,7,
  madness +3) sebelum sasaran dipilih — bukan judi buta. Ramalan menandai
  anggota pemicu telegraf dan terbukti saat telegraf benar datang. Pengalihan
  menanam bayangan, Langkah Licin menghindari serangan nasib, Tukar Tempat
  bertukar dengan bayangan/Sela, Kertas Pengganti menahan serangan
  nasib/pukulan mematikan sekali.
- **Digestion tebakan/pertunjukan yang terbukti**: ramalan/koin kena,
  pengalihan umpan, langkah licin, pertunjukan timbangan (sekali per tidur),
  dialog pertunjukan, koin dunia (battle/loot/jebakan/tidur) benar mencerna
  penuh dan salah tetap dicerna kecil — menanggung salahnya. Acting
  Hunter/api tidak mencerna Seer (guard `_acting`). Bukan membunuh.
- **Ending PERTUNJUKAN TERAKHIR** (ending ke-13): Magician Seq.7 +
  pertunjukan tercatat (Bram/Petugas/boss) atau urusan timbangan beres.
  Tercapai via gerbang, pintu air kanal, dan jalan pembuangan; Sela tidak
  ditinggal. Boss bisa dilewati Tukar Tempat bila pertunjukan siap (kunci
  jatuh, boss tidak dibunuh). Pencapaian baru: Pelempar Koin +
  Pertunjukan Terakhir (31 total).
- **Identitas visual Seer**: topi tinggi robek + koin rantai di sprite
  explore, sprite battle, bust party menu, portrait profil; label
  menu/profil/loadout pathway-aware (koin kanal/topi tinggi robek, bukan
  perangkap Hunter); FX koin berputar + kertas melayang + bayangan penonton,
  tanpa api. Lentera gradien anti-pusing v111 dipertahankan. Menu
  Loadout/Skill/Rakit tetap terpisah, bust party terlihat.
- **Integrasi tiga pathway satu game besar**: registry PATHWAYS111 tiga
  jalur playable, ritual satu layar kartu, jurnal/bukti/loadout/crafting/
  party/boss/ending bersama, objective/acting guide per jalur, epilog per
  jalur, hitungan ending /13 di semua layar.
- **Checkpoint v113**: `pathway=seer` tersimpan. Save v112 Red Priest/Reader
  termigrasi utuh (api/simpulan tidak regresi); Seer Seq.6 editan diklamp
  Magician Seq.7; learned campuran jalur lain dan choices
  koin_kanal/pertunjukan ngawur disanitasi.
- Bug hunt: topi Seer tidak melayang di battle, sisa hitungan ending /12
  dibersihkan, teks indra Hunter tidak terbaca Seer/Reader, Langkah Licin
  tidak memakai sfx api, pengalihan Seer mencerna lewat key Seer bukan
  Conspirer.

## Verifikasi

- Autotest penuh: **2288 PASS** (v112: 2248), frame explore headless ~23 ms.
  Cek baru v113: eligibility jejak+koin kanal, ambil koin dari prop, ritual
  timbangan jadi Seer, slot tanpa api, pohon aktif Seer saja, tolak skill
  api+Reader, Ramalan/Lempar Koin terbaca+kena, acting Hunter tidak
  mencerna, Pengalihan umpan, Langkah Licin hindari serangan nasib, Kertas
  Pengganti tahan telegraf + pukulan mematikan, Tukar Tempat lewati boss,
  ending PERTUNJUKAN TERAKHIR, advance 9→8→7 berhenti, digestion timbangan,
  checkpoint Seer roundtrip, migrasi v112 Reader/Red Priest, menu terpisah
  + bust, 31 pencapaian.
- Screenshot 844×390 di `qc/v113-after/` (audit tombol oob=0 overlap=0 semua):
  `shot-f113_ritual113.png` (tiga kartu jalur, Seer terpilih),
  `shot-f113_skill113.png` (pohon Seer + bust Clown/Sela, kolom Magician kosong),
  `shot-f113_battle113.png` (slot skill Seer di battle, topi+koin rantai terbaca),
  `shot-f113_loadout113.png` (loadout Magician + bust party),
  `shot-f113_pertunjukan113.png` (ending PERTUNJUKAN TERAKHIR).

## Batas jujur

- Sprite/portrait masih programatik per pose; identitas Seer berupa overlay
  topi tinggi robek + koin rantai, bukan sheet baru.
- Belum playtest HP fisik Klein — mata/telinga/HP Klein penilai akhir (rasa
  digestion Seer, kejelasan tiga kartu jalur, ukuran topi battle).
- Seer/Reader berhenti Seq.7 di penjara ini; tangga lanjut di luar penjara.
- Judul/identitas Voice from the Other World tidak diganti.
