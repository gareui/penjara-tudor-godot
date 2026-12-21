# QC v125 — Declutter tuntas semua layar

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v124 commit b5f0006.
Main: https://gareui.github.io/penjara-tudor-godot/?v=125

## Feedback Klein
Visual memenuhi layar banget, tidak perlu banyak notifikasi, cara elegan.
Pola dari riset v124 (antrean prioritas toast/HUD, satu kolom status,
pusat bersih) diterapkan tuntas ke SEMUA layar, bukan hanya notifikasi:
ruang napas, hierarki, satu info satu tempat, teks diet, ikon+angka,
detail di tap/tab pemiliknya.

## Audit sebelum (17 layar 844x390, qc/v125-before/)
Duplikasi terbesar: rail kiri menu (bar+madness+anggota tubuh+bust)
berulang di semua tab; panel Sela 202px + 4 tombol; label party
bertumpuk (nama+ekspresi+Lv+chip); pill tujuan kepanjangan terpotong;
Loadout 12 baris target sentuh ~21px internal; title masih "v120".

## Perubahan per layar
- Explore: HUD 150px alpha turun, madness 0 tanpa baris, maks 1 chip
  status + ringkasan; tujuan pill nama saja maks 2 segmen (hint penuh
  di Jurnal), pip bukti tetap; panel Sela 176px, tombol kendali/order
  ringkas, rantai siap = ikon amber; KAMU = berlian saja; party tanpa
  chip, teks ekspresi hanya LELAH/TAHAN, Lv.3 = bintang+kilau;
  analog r58, AKSI 100/TAS 92; zona nama saja (cuaca visual diegetik);
  msg pill 360x34 antrean prioritas + jurnal (v124 dipertahankan).
- Battle: pill pesan 54% lebar, telegraf tanpa awalan "TELEGRAF",
  status bawah "Seq.7"/"Manusia" (nama pathway di Profil/Skill),
  header Sela ikon+angka, teks slot/analog dibuang.
- Menu semua tab: rail ikon+angka (kata Madness/Lentera/Digestion/
  Spirituality di Profil), anggota tubuh hanya cedera <=60% sebaris,
  bayangan hanya Profil, tab 48px, Pengaturan/Tutup ringkas, panel
  lebih tinggi; bust party4 tetap terlihat; deskripsi baris lebih redup
  dari judul (hierarki). Loadout 12→9 baris: lepas party = ketuk dua
  kali baris anggota (ketuk lain batal), jual bahan pindah ke
  Rakit>Artefak; target sentuh baris >=28px internal. Msg menu jadi
  pill satu baris, tidak menimpa baris terakhir.
- Dialog: bust 0.30 tinggi layar, ekspresi NETRAL tanpa chip, narasi
  maks 30% layar, pilihan ringkas, dunia lebih terang bernapas.
- Skill: header poin+digestion saja (variasi acting di Jurnal);
  slot kosong tetap kosong. Buku: header akhir/dokumen/bukti + kesulitan/
  tidur. Jurnal/Item/Rakit: rail ringkas + hierarki baris.
- Profil: nama pathway sekali (detail lengkap tetap di sini).
- Pengaturan: kredit ringkas (penuh di README). Ritual: deskripsi
  hanya langkah aktif. Coin: panel lebih kecil, tanpa sublabel/instruksi
  redundan, spin tanpa teks. Ending: stat ringkas (detail Buku).
  Title: v125 (perbaiki v120 basi), slogan dibuang. Loading: panel
  ringkas, persen saja.

## Fungsi yang dijaga (autotest)
Party4 bust+order+lepas, skill kosong, pathway Reader/Seer/Red Priest,
drop/artefak + jual bahan, NPC hidup/ingatan/hubungan, luka/buntung,
props/senjata Lv, manusia→6 evidence→ritual, api hanya Pyromaniac
Seq.7 (Seq.8 ditolak, Seq.7 berfungsi), lentera gradien anti-dizzy.

## Balance/performa/save
- Balance tidak diubah; playthrough party4 vs Penjaga Hunter tuntas.
- Performa: segmen gradien radial 64/40→48/28 + gradasi panel 5→3;
  frame explore headless 63,4→21,6ms (baseline v124 di xvfb 116ms,
  sama-sama gagal ambang 50ms di lingkungan software-render ini;
  headless v125 lulus). Gradien tetap mulus, bukan cincin.
- Checkpoint v125 (ui125.ringkas), migrasi v124 declutter nyala,
  fuzz ui125 ngawur/bukan-dict disanitasi.

## Verifikasi
- Autotest PASS 2945 cek (termasuk audit geometri + target sentuh
  20 layar x 844x390 + 740x360: OOB/overlap 0, tombol kecil 0).
- Screenshot sebelum qc/v125-before/ (17 layar 844x390), sesudah
  qc/v125-after/ (17 layar 844x390 + 6 layar terpadat 740x360).
- Kontras: teks utama CREAM/IVORY di panel gelap dipertahankan;
  yang diredupkan hanya deskripsi sekunder + panel HUD alpha.
