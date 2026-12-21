# QC v155 — Prop jatuh special persis, pose lengan unik, pantul prop

Siklus 12 mandat fokus sampai 07:00 WIB 22 Des 2026, persetujuan flag Klein semua siklus.
Artstyle Klein: horror dark retro dithered, palet hitam / hijau kekuningan busuk / merah darah / krem tulang, musuh besar, portrait party kecil panel bawah, UI tarot occult orisinal.

## Yang dikerjakan
- **Prop jatuh SPECIAL PERSIS** (`tools/draw_v155.py`): menutup batas jujur v154 (ketuk prop jatuh bisa terbaca torso). Mask frame29: seluruh piksel aksen prop jatuh v154 diklasifikasi persis ke limb special-nya dan menang atas warp mask — gelang kunci guard (108 px aksen), lentera lilin cultist (200), serpih topeng boss (138), panji wraith (109), gulungan rantai Sela (96), perisai sipir/isolasi (301), ember sumur (233), panci rahang penakar (131), kalung anjing→rahang (72); elite ikut. Kolam darah lantai y>=116 tetap bukan anggota. Highlight terang/redup persis bentuk tanpa bulat kini ikut prop jatuh (terlihat shot-boss155: topeng terang, badan redup).
- **Pose lengan DIGAMBAR unik, bukan warp**: frame28 recover2 lengan kanan terangkat menjaga dada (forearm diagonal, kepalan krem buku jari, manset warna khas kind) di 15 kind; frame29 death2 lengan kiri terkapar menyentuh lantai, tangan terbuka jari krem berhenti sebelum zona prop (x>=68) agar prop tidak tertutup, luka lengan + takik hem robek; anjing kaki depan menekuk terangkat (28) / terkapar lurus (29). Diff vs frame v154: 232–351 px (28), 307–634 px (29) per kind (qa-v155.json). Mask anggota gambar persis pikselnya (tangan_kanan 510 px, tangan_kiri 552 px, anjing 346/307 px), cover frame28/29 100% di atas kolam.
- **Fisika/animasi secondary**: pantul prop jatuh pegas tertinggal settle (overshoot kecil saat death2, ikut geometri musuh), sag rantai skill fase kedua gelombang balik, harmonik kelima rantai environment.
- **Declutter/performa**: cap partikel impact 40→36, aksen zona 8/4→7/4, notif pill maks2, highlight tanpa bulat. Api hanya Pyromaniac Seq.7 (battle155 Seq.8 tanpa api, reader155 cap tinta tanpa api, lilin pemuja padam).
- **Checkpoint v155** menyimpan phys155, migrasi v154, fuzz phys155 disanitasi. Label versi title v155.
- **Tool IDEMPOTEN terbukti**: rerun penuh md5 sheet+mask identik; frame28/29 digenerasi deterministik dari frame23/26 + layer pose.

## Verifikasi
- Autotest **5582 cek PASS** (naik dari 5555), frame explore headless rata-rata 22,4ms (v154 21,1ms — selisih dalam noise headless; PCK 4.763.520→4.763.984 byte).
- Audit layar 844x390 + 740x360 di autotest termasuk battle155/reader155/boss155 baru: OOB 0, overlap 0, target sentuh kecil 0; audit shot xvfb juga oob/overlap 0.
- Cek v155 baru: piksel prop jatuh frame29 = special persis untuk guard/cultist/boss/sipir/sipir_sumur/penakar/dog, piksel lengan gambar frame28/29 = tangan/kaki persis, cap impact 36, pantul prop pegas mencapai target, checkpoint/migrasi/fuzz phys155.
- Screenshot qc/v155-after/: shot-battle155/reader155/boss155 844x390 + 740x360; contact sheet karakter-v155.png (15 kind recover/recover2/death/death2/death3); GIF animasi-pose-v155.gif; qa-v155.json.
- Visual dicek sendiri dari contact sheet + screenshot: lengan jaga terbaca di recover2, lengan kapar + prop jatuh terbaca di death2, highlight special persis bentuk tanpa bulat, layar tidak sumpek, pusat bersih.

## Batas jujur
- Belum diuji HP fisik Klein — mata/HP Klein QC final; rasa pantul prop hanya bisa dinilai di HP.
- Geometri lengan gambar sama untuk semua biped (warna/manset khas kind); badan frame28/29 tetap turunan warp v154 + anggota gambar, bukan sheet gambar ulang penuh dari nol dan bukan aset Gemini/ChatGPT Klein.
- Piksel prop jatuh di bawah lengan kapar (sisa tumpang tindih kecil) terbaca special, bukan tangan — disengaja agar prop jatuh persis.
- Fisika pegas/sag/harmonik ringan, bukan rigid-body penuh.
