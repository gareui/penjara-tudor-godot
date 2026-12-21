# QC v150 — Interior per kind, frame wajah pixel, squash pegas

Siklus 7 mandat fokus sampai 07:00 WIB 22 Des 2026, persetujuan flag Klein semua siklus.
Artstyle Klein: horror dark retro dithered, palet hitam / hijau kekuningan busuk / merah darah / krem tulang, musuh besar, portrait party kecil panel bawah, UI tarot occult orisinal.

## Yang dikerjakan
- **Interior badan digambar ulang motif khas per kind** (`tools/draw_v150.py`, di dalam alpha siluet v149 — geometri/mask limb tidak berubah, piksel terang prop/tulang/emas dilindungi, wajah tidak disentuh): guard salib tabard darah+rivet, cultist lipatan jubah+mata occult, boss rusuk tulang+selempang darah, wraith streak compang, Sela wraith untaian kerudung+berlian tarot, sipir jahitan pelat+emblem kunci, isolasi quilting belah ketupat, sumur streak basah+tetes lumut, penakar koin neraca, tahanan tambalan+jahitan silang, petugas garis arsip+cap darah, pemuja lelehan lilin, tahanan2 lilitan perban diagonal, pendengar gelombang suara, anjing guratan bulu+rusuk luka; party hero kancing duster, Sela bintang gaun, Bram saku apron, Garam kristal garam. Rim-light tepi kiri + gelap dither bawah untuk volume. Piksel interior digambar ulang per kind 7.826–30.408 (qa-v150.json).
- **Wajah emosi FRAME PIXEL** `assets/art/face_v150_sheet.png` 108x56: 3 emosi (MARAH alis-V+mata merah+gigi, LUKA asimetris+darah+grimace, TAKUT mata bulat tulang+mulut-o+keringat) x 2 baris (biped/anjing taring/telinga). Runtime `_draw_face150` satu draw tekstur NEAREST menggantikan glyph vektor v149; sinkron portrait+label satu sumber `_expr148` tetap.
- **Fisika lebih hidup**: squash pegas musuh saat kena pukul (tinggi menyusut maks 16%, lebar mengembang, kaki tetap di lantai, reda sendiri) + rantai gantung environment bereaksi impact (amplitudo/frekuensi naik lalu reda); recoil+hit-stop+darah pantul-splat tetap.
- **Declutter/performa**: cap partikel impact 72→64, aksen zona 18/9→14/7, wajah satu draw tekstur (sebelumnya ~10 draw vektor), notif pill maks2, highlight terang/redup persis bentuk tanpa bulat tetap. Api hanya Pyromaniac Seq.7.
- **Checkpoint v150** menyimpan phys150, migrasi v149, fuzz phys150 disanitasi. Label versi title v150.

## Verifikasi
- Autotest **5461 cek PASS** (naik dari 5441), frame explore headless rata-rata 21,4ms (v149 22,5ms).
- Audit 33 layar 844x390 + 740x360: OOB 0, overlap 0, target sentuh kecil 0 (termasuk battle150/reader150/boss150 baru).
- Cek v150 baru: sheet wajah 108x56, frame per emosi/baris anjing beda, impuls squash+rantai+cap 64, squash memuncak lalu reda, checkpoint/migrasi/fuzz phys150.
- Screenshot qc/v150-after/: shot-battle150_844x390.png, shot-battle150_740x360.png, shot-reader150_844x390.png, shot-boss150_844x390.png; contact sheet karakter-v150.png (19 kind stance); GIF wajah-pixel-v150.gif (frame asli sheet di atas sprite); qa-v150.json.
- Visual dicek sendiri: guard salib tabard terbaca di torso terang terpilih + gigi wajah pixel MARAH; boss rusuk+selempang darah+mata TAKUT bulat sinkron label; sipir pelat+perisai terang persis+halaman Reader tanpa api; party hero kancing/Sela bintang kecil portrait tarot panel bawah; layar tidak sumpek.

## Batas jujur
- Belum diuji HP fisik Klein — mata/HP Klein QC final; rasa squash/rantai hanya bisa dinilai di HP.
- Interior v150 adalah gambar ulang motif di dalam siluet v149, bukan sheet gambar ulang penuh dari nol per kind (pose/geometri dasar tetap) dan bukan aset Gemini/ChatGPT Klein; pose samping/belakang memakai motif yang sama.
- Frame wajah pixel adalah overlay tekstur di kepala sprite (satu sheet 3 emosi), bukan frame wajah per pose di sheet karakter.
- Fisika squash/rantai ringan (pegas/pendulum), bukan rigid-body penuh.
- qa-v150.json interior_changed adalah jalan pertama; jalan kedua hanya mengubah sedikit piksel rim-light (konvergen, tidak persis idempoten).
