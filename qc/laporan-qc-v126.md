# QC v126 — Polish elegan + dunia hidup + balance

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v125 commit 7ba05e4.
Main: https://gareui.github.io/penjara-tudor-godot/?v=126

## Audit screenshot v125 (qc/v126-before/, layar terpadat)
- Explore party4: pill tujuan terpotong pip bukti ("sel tempat kau
  bangun menyin…"), nama party menimpa sprite, teks TAHAN/Lv3 IKUT/
  Lv3 SERANG bertumpuk di badan, hujan memenuhi layar.
- Battle luka: tag MANUSIA + counter dua pill terpisah, teks BUNTUNG/
  TAKUT kecil di badan, pesan meluber pill.
- Loadout: pill msg menimpa baris terakhir. Dialog: pilihan melayang
  jauh dari narasi.

## Perubahan v126
- Explore: tujuan HUD satu segmen maks 24 karakter (hint penuh tetap
  di Jurnal), pip bukti rapat; nama party di atas kepala beralas gelap
  tipis, bar HP hanya saat luka, morale >=70 terbaca dari ring amber
  tipis di kaki (diegetik, tanpa teks); ekspresi TAHAN/LELAH, Lv/order,
  BUNTUNG, TAKUT jadi ikon saja (bintang Lv + ikon order + alis +
  gore di badan tetap; detail di Loadout/Profil); tombol order Sela
  sama lebar (SERANG utuh); cuaca diegetik 42→26 partikel, tetes
  lebih tipis — pusat bersih, dunia tetap hidup.
- Battle: tag tipe (MANUSIA/MONSTER/BEYONDER) + counter pathway satu
  pill dua baris di samping bust; satu transient satu waktu
  (hint > telegraf > spesial/hitung mundur, tidak bertumpuk); pesan
  battle elipsis di dalam pill; gore buntung ring gelap + tetes
  ringkas, terbaca tanpa teks besar.
- Menu: ruang baris mencadangkan tempat pill msg — msg tidak lagi
  menimpa baris terakhir. Dialog: pilihan lebih rapat di kanan,
  menempel di atas label pembicara/narasi.
- Notifikasi tetap pill kecil antrean prioritas maks 3 + dedup +
  jurnal Catatan Terakhir; ambient NPC/party diegetik.
- Title v126.

## Fungsi yang dijaga (autotest)
Manusia→6 evidence→ritual, api hanya Pyromaniac Seq.7 (Seq.8
ditolak, Seq.7 berfungsi), skill kosong tetap kosong, bust party4,
NPC ingatan/hubungan/interaksi, party morale/formasi/skill/loadout,
musuh pathway skill/drop artefak, skill luar battle, props
rantai/tong/peti, pisau/pistol/senapan, monster/non-monster,
luka/buntung, lentera gradien anti-dizzy nyaman.

## Balance/performa/save
- Balance tidak diubah; playthrough party4 morale 78 vs Penjaga
  Hunter tuntas. Frame explore headless rata-rata 23,8ms.
- Checkpoint v126 (ui126.elegan), migrasi v125 polish nyala,
  fuzz ui126 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 2999 cek (termasuk audit geometri + target sentuh
  11 layar terpadat x 844x390 + 740x360: OOB/overlap 0, kecil 0;
  audit shot xvfb OOB/overlap 0).
- Screenshot sebelum qc/v126-before/ (6 layar v125), sesudah
  qc/v126-after/ (party/luka/ekspresi/senjata 844x390 +
  party/luka/senjata 740x360).
- Batas jujur: sprite/portrait tetap programmatic per pose; belum
  diuji HP fisik Klein; analog battle target tetap tampil (alat
  bidik limb, disengaja).
