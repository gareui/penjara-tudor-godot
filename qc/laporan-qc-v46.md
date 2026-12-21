# QC v46 — Ruang Arang Bawah + riset/perluasan (siklus 13)

## Yang berubah
- Ruangan baru Ruang Arang Bawah diukir dari batu kosong timur Sel
  Dengar (baris 34-36, tanpa menggeser koordinat lama): pintu barat
  dari Sel Dengar, pintu timur ke Sumur Vertikal = shortcut berisiko,
  dijaga Penjaga Arang (guard skala 1,22). Zona, cuaca bara, tint
  jelaga hangat, lantai tumpukan abu/batang arang/bara, papan RUANG
  ARANG, latar battle arang (tumpukan siluet tepi + bara, tengah
  bersih). LDtk dibangun ulang dari MAP.
- Item Abu Arang (model tools/draw_v46.py + ikon vektor + Piskel):
  alat lempar pembuta battle — akurasi musuh -28% selama buta,
  serangan nasib urung untuk non-boss/elite, chip "buta abu" + awan
  abu di mata. Manusia belum ahli 1 giliran; Hunter Seq.9+ ahli
  (fieldcraft, acting memakai lingkungan) 2 giliran. Abu di koridor /
  mata sudah penuh tidak terbuang.
- Quest Pendengar tahap 3: tunjukkan abu, ia mengajarkan lempar dari
  sisi lentera (abu tidak habis, sekali, choices + epilog).
- Dokumen ke-14 Catatan arang bawah mengajarkan pengetahuan sama;
  pencapaian Arsip Lengkap jadi 14 dokumen.
- Tab Item grid 2x7 (13 item); grid item battle 10 item + KEMBALI
  geser kolom (audit overlap abu x KEMBALI ditemukan & diperbaiki).
- Riset: research/riset-v46-fnh-lotm-arang.md (FnH alat pelemah/
  shortcut berisiko, LOTM Hunter fieldcraft/jebakan; orisinal).
- Balance: abu tanpa damage, sekelas jebakan besi/garam segel sebagai
  alat sekali pakai pembuka jendela; boss/elite telegraf tidak urung.

## Bug hunt
- Parse error `_on_action` di tes baru tertangkap screenshot pertama
  (handler benar `_dialog_action`) — diperbaiki.
- RNG autotest bergeser karena musuh baru (patrol_t per musuh):
  playthrough v26 dibuat robust (tidur checkpoint memulihkan badan
  sebelum boss), assert dokumen 13->14 dan dinding timur Sel Dengar
  jadi pintu diperbarui. Matriks v27: 26/36 musuh tumbang.
- BFS spawn -> Ruang Arang -> Sumur Vertikal, denah/zona/cuaca/latar,
  3 kantong abu, quest anti-dobel, dokumen mengajarkan, abu koridor/
  mata penuh tidak terbuang, telegraf urung non-boss vs boss tahan,
  checkpoint v46 roundtrip abu+blinded + migrasi v45 tanpa abu.

## Tes
- Autotest PASS 1545 cek.
- Screenshot HP 844x390 qc/v46-after/: arang46, dialog46, battle46,
  menu46, title, skilltree38 + contact item-abu-v46 — audit semua
  oob=0 overlap=0 sesudah perbaikan grid, dilihat visual.

## Batas jujur
- Belum playtest HP fisik Klein; rasa shortcut/balance abu menunggu
  verdict. Sprite/model programmatic. Satu penjara, ladder Seq.6.
