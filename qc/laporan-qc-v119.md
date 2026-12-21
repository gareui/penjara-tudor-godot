# QC v119 — Audio + Acting/Digestion + NG+ + Ending Gallery tuntas

Tanggal: 21 Des 2026. Persetujuan eksplisit Klein: edit/uji/ekspor/commit/
tag/push/deploy repo penjara-tudor-godot terflag siklus berikutnya mandat
sampai 22:00 WIB; fitur dilengkapi tuntas jangan asal tambah.
Basis v118 live (commit 9e1d281, autotest 2513–2517).

## Yang berubah

- **Audio adaptif**: satu sumber kebenaran `_audio_desired119` —
  title/prolog/intro/win/dead = `ambient_title`, menu/Pengaturan =
  `menu_loop` baru, ritual/koin = `ritual_loop` baru, battle =
  `battle_loop`, boss/miniboss = `boss_loop`, eksplorasi per zona:
  kanal/cuci/sumur/pembuangan/timbang = `ambient_kanal` baru,
  arsip/sita/doa/kapel = `ambient_arsip` baru, menara/gerbang/altar/
  jeruji = `ambient_menara` baru, sisanya `ambient_dungeon`.
  Dialog/dokumen mempertahankan loop dunia dengan ducking −7 dB,
  menu −3 dB, tanpa restart. Lapisan tension: boss fase III/telegraf/
  tubuh kritis paling keras, battle sedang, ritual langkah akhir dan
  eksplorasi berbahaya (lentera tipis/madness/lapar) tipis, aman =
  senyap. Volume musik bisu tetap mengingat loop; dinaikkan lagi
  langsung hidup. Bunyi uji Pengaturan memakai level baru.
- **SFX orisinal** (`tools/make_audio_v119.py`, sintesis osilator +
  noise lowpass bertingkat, bukan static): 5 loop + 13 SFX —
  Reader kertas/cap, Seer kartu/topeng/koin, Conspirer bisik,
  api hanya skill api Red Priest Seq.7+, loadout equip, crafting
  bengkel palu vs racik aduk, quest selesai, digestion milestone,
  lonceng ritual, halaman galeri, lonceng NG+. Mapping skill tiga
  pathway di `_skill_sfx119` dipakai semua `_act_skill`.
  Anti-tumpuk: cooldown nama sama 110 ms (langkah 170 ms), maks 4
  bunyi bersama, bunyi penting boleh mengambil slot tertua, pitch
  audio memakai RNG terpisah (tidak menggeser RNG gameplay/fight).
- **Audit spektrum/level**: `tools/audit_audio_v22.py` atas 41 file —
  **LULUS** tanpa static/clipping/seam kasar/DC. Loop baru RMS
  −24…−26 dB sejajar loop lama, peak ≤0,27, flatness ≤0,002,
  HF ≤0,02%, seam ≤0,003. SFX baru peak ≤0,72, flatness ≤0,006
  (ambang static 0,30). Iterasi pertama 7 SFX noise ditolak audit
  (flatness 0,35–0,56) lalu diperbaiki lowpass bertingkat + tonal.
- **Acting/digestion tuntas**: registry `ACTING119` 4 aksi
  non-combat+combat per pathway per Sequence 9–6 (48 baris), jurnal
  Bukti menampilkan digestion % + variasi cara + saran 2 cara +
  milestone; header Skill menampilkan digestion + variasi. Log
  variasi per Sequence: cara baru +25%, pengulangan menyusut ×0,65
  berstreak, ganti Sequence = log baru. Hadiah milestone
  25/50/75/100 sekali per Sequence: SP +8, pikiran +5, madness −3
  + bunyi digestion. Tutorial diegetik `acting119` sekali.
  Crafting gear Reader/Seer kini ikut acting jalurnya (sebelumnya
  terblokir kunci). Balance terverifikasi: 12 aksi bervariasi
  rata-rata 8 dari digestion 20% (awal ritual menang koin) =
  penuh + 4 milestone; pengulangan murni jauh lebih lambat.
  Manusia tetap tidak dapat digestion; acting lintas pathway
  ditolak; api tetap hanya Pyromaniac Seq.7.
