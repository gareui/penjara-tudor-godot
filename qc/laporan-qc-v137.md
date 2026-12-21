# QC v137 — Elegan tidak memenuhi layar X + battle rapi (feedback Klein)

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v136 commit 8562b2b.
Main: https://gareui.github.io/penjara-tudor-godot/?v=137

## Feedback Klein (screenshot battle)
"Berantakan banget, rapikan, jangan dikasih bulat-bulat, kasih
highlight terang/redup saat bagian tubuh diseleksi, penuh banget
sumpek."

## Battle dirapikan (inti v137)
- Dihapus semua bulat-bulat di badan musuh: lingkaran target tiap
  limb, cincin berdenyut + cincin berlawanan + busur antisipasi +
  garis + ikon warning telegraf, bracket sudut, ikon limb di titik
  sasaran, titik anggota lain, stump lingkaran + X buntung, label
  besar + garis penghubung + berlian + bar HP label.
- Seleksi limb sekarang hanya highlight dari mask ID per frame:
  bagian terpilih terang amber berdenyut persis bentuk bagian
  tubuhnya, bagian lain redup hitam, bagian buntung merah gelap.
  Satu label kecil (nama + HP) di atas kepala musuh, tanpa garis.
- Anggota pemicu telegraf: terang berdenyut kemerahan di badannya,
  tanpa cincin/ikon; teks counterplay tetap di pill transient atas.
- Chip status musuh (gentar/hasut/terikat/berdarah/dll): kolom
  ikon+teks menempel badan musuh dihapus, jadi satu baris pill
  kecil kiri atas di bawah pill transient.
- JAGA hero/Sela + LOMPAT API: busur perisai + ikon melayang
  dihapus, label teks kecil di atas kepala saja.
- Sela battle: ikon companion, bar lapar/pikiran melayang di atas
  kepala, berlian cooldown, cincin giliran dihapus — bar HP di
  kaki + label "SELA" kecil saat gilirannya.
- Ring morale/formasi di kaki party dihapus (morale/formasi tetap
  terbaca di Loadout).
- Overlay highlight dibuat dari mask 1/4 resolusi, di-cache per
  kind+seleksi+buntung; ketuk badan/dpad/analog seleksi tidak
  berubah (mask yang sama).

## Audit screenshot v136 (qc/v137-before/, layar terpadat)
- Battle luka/party4/boss: lingkaran target + ikon + label besar
  menumpuk menutup badan musuh (feedback Klein di atas).
- Teks cooldown Sela baseline +40 meluber panel tinggi 36.
- Pill notifikasi: ikon pusat +14 (bawah 23) + baseline +19
  meluber pill tinggi 22.
- Pill pesan battle: ikon chip pusat +18 (bawah 27) + baseline
  +22 meluber pill tinggi 26.
- Pill telegraf/spesial/hitung mundur tanpa clamp lebar: teks
  fit 44%/52% + 64px = sampai ~60% lebar layar.

## Perubahan elegan lain v137
- Overflow di atas diperbaiki: cooldown Sela +34 di dalam panel,
  notif ikon +11/baseline +16, pesan battle ikon +13/baseline
  +19, pill transient ter-clamp maks 46%/50% font menyusut dulu.
- Bar battle k min 0,48; bust 62x80; tag 148.
- Dialog: narasi maks 0,19 alpha 0,78; bust 0,135 (maks 110);
  pilihan 31% lebar.
- Notifikasi: durasi pill 1,9 dtk, antrean ambient maks 2 +
  dedup + prioritas utuh, sisanya jurnal Catatan Terakhir,
  pusat bersih, satu info satu tempat.
- Explore: HUD 144 bar 94, blok Sela rapat (tombol y50/80),
  tujuan maks 25% min 192 (muat 740), analog 37, AKSI 60/TAS 54.
- Menu HP: tab 34, tombol bawah 28 (target sentuh utuh, bust
  party tetap); hint pill 28 tombol LEWAT 28.
- Title v137.

## Fungsi yang dijaga (autotest)
Manusia→6 evidence→ritual, api hanya Pyromaniac Seq.7 (Seq.8
ditolak, Seq.7 berfungsi), skill kosong tetap kosong, bust party4
morale/formasi/skill/loadout, NPC ingatan/hubungan/interaksi/jadwal,
musuh monster/non-monster pathway skill/drop artefak, skill luar
battle, props rantai/tong/peti, pisau/pistol/senapan, luka/buntung
gore, quest/boss/pathway Seq.9-6/artefak/crafting/ending, lentera
gradien anti-dizzy nyaman. Highlight: overlay terang hanya limb
terpilih + redup bagian lain terverifikasi piksel, boss + dog
dari mask, cache overlay.

## Balance/performa/save
- Balance tidak diubah; playthrough party4 morale 88 vs Penjaga
  Hunter tuntas. Frame explore headless rata-rata ~21,5ms
  (xvfb render di mesin ini bukan jalur ukur resmi).
- Checkpoint v137 (ui137.elegan), migrasi v136 audit nyala,
  fuzz ui137 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 4033 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v137-before/ (11 layar v136: party/luka/
  ekspresi/senjata/boss/party-battle 844x390 + party/luka/
  senjata/boss/party-battle 740x360), sesudah qc/v137-after/
  (11 layar sama), dicek mata: tidak ada lingkaran/ikon di badan
  musuh, torso/tangan kanan terang persis bentuknya sisanya
  redup, buntung merah gelap tanpa X, satu label kecil di atas
  kepala, boss telegraf tanpa cincin, party4 lega, dunia
  bernapas.
- Batas jujur: sprite/portrait tetap programmatic per pose; roda
  besar Bram adalah prop sprite-nya, bukan UI; tetes darah gore
  kecil masih ada; belum diuji HP fisik Klein; pill notifikasi
  panjang tetap maks 53% (di bawah itu pesan party terpotong
  elipsis, terbukti autotest).
