# Laporan QC v143 — Fisika prop environment+skill + sheet kombo

- Sheet kombo PixelForge x Pixelcore (15 frame 80x112: idle, walk 12, luka, buntung) Hero/Sela/Bram/Garam terpasang explore, battle, party, NPC Bram/Garam. Siku/kepalan/prop berfisika dari sheet; varian luka/buntung mengikuti HP/luka.
- Environment: rantai pendulum bersegmen lag+kait, lentera dinding goyang+cahaya ikut, tong/peti terdorong terbatas pegas pulang, panji berkibar gelombang, riak bak/sumur, puing gravitasi-pantul, pintu ayun engsel, tali lonceng/papan/timbangan pendulum. Keadaan maks 48 prop terlihat.
- Skill: rantai lag-arc+tarik, tombak/gagak/proyektil arc gravitasi+jejak lag+puing impact, ular bara terlempar, dorong debu, area tetes jatuh, artefak/koin orbit lag. Api hanya Pyromaniac Seq.7 (Seq.8 ditolak autotest).
- Declutter/highlight limb tanpa bulat/notifikasi pill maks2 dijaga.
- Autotest: 4623 cek PASS (audit 20 layar 844x390+740x360 OOB/overlap/target kecil 0; frame explore rata-rata ~23ms headless).
- Screenshot: qc/v143-after/ (fisika explore, skill rantai, gagak api, 740x360, GIF walk kombo).
- Batas jujur: walk kombo tampak samping/depan saja (arah atas/bawah memakai frame samping/idle terbalik), fisika prop adalah simulasi sekunder ringan bukan rigid-body penuh, analog battle masih bisa menimpa sprite party paling kiri, belum diuji HP fisik Klein.
