# QC v152 — Geometri alpha samping/belakang per kind, mask sinkron, wajah per frame

Siklus 9 mandat fokus sampai 07:00 WIB 22 Des 2026, persetujuan flag Klein semua siklus.
Artstyle Klein: horror dark retro dithered, palet hitam / hijau kekuningan busuk / merah darah / krem tulang, musuh besar, portrait party kecil panel bawah, UI tarot occult orisinal.

## Yang dikerjakan
- **Geometri ALPHA samping/belakang khas per kind** (`tools/draw_v152.py`, protrusi digambar di belakang sprite + takik hem terukir; frame depan/stance tidak disentuh): samping plume menyapu+tabard runcing guard, tudung runcing ke depan+ekor jubah cultist, sayap cakar+tanduk boss, shred kabut wraith, air terjun rambut Sela wraith, lempeng perisai depan sipir, punuk bantalan isolasi, brim lebar+ember sumur, balok neraca+panci penakar, punuk+bola borgol tahanan, tas arsip petugas, halo lilin pemuja, ekor perban tahanan2, corong telinga pendengar, sengat ekor terangkat anjing; party ekor duster Hero, massa rambut Sela, bahu lempeng Bram, tudung runcing Garam. Belakang versi simetris khas (sayap dua sisi boss, brim sumur, balok penakar, corong dua sisi pendengar, tas arsip lebar petugas, dst) + takik V hem jubah compang. Alpha frame samping contoh: guard 4733→5019, sipir 5804→6572, penakar 4731→5301, pendengar 5436→5920; belakang boss 7816→8197, pendengar 5540→6897 (qa-v152.json).
- **Mask limb sinkron inkremental**: piksel alpha baru diklasifikasi v146 (special non-prop kembali ke anggota dasar ala v147), piksel terukir dihapus dari mask; mask special-persis v147 + anchor frame stance tidak disentuh (regenerasi penuh terbukti merusak anchor special — ditolak, diganti inkremental). Cover mask frame battle 94,3–96,0% (anjing 86,0%, sisa bayangan lantai/kolam), highlight terang/redup persis bentuk tanpa bulat tetap.
- **Wajah emosi PER FRAME battle** `assets/art/face_v152_sheet.png` 108x560: 3 emosi x frame 18–27 biped + frame 18–27 anjing, 60 sel hash semua beda (assert tool). Modifier per frame: stance dasar, windup alis turun, windup2 alis+urat dahi, contact gigi rapat, contact2 gigi+streak darah, recover alis naik+mulut panting, hit squint+bintang impact, hit2 mata tutup+darah menetes, death mata tutup+selubung dither, death3 mata X+selubung pekat. Runtime `_draw_face152` memilih baris dari frame sheet aktif (`_foe_battle_frame146`), sinkron portrait+label satu sumber `_expr148`.
- **Animasi/fisika/skill/environment**: stretch windup kini pegas halus menuju target pose (bukan lompat instan), impact darah/debu kena drag udara, sag rantai skill bernapas mengikuti fase, rantai environment harmonik kedua dengan lag per mata rantai.
- **Declutter/performa**: cap partikel impact 56→48, aksen zona 12/6→10/5, notif pill maks2, highlight tanpa bulat tetap. Api hanya Pyromaniac Seq.7.
- **Checkpoint v152** menyimpan phys152, migrasi v151, fuzz phys152 disanitasi. Label versi title v152.
- **Tool IDEMPOTEN terbukti**: transform jalan kedua di memori 0 piksel semua 19 kind (assert).

## Verifikasi
- Autotest **5494 cek PASS** (naik dari 5469), frame explore headless rata-rata 21,3ms (v151 20,9ms — selisih dalam noise headless).
- Audit layar 844x390 + 740x360 di autotest termasuk battle152/reader152/boss152 baru: OOB 0, overlap 0, target sentuh kecil 0; audit shot xvfb juga oob/overlap 0.
- Cek v152 baru: sheet wajah 108x560, baris frame 18/21/27 + anjing frame24 + clamp, cover mask frame contact 5 kind, cap impact 48, pegas stretch mencapai target, checkpoint/migrasi/fuzz phys152.
- Screenshot qc/v152-after/: shot-battle152_844x390.png, shot-battle152_740x360.png, shot-reader152_844x390.png, shot-boss152_844x390.png; contact sheet karakter-v152.png (19 kind depan/samping/belakang); GIF wajah-frame-v152.gif (frame 18–27 MARAH di atas sprite frame terkait); qa-v152.json.
- Visual dicek sendiri dari contact sheet + screenshot: plume merah guard dan sayap/tanduk boss terbaca di battle, lempeng perisai sipir + balok penakar + corong pendengar + sengat anjing khas dari samping, belakang lebih lebar khas per kind; layar tidak sumpek, pusat bersih.

## Batas jujur
- Belum diuji HP fisik Klein — mata/HP Klein QC final; rasa pegas stretch/drag hanya bisa dinilai di HP.
- Protrusi alpha digambar di belakang sprite lama, bukan sheet gambar ulang penuh dari nol dan bukan aset Gemini/ChatGPT Klein; sebagian bentuk samping (tudung cultist, halo pemuja) sebagian tertutup badan. Piksel tembus pandang lama di atas protrusi menjadi lebih pekat.
- Wajah per frame adalah modifier di atas basis emosi per pose v151 (depan/samping), bukan lukisan wajah unik penuh per frame; frame recover2/death2 berbagi frame sheet 23/26 dengan recover/death.
- Fisika pegas/drag/sag ringan, bukan rigid-body penuh. Cover mask anjing 86% (bayangan lantai sengaja bukan anggota).