- **NG+ dan difficulty**: tombol KESULITAN di title (ganti
  SANTAI/TUDOR/HANGUS, tersimpan), intro menampilkan angka
  HP/dmg/tidur tiap kesulitan + baris NG+ (HP/dmg %, pola kedua,
  hadiah naik, resep+galeri terbawa), title menjelaskan NG+.
  Musuh HP +18%/siklus (maks 5) dmg +12%/siklus, pola telegraf
  kedua, aksi ekstra, lapar naik, boss NG+2 fase II di 75% dan
  fase III di 42% (dari 65%/32%). Hadiah bermakna: elite/miniboss/
  boss/quest selesai +1 perak, siklus 3+ tambah +1 besi, sekali
  per sumber klaim/kematian. Meta terbawa: resep, pencapaian,
  ending galeri, dokumen terbaca, bukti diingat, peta gambar,
  bekal kecil run lalu. Mulai NG+ berbunyi lonceng + hint sekali.
- **Ending gallery/Buku**: 4 halaman — AKHIR 15 (grid 3×5, yang
  didapat ikon+judul amber, yang belum siluet belah ketupat +
  `? ? ?` + tease syarat tanpa spoiler penuh), CAPAIAN 1/2
  (39 pencapaian, syarat selalu terbaca), DOKUMEN (23 judul hanya
  bila benar-benar terbaca via `docs_seen119`; hitungan lama tanpa
  indeks diakui kabur, tidak dikarang). Bust party hero+Sela tetap
  di kolom kiri, skill kosong tetap kosong, lentera tidak berubah.
- **Save**: checkpoint v119 (`acting_log119/miles/seq`), save v118
  termigrasi (acting mulai kosong), fuzz acting diklamp/dedup,
  fuzz meta galeri/pencapaian/resep/dokumen/bukti/miniboss hanya
  id dikenal dedup. Title v119 + "15 akhir · 3 pathway".

## Verifikasi

- Autotest headless: **AUTOTEST PASS 2606 cek** (v118: 2513),
  frame explore rata-rata ±19 ms. Termasuk: 18 file audio baru
  termuat, mapping SFX tiga pathway, state audio
  title/menu/ritual/kanal/arsip/menara/dungeon/battle/boss,
  tension/duck/bisu-hidup-lagi, anti-tumpuk, acting registry
  3 pathway × Seq.9–6 + jurnal, variasi/milestone/anti-grind/
  ganti-Sequence/lintas-pathway/manusia, balance 12 aksi,
  NG bonus/quest/playthrough NG+2 manusia+Sela menumbangkan elite
  berpola kedua tanpa api, fuzz galeri/meta/dokumen, dokumen
  terbaca masuk galeri, checkpoint v119 roundtrip + migrasi v118
  + fuzz acting, geometri 844x390 sembilan shot.
- Screenshot 844x390 (`qc/v119-after/`, audit tombol oob=0
  overlap=0 semua): title (NG+/kesulitan/15 akhir), buku galeri
  akhir, buku pencapaian, buku dokumen, jurnal acting Reader,
  skill Seer digestion/variasi, intro NG+ kesulitan, pengaturan
  volume, explore kanal + Sela. Layout diperbaiki sesudah shot
  pertama: baris NG+ title/intro tertutup tombol, header Buku
  menimpa tab, teks acting jurnal terpotong — ketiganya dibetulkan
  dan shot diulang.

## Batas jujur

- Audio disintesis prosedural; audit spektrum membuktikan tanpa
  static/clipping, tapi rasa/mix di speaker HP Klein belum teruji —
  verdict telinga beliau final.
- Galeri dokumen run lama sebelum v119 hanya menyimpan jumlah,
  bukan judul; judulnya kabur sampai dibaca lagi (diakui di UI).
- Teks galeri/tease di 844x390 kecil (grid padat 15 akhir);
  terbaca, tapi bukan besar. Belum diuji Klein di HP fisik.
