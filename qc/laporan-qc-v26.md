# QC Penjara Tudor v26 (siklus 12 — audit final)

## Playthrough penuh fresh → ending (baru, di autotest)
- Satu run utuh lewat sistem asli, seed tetap 26012: MULAI → prolog →
  bekal senapan → bukti 1-2 dari pickup → dialog Sela di lokasinya →
  beri roti (party + bukti 3) → bukti 4-6 → battle penjaga (sasar
  tangan kanan dulu lalu torso, JAGA saat telegraf, perintah Sela tiap
  giliran; penjaga manusia tanpa characteristic) → ritual potion
  4 langkah + Segel Nasib → Hunter Seq.9 → api & provoke TERKUNCI
  terbukti ditolak tanpa mengonsumsi Spirituality → digestion acting →
  pemuja tumbang (+1 characteristic) → altar Seq.8 Provoker (provoke
  terbuka, api tetap terkunci) → sipir tumbang → altar Seq.7
  Pyromaniac → tidur checkpoint v26 → boss (Gagak Api sasar badan,
  fase topeng, tumbang = kunci gerbang) → digestion → altar Seq.6
  Conspirer → gerbang timur → ending **berdua**, tercatat di meta,
  Run Baru+ terbuka.
- Koin battle/ritual/tidur dimenangkan deterministik di tes (seperti
  siklus sebelumnya); jalur kalah koin sudah diuji siklus v21-v25.

## Audit gerbang QC skill + isu Klein
| Uji | Hasil | Bukti |
|---|---|---|
| Ruang/dialog | LULUS | screenshot dialog: bust tinta kanan, pilihan kanan di atas narasi bawah, hero+Sela terlihat di dunia |
| Siluet/identitas | LULUS (tinjauan mandiri) | strip siluet + contact sheet qc/ v17/v22/v25; massa tubuh bervariasi, bukan stick/kartun |
| HP landscape 844×390 | LULUS | 9 screenshot final teks KECIL `qc/shot-v26-*.png`, audit tombol oob=0 overlap=0; autotest audit 12 layar × teks kecil+besar |
| Warna/palet | LULUS | panel arang keunguan #201B24, pilihan hijau kelabu #34504D, teks gading |
| Animasi | LULUS | frame-by-frame 620 frame v14+, timing skill v20 di autotest |
| Sasaran anggota | LULUS | semua kind: kepala/torso/tangan-kaki kanan-kiri (anjing: kaki depan/belakang kanan-kiri) + mask ID per kind, highlight di badan |
| Progres kanon | LULUS | manusia→bukti 6/6→Seq.9→8→7 (api hanya Seq.7)→6; digestion acting; naik Seq. hanya ritual altar + characteristic |
| Audio | LULUS | `tools/audit_audio_v22.py`: 23 file tanpa static/clipping/seam |
| Cahaya | LULUS | lentera penuh 27% lebar, padam 13%, luar nyaris hitam (cek autotest) |
| Landscape | LULUS | portrait fisik tetap landscape terputar + input dipetakan; kunci asli+fullscreen hanya di Pengaturan |
| Party | LULUS | Sela trail tanpa tabrakan, bisa dikendalikan (TUKAR), perintah battle |
| Koin Segel Nasib | LULUS | KEPALA lentera / EKOR gerhana padam terbaca, taruhan tertulis |
| Ending | LULUS | 9 ending terjangkau (cek v23) + playthrough v26 sampai berdua |
| Perangkat fisik Klein | BELUM DIUJI | verdict HP Klein tetap penentu rasa/gerak |

## Perbaikan dari audit visual 844×390 teks kecil
- Label versi title masih "v24" → "v26".
- Baris syarat ritual: teks "Tubuh manusia biasa" meluber keluar panel
  (jatah lebar salah hitung) → muat slot.
- Profil: judul "Tahanan" menabrak baris tab dan subjudul menimpa
  judul → jarak diperbaiki; teks kondisi di bawah portrait terpotong
  kiri → font mengecil mengikuti lebar frame; baris equipment rapat
  agar muat.
- Label tab menu/profil mengecil di layar sempit; petunjuk target
  battle tidak lagi menimpa dpad.
- Shot dialog kini menempatkan hero di dekat Sela (lawan bicara
  terlihat di dunia, sesuai skill).

## Bug hunt terakhir
- **Bug nyata ditemukan & diperbaiki:** checkpoint rusak dengan nilai
  boolean bertipe string (mis. `"beyonder": "ya"`) membuat
  `_load_checkpoint` crash (`bool()` constructor tidak ada di
  GDScript). Helper `_bool()` aman-tipe menggantikan semua
  `bool(cp.get(...))`.
- Fuzz checkpoint rusak 3 bentuk (tipe salah, nilai ekstrem, versi
  masa depan) tidak crash dan tersanitasi; checkpoint v25 termigrasi;
  mati = checkpoint terhapus (permadeath) tetapi pengetahuan bukti +
  resep tetap.
- Checkpoint kini versi 26.

## Bukti run
- `AUTOTEST PASS 988 cek` (v25: 903), frame explore rata-rata
  ~11 ms headless.
- Screenshot final 844×390 teks kecil: `qc/shot-v26-{title,explore,
  dialog,target,party,ritualsteps,peta,labirin,profile}.png`,
  audit tombol oob=0 overlap=0 semua.

## Batas jujur
- Playthrough otomatis memakai seed tetap dan koin dimenangkan
  deterministik; bukan pengganti playtest HP fisik Klein.
- Sprite/portrait prosedural per pose, bukan lukisan tangan; ruang
  isometrik skill hanya scene QC, kamera utama tetap top-down.
- Ladder berhenti Seq.6; satu penjara; bukti bisa bebas urutan tetapi
  tetap 6 titik tetap.
