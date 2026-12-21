# QC v151 — Motif samping/belakang per kind, wajah per pose, tool idempoten

Siklus 8 mandat fokus sampai 07:00 WIB 22 Des 2026, persetujuan flag Klein semua siklus.
Artstyle Klein: horror dark retro dithered, palet hitam / hijau kekuningan busuk / merah darah / krem tulang, musuh besar, portrait party kecil panel bawah, UI tarot occult orisinal.

## Yang dikerjakan
- **Motif pose samping/belakang khas per kind** (`tools/draw_v151.py`, hanya recolor piksel opak — alpha/mask limb tidak berubah): frame samping musuh (idle/walk samping + windup/contact battle) interior profil sisi jauh gelap dither + selempang diagonal + emblem bahu dekat + mata jauh tertutup massa rambut/helm (profil satu mata) + telinga/rahang; frame belakang motif depan dihapus, emblem punggung besar per kind (salib guard, mata cultist, rusuk boss, compang-V wraith, berlian Sela wraith, kunci sipir, quilt-X isolasi, tetes sumur, neraca penakar, tambalan-X tahanan, arsip petugas, lilin pemuja, perban-X tahanan2, gelombang pendengar, ridge anjing) + jahitan tulang belakang + kepala belakang massa beruntai tanpa wajah; frame depan poni/pipi dither dibakar menyatu kepala. Party selempang samping + emblem punggung (lentera Hero, bintang Sela, tali apron Bram X, kristal Garam). Piksel digambar ulang per kind 10.182–59.103 (qa-v151.json).
- **Tool IDEMPOTEN terbukti**: semua keputusan hanya dari alpha + koordinat + kind + kelas frame, tidak membaca RGB lama. Tool menjalankan transform dua kali di memori dan assert jalan kedua 0 piksel semua 19 kind; rerun eksternal penuh menghasilkan md5 sheet identik (20 berkas OK).
- **Wajah emosi per pose** `assets/art/face_v151_sheet.png` 108x112: 3 emosi x 4 baris (depan poni menyatu / samping profil satu mata+hidung+telinga / belakang tanpa wajah, emosi dari urat-keringat-darah / anjing). Runtime `_draw_face151` memilih baris dari pose battle (windup/contact/recover = samping, stance/hit/death = depan), sinkron portrait+label satu sumber `_expr148` tetap.
- **Animasi/fisika/skill/environment**: antisipasi stretch windup musuh (tinggi +3,5%, lebar −3%, kaki tetap), koin Seer flip (lebar berlian berosilasi), riak splat darah melebar di lantai; squash/recoil/hit-stop/rantai environment bereaksi impact tetap.
- **Declutter/performa**: cap partikel impact 64→56, aksen zona 14/7→12/6, dither vignette step 14→16, halo musuh 3→2 draw, notif pill maks2, highlight terang/redup persis bentuk tanpa bulat tetap. Api hanya Pyromaniac Seq.7.
- **Checkpoint v151** menyimpan phys151, migrasi v150, fuzz phys151 disanitasi. Label versi title v151.

## Verifikasi
- Autotest **5469 cek PASS** (naik dari 5461), frame explore headless rata-rata 20,9ms (v150 21,4ms).
- Audit 33 layar 844x390 + 740x360: OOB 0, overlap 0, target sentuh kecil 0 (termasuk battle151/reader151/boss151 baru).
- Cek v151 baru: sheet wajah 108x112, frame depan/samping/belakang/anjing beda baris, peta pose battle→kelas wajah, cap impact 56, checkpoint/migrasi/fuzz phys151.
- Screenshot qc/v151-after/: shot-battle151_844x390.png, shot-battle151_740x360.png, shot-reader151_844x390.png, shot-boss151_844x390.png; contact sheet karakter-v151.png (19 kind depan/samping/belakang); GIF wajah-pose-v151.gif (depan/samping/belakang x MARAH/TAKUT di atas sprite pose terkait); qa-v151.json.
- Visual dicek sendiri dari contact sheet + screenshot: samping selempang profil terbaca, belakang emblem punggung tanpa wajah (boss rusuk, sipir kunci), depan motif v150 tetap; layar tidak sumpek.

## Batas jujur
- Belum diuji HP fisik Klein — mata/HP Klein QC final; rasa stretch/riak hanya bisa dinilai di HP.
- Siluet samping/belakang masih geometri alpha yang sama (mask limb tidak diubah demi geometri ketuk = geometri gambar); yang berubah interior motif + kepala per pose, bukan sheet gambar ulang penuh dari nol dan bukan aset Gemini/ChatGPT Klein.
- Wajah per pose adalah frame tekstur per kelas pose (depan/samping/belakang), bukan frame wajah unik per frame animasi di sheet karakter; belakang hanya isyarat tetes, bukan ekspresi wajah.
- Fisika stretch/riak/koin flip ringan (pegas/osilasi), bukan rigid-body penuh.
