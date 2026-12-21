# QC v141 — Battle satu info XIV

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v140 commit 521831a.
Main: https://gareui.github.io/penjara-tudor-godot/?v=141

## Audit screenshot v140 (qc/v141-before/, layar terpadat)
- Panel pesan battle alpha 0,58: teks di atas dinding ramai susah
  dibaca; tinggi 26/44 sempit, baris kedua mepet pill transient.
- Identitas musuh tiga tempat: nameplate boss/elite + tag pathway
  + nama di bust (mis. KEPALA PENJARA TUDOR + Conspirer Seq.6 +
  Tudor) — nama tampil dua kali.
- Label nama party4 battle sejajar (Bram/Tahanan Baru) saling
  menimpa dan menutup kepala sprite.

## Perbaikan v141
- Panel pesan battle (`_msg_panel141`): alpha 0,88, tinggi 30
  (1 baris) / 50 (2 baris), spasi baris 19, celah pill transient
  6, chip status di bawah transient (38+tinggi pesan).
- Nama bust (`_bust_name141`): disembunyikan bila nameplate
  boss/elite ada; tag pathway (info beda) dan ekspresi tetap,
  ekspresi di tengah area label bila nama dedup. Musuh biasa
  tetap bernama di bust.
- Label party battle (`_party_label_y141`): berjenjang
  selang-seling naik 22, label bersebelahan tak saling menimpa.
- Seleksi limb tetap highlight mask terang terpilih + redup
  bagian lain + buntung merah gelap + satu label kecil, tanpa
  lingkaran/ikon melayang. Notifikasi pill antrean prioritas
  maks 2 + dedup, pusat bersih (dijaga autotest).

## Fungsi yang dijaga (autotest)
Manusia→6 evidence→ritual, api hanya Pyromaniac Seq.7 (Seq.8
ditolak, Seq.7 berfungsi), skill kosong tetap kosong, bust party4
morale/formasi/skill/loadout, NPC ingatan/hubungan/interaksi/jadwal,
musuh monster/non-monster pathway skill/drop artefak, skill luar
battle, props rantai/tong/peti, pisau/pistol/senapan, luka/buntung
gore, quest/boss/pathway Seq.9-6/artefak/crafting/ending, lentera
gradien anti-dizzy nyaman, highlight limb boss+monster dari mask.

## Balance/performa/save
- Balance tidak diubah; playthrough party4 morale 88 vs Penjaga
  Hunter tuntas. Frame explore headless rata-rata ~29,6ms
  (xvfb render llvmpipe ~112-126ms di mesin ini bukan jalur ukur
  resmi; autotest resmi --headless PASS).
- Checkpoint v141 (ui141.elegan), migrasi v140 audit nyala,
  fuzz ui141 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 4427 cek (termasuk panel pesan 30/50 alpha>=0,85,
  dedup nama bust boss/elite, label party berjenjang, audit
  geometri + target sentuh 20 layar x 844x390 + 740x360:
  OOB/overlap 0, kecil 0; audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v141-before/ (11 layar v140: party/luka/
  ekspresi/senjata/boss/party-battle 844x390 + party/luka/
  senjata/boss/party-battle 740x360), sesudah qc/v141-after/
  (11 layar sama), dicek mata: panel pesan pekat terbaca, nama
  Tudor tak dobel di bust boss, label Bram/Tahanan Baru
  berjenjang, pusat layar bersih.
- Batas jujur: sprite/portrait tetap programmatic per pose; area
  label bust boss kosong bila tanpa ekspresi LELAH; belum diuji
  HP fisik Klein.
