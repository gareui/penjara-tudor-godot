# QC Penjara Tudor v29 (siklus 15 — penutup mandat)

Bug hunt dua jalur (logika gameplay + audit kejelasan UI) di atas v28.
Tanpa fitur besar baru; semua perbaikan minimal dan teruji autotest.

## Bug kritis/tinggi yang diperbaiki

1. **Multi-touch tombol basi** — dua jari sebelum frame berikutnya
   memakai daftar tombol frame yang sama: koin ritual bisa resolve
   dua kali (Sequence loncat 9→7 dengan 1 characteristic), dialog
   Provoke/Hasut/Bakar Panji yang disabled bisa dieksekusi manusia,
   characteristic bisa difarm dobel. Sekarang `_press` menginvalidasi
   `buttons` sebelum `_action`, `_resolve_coin` ber-guard fase
   (`state=="coin" and coin_phase=="result"`, sekali jalan),
   `_dialog_action` ber-guard state + Sequence di logika,
   `_choice` tidak bisa dobel, `_finish_ending` anti tercatat ganda.
2. **Mati di eksplorasi hidup lagi** — body habis (lapar/berdarah/
   infeksi tahap 3) saat musuh menyentuh: `_die()` lalu loop musuh
   tetap `_start_battle`. Sekarang loop berhenti bila state berubah,
   `_start_battle` menolak state dead/win.
3. **Musuh menempel Sela tanpa battle** — prey Sela yang tersentuh
   kini memulai battle; Sela bukan umpan kebal.
4. **Hero pengikut tersangkut** — saat mengendalikan Sela, hero
   mengikuti garis lurus tanpa pemulihan. Sekarang stuck-detection
   1,1 detik + tertinggal >560px dipulihkan ke dekat Sela.
   Ending berdua mensyaratkan Sela benar-benar sampai gerbang
   (pesan jelas bila belum), bukan teleport cerita.
5. **Order SERANG tersangkut tembok + Sela teleport battle** —
   SERANG yang tidak bisa menjangkau menyerah kembali IKUT dengan
   pesan; `sela_in_battle` mensyaratkan jarak <420px (atau sedang
   dikendalikan), Sela tertinggal jauh tidak muncul tiba-tiba.
6. **Patroli membeku permanen** — musuh >190px dari home kini boleh
   melangkah pulang (langkah diterima bila mendekati home).
7. **Item penuh terbuang + giliran hilang** — roti/daging saat
   kenyang, penenang saat jernih, minyak/kain/daun saat efek penuh,
   jebakan tanpa musuh: ditolak tanpa konsumsi/giliran, pesan jelas.
8. **Softlock bahan potion** — bukti bahan didapat tetapi flag
   `bahan=false` di save rusak/migrasi kini dipulihkan saat load;
   pesan altar menyebut syarat yang benar-benar kurang.
9. **Sanitasi save** — `best_seq`/`best` disanitasi tipe, FileAccess
   null dicek, roster checkpoint rusak tidak lagi menghilangkan
   boss Kepala Penjara/Gema Alista yang belum mati (di-spawn ulang),
   fallback posisi Sela mencari titik yang bisa ditapaki.

Setup autotest lama yang memanggil `_dialog_action`/`_resolve_coin`
tanpa state/fase realistis diperbaiki meniru jalur pemain asli;
guard tidak dilemahkan.

## Kejelasan UI (audit screenshot 844×390)

- Tombol party "TUKAR" → **KENDALIKAN SELA / KENDALIKAN HERO**
  selebar panel berikon companion, perintah IKUT/TUNGGU/SERANG
  sebaris di bawahnya. Penanda **KAMU** + berlian amber di atas
  sprite yang sedang dikendalikan di dunia.
- Label target anggota tubuh bergaris penghubung ke lingkaran
  sasaran; titik anggota lain diperbesar (r7→r10, arc 13→18).
- Chip status musuh berteks satu kata (gentar/hasut/tertipu/
  provokasi/terikat/berdarah), bukan ikon saja.
- Toggle penanda bukti di banner jurnal berlabel "penanda"
  (default tetap mati — tidak dituntun terus).
- Title: MULAI → **RUN BARU**, RUN BARU+ → **NG+ SIKLUS n**
  (terkunci: "NG+ (tamat dulu)").
- HUD explore: angka muncul hanya saat kritis (<30% / madness ≥60),
  diet teks dipertahankan.

## Bukti run

- `AUTOTEST PASS 1105 cek` (v28: 1089–1091, jumlah cek matriks acak
  bervariasi antar-run), termasuk 16 cek v29 baru: multi-touch koin,
  guard dialog Sequence, mati tidak masuk battle, sentuh Sela =
  battle, Sela jauh tidak teleport, hero pengikut dipulihkan,
  gerbang menunggu Sela, item penuh tidak terbuang, softlock bahan,
  boss/Gema spawn ulang.
- Screenshot `qc/shot-v29-{title,partycontrol,target,explore,dialog,
  ritualsteps}.png`, audit tombol oob=0 overlap=0 semua (xvfb).
- Checkpoint versi 29; checkpoint v28 ke bawah termigrasi (fixture
  v28 di autotest hijau).

## Batas jujur

- Belum playtest HP fisik Klein; rasa multi-touch, party control,
  dan pacing tetap verdict tangannya.
- Sprite/portrait prosedural per pose, bukan lukisan tangan;
  kamera utama top-down; ladder berhenti Sequence 6; satu penjara.
- Temuan rendah audit (akuntansi counter debuff saat telegraf
  dibatalkan) tidak diubah di siklus penutup agar tidak menggeser
  keseimbangan tanpa playtest.
