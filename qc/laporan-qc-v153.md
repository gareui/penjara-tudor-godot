# QC v153 — Protrusi melewati siluet, wajah unik 12 pose, fisika secondary

Siklus 10 mandat fokus sampai 07:00 WIB 22 Des 2026, persetujuan flag Klein semua siklus.
Artstyle Klein: horror dark retro dithered, palet hitam / hijau kekuningan busuk / merah darah / krem tulang, musuh besar, portrait party kecil panel bawah, UI tarot occult orisinal.

## Yang dikerjakan
- **Ujung protrusi melewati siluet, tidak tertutup badan** (`tools/draw_v153.py`): bentuk khas per kind memanjang sampai tepi frame, diklip hanya di luar alpha lama + pita tepi 3px (rim foreground krem tulang terlihat, interior/detail lama utuh — percobaan foreground penuh yang menutup interior ditolak setelah contact sheet pertama). Samping: plume+spike bahu+tabard guard, tudung runcing panjang+ekor+cakar lengan cultist, cakar sayap+tanduk boss, shred+cakar wraith, untaian rambut+bead rantai Sela wraith, tepi lempeng perisai sipir, punuk isolasi, brim+ember sumur, balok+panci neraca penakar, punuk+bola borgol tahanan, tas arsip+gesper petugas, halo lilin padam tinggi pemuja, ekor perban tahanan2, corong telinga pendengar, sengat anjing; party brim+duster Hero, rambut Sela, bahu Bram, tudung Garam. Belakang versi simetris. Alpha baru frame samping contoh: sipir +861, pemuja +756, sela_wraith +751, cultist +657, boss +555, pendengar +501, anjing +290; belakang pemuja +922, sipir +868 (qa-v153.json). Frame depan/stance tidak disentuh.
- **Mask limb sinkron inkremental** dari alpha baru (klasifikasi v146, special non-prop kembali ke anggota dasar): cover battle 94,0–95,8% (anjing 86,3%, sisa bayangan lantai), highlight terang/redup persis bentuk tanpa bulat tetap sejajar gambar termasuk ujung protrusi baru.
- **Wajah emosi unik 12 POSE** `assets/art/face_v153_sheet.png` 108x672: 3 emosi x pose stance/windup/windup2/contact/contact2/recover/recover2/hit/hit2/death/death2/death3 x biped+anjing, 72 sel hash semua beda (assert tool). recover2 kini baris sendiri (alis netral+mulut kecil+keringat), death2 baris sendiri (mata setengah+selubung+mulut miring) — tidak lagi berbagi recover/death seperti v152. Runtime `_draw_face153` memilih baris dari pose battle aktif, sinkron portrait+label satu sumber `_expr148`, fallback v152 bila phys153 mati.
- **Fisika secondary**: lean pegas musuh tertinggal kecepatan stretch/recoil (badan miring halus, anchor ikut), gelombang lag berjalan per mata rantai skill, drag sumbu naik impact (puncak semprotan darah melengkung), harmonik ketiga rantai environment.
- **Declutter/performa**: cap partikel impact 48→44, aksen zona 10/5→9/4, notif pill maks2, highlight tanpa bulat. Api hanya Pyromaniac Seq.7 (halo pemuja lilin padam krem tanpa nyala; battle153 Seq.8 tanpa api, reader153 halaman tinta tanpa api).
- **Checkpoint v153** menyimpan phys153, migrasi v152, fuzz phys153 disanitasi. Label versi title v153.
- **Tool IDEMPOTEN terbukti**: transform jalan kedua di memori 0 piksel semua 19 kind (assert).

## Verifikasi
- Autotest **5519 cek PASS** (naik dari 5494), frame explore headless rata-rata 20,1ms (v152 21,3ms — selisih dalam noise headless).
- Audit layar 844x390 + 740x360 di autotest termasuk battle153/reader153/boss153 baru: OOB 0, overlap 0, target sentuh kecil 0; audit shot xvfb juga oob/overlap 0.
- Cek v153 baru: sheet wajah 108x672, baris recover/recover2/death2 + anjing death3 + netral/pose asing, cover mask frame contact 5 kind, cap impact 44, lean pegas mencapai target, checkpoint/migrasi/fuzz phys153.
- Screenshot qc/v153-after/: shot-battle153_844x390.png, shot-battle153_740x360.png, shot-reader153_844x390.png, shot-boss153_844x390.png; contact sheet karakter-v153.png (19 kind depan/samping/belakang); GIF wajah-pose-v153.gif (12 pose MARAH di atas sprite frame terkait); qa-v153.json.
- Visual dicek sendiri dari contact sheet + screenshot: tudung cultist dan halo pemuja kini terbaca melewati siluet, tanduk/cakar boss dan lempeng sipir khas, interior badan tidak tertutup; layar tidak sumpek, pusat bersih. Shot reader153 pertama gagal (pemuja adalah NPC, bukan foe battle) — diganti sipir recover2 dan diambil ulang.

## Batas jujur
- Belum diuji HP fisik Klein — mata/HP Klein QC final; rasa lean/gelombang rantai hanya bisa dinilai di HP.
- Protrusi adalah perpanjangan bentuk di luar siluet lama + rim tepi, bukan sheet gambar ulang penuh dari nol dan bukan aset Gemini/ChatGPT Klein; sebagian bentuk samping tetap menyatu dengan badan di pangkalnya.
- Wajah 12 pose adalah modifier khas di atas basis emosi per frame v152, bukan lukisan wajah unik penuh per pose; sprite sheet musuh tetap berbagi frame recover/recover2 dan death/death2 (yang pisah hanya wajahnya).
- Fisika pegas/gelombang/drag ringan, bukan rigid-body penuh. Cover mask anjing 86% (bayangan lantai sengaja bukan anggota).
