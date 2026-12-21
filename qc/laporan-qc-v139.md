# QC v139 — Battle/dialog terbaca XII

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v138 commit 249bcc9.
Main: https://gareui.github.io/penjara-tudor-godot/?v=139

## Audit screenshot v138 (qc/v139-before/, layar terpadat)
- Battle party4: pesan panjang dipaksa satu baris pill 38% — font
  menyusut ~13px + elipsis ("skill api tiap 4 giliran, JAGA
  memot..."), tidak terbaca di HP.
- Tag pathway pill tetap 148px: "Pyromaniac Seq" terpotong di bust,
  sedangkan "MANUSIA" pill-nya kosong lebar. Teks tag 13px.
- Boss: fase tampil dobel — pill pesan "Fase II — Tangan gerbang"
  dan nameplate "FASE II · Tangan gerbang" sekaligus.
- Nama party battle pill tetap 104px saling menimpa (Bram/Tahanan
  Baru) dan teks nama terpotong tepi pill.
- Dialog ekspresi: label pilihan polos "Terima: carikan daun pahit"
  terpotong — label tombol tanpa ikon tidak pernah menyusut.

## Perbaikan v139
- Pesan battle (`_battle_lines139`): bungkus maks 2 baris, font
  tidak di bawah 15 (pendek 1 baris font 18), pill lebar-isi maks
  44% tinggi mengikuti baris (26/44). Pill transient/spesial/
  hitung-mundur dan chip status bergeser di bawah pill pesan —
  tidak menimpa, pusat layar bersih.
- Tag pathway (`_tag_w139`): lebar-isi dengan faktor aman metrik
  font sistem, font tag 15 / counter 13, rata kanan bebas bust.
  "Pyromaniac Seq.7"/"Conspirer Seq.6" utuh; "Manusia biasa" ramping.
- Fase boss (`_fase_dedup139`, tidak peka huruf besar/kecil): baris
  fase nameplate disembunyikan + nameplate menyusut bila pesan
  battle sudah memuat fase; tampil lagi bila pesan berganti.
- Nama party battle: pill lebar-isi, tidak saling menimpa.
- Label tombol: semua label (berikon maupun polos/pilihan dialog)
  menyusut muat sel, ikon hanya digambar bila teks muat di
  sampingnya, elipsis hanya jalan terakhir.
- Seleksi limb tetap highlight mask terang terpilih + redup bagian
  lain + buntung merah gelap + satu label kecil di atas kepala,
  tanpa lingkaran/ikon melayang. Notifikasi pill antrean prioritas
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
  Hunter tuntas. Frame explore headless rata-rata ~21,0ms
  (xvfb render di mesin ini bukan jalur ukur resmi).
- Checkpoint v139 (ui139.elegan), migrasi v138 audit nyala,
  fuzz ui139 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 4240 cek (termasuk wrap pesan battle 844/740,
  tag lebar-isi, fase dedup dua arah, audit geometri + target
  sentuh 20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v139-before/ (11 layar v138: party/luka/
  ekspresi/senjata/boss/party-battle 844x390 + party/luka/
  senjata/boss/party-battle 740x360), sesudah qc/v139-after/
  (11 layar sama), dicek mata: pesan battle 2 baris terbaca utuh
  tanpa elipsis, tag "Pyromaniac Seq.7" utuh, boss fase hanya di
  pill pesan + nameplate ramping, luka pill transient di bawah
  pesan 2 baris tidak menimpa, pilihan dialog utuh, party4 lega,
  pusat layar bersih.
- Batas jujur: sprite/portrait tetap programmatic per pose; roda
  besar Bram adalah prop sprite-nya, bukan UI; belum diuji HP
  fisik Klein; pesan battle sangat panjang tetap elipsis di baris
  kedua pada font 15 (tidak menyusut lebih kecil demi keterbacaan).
