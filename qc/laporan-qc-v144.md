# Laporan QC v144 — Karakter semua arah + battle pose + fisika sekunder

- Sheet kombo 36 frame 80x112 (`tools/draw_v144.py`) Hero/Sela/Bram/Garam: idle-bawah, walk samping 12, luka, buntung, walk bawah 8, idle-atas, walk atas 8, windup/contact/hit/death. Rambut Sela/topi Hero-Bram/hood Garam konsisten depan-samping-belakang; siku menekuk, kepalan+prop lag pendulum; ekspresi, volume shading, gore luka/buntung.
- Explore/party/NPC memakai arah nyata (atas = punggung tanpa wajah), battle memakai pose windup/contact/hit/death, luka tetap jalan, buntung tetap stump.
- Musuh/boss/NPC: prop pendulum bersegmen (kunci/rantai/pistol, lentera lilin, rantai+hem boss, ekor anjing, belenggu, pisau) + tetes darah gravitasi.
- Skill arc-lag-impact per pathway: api hanya Pyromaniac Seq.7 (Seq.8 ditolak autotest), Reader halaman flutter, Seer koin/kabut orbit, puing gravitasi-pantul + debu impact. Poligon ekor Gagak Api diperbaiki (triangulasi).
- Environment: hoop tong + pisau tertancap, rantai kedua, pisau/pistol/palu bengkel-asah, kolam lentera napas lambat anti-pusing.
- Declutter/highlight limb tanpa bulat/notifikasi pill maks2 dijaga.
- Autotest: 4726 cek PASS (audit 20 layar 844x390+740x360 OOB/overlap/target kecil 0; frame explore headless rata-rata 22,9ms). Checkpoint v144 migrasi v143, fuzz phys144 disanitasi.
- Screenshot/GIF: qc/v144-after/ (karakter semua arah, walk 4 arah GIF, arah/battle/reader/boss 844x390, arah 740x360).
- Batas jujur: idle samping memakai frame depan (walk samping 12 frame tetap), pose battle party/hero/Sela satu frame per fase (windup/contact/hit/death, bukan 6 frame penuh), sprite musuh/boss tetap sheet lama + lapisan fisika sekunder (bukan sheet baru), fisika prop/skill simulasi sekunder ringan bukan rigid-body penuh, analog battle masih bisa menimpa sprite party paling kiri, belum diuji HP fisik Klein.
