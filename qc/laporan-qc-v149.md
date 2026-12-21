# QC v149 — Siluet baru per kind, wajah emosi di sprite, recoil pegas

Siklus 6 mandat fokus sampai 07:00 WIB 22 Des 2026, persetujuan flag Klein semua siklus.
Artstyle Klein: horror dark retro dithered, palet hitam / hijau kekuningan busuk / merah darah / krem tulang, musuh besar, portrait party kecil panel bawah, UI tarot occult orisinal.

## Yang dikerjakan
- **Siluet BARU per kind, bukan recolor** (`tools/draw_v149.py`): ekstensi bentuk khas digambar di belakang sprite lama (piksel lama utuh) — guard pauldron lebar+plume merah+tabard lurus, cultist panji punggung+jubah-A+tudung runcing, boss sayap kelelawar+tanduk bahu+mahkota duri, wraith shred sayap kabut+ekor melayang, Sela wraith rambut air terjun+gaun lonceng, sipir perisai kotak besar+papan bahu, isolasi tudung bungkuk+lengan menjuntai, sumur topi lebar basah+badan tong+hem tetes, penakar topi tinggi+balok timbang berpan lebar, tahanan punuk+compang+bola borgol, petugas topi datar+tas arsip kotak, pemuja halo duri lilin+jubah segitiga, tahanan2 ekor perban berkibar, pendengar corong telinga raksasa, anjing duri hackles+kalung duri; party hero ekor duster, Sela rambut air terjun, Bram bahu raksasa+janggut baji, Garam tudung runcing+compang. Alpha stance naik semua kind (mis. boss 5984→7842, pemuja 4015→5402, guard 4429→5395); IoU siluet stance antar-kind maks 0,802 (cultist-pemuja, sebelumnya template sama). Mask limb diperluas ke piksel siluet baru via klasifikasi v146, special persis v147 tidak berubah, highlight terang/redup persis bentuk tanpa bulat.
- **Ekspresi wajah DI SPRITE per emosi** `_face149`/`_draw_face149`: MARAH alis-V turun+mata sempit merah+gigi tulang, TAKUT alis naik+mata bulat tulang+mulut-o, LUKA alis asimetris+mata sipit+grimace+darah menetes; anjing di kepala samping. Satu sumber `_expr148` yang sama dengan portrait tarot+label, jadi wajah sprite/portrait/label selalu sinkron.
- **Battle impact**: recoil pegas teredam musuh (impuls searah pukulan, maks 34px, reda sendiri, geometri ketuk mask ikut recoil) + debu lantai menyembur; hit-stop+darah gravitasi-pantul-splat v148 tetap.
- **Skill/environment fisika**: jejak hantu berlian proyektil sepanjang arc skill; dua rantai gantung pendulum bersegmen lag per mata rantai + kait di tepi atas battle, pusat bersih. Api hanya Pyromaniac Seq.7 (Seq.8 ditolak autotest).
- **Declutter/performa**: cap partikel impact 90→72, aksen zona separuh saat hit-stop, notif pill maks2, nama/bar party hanya saat luka/serang tetap.
- **Checkpoint v149** menyimpan phys149, migrasi v148, fuzz phys149 disanitasi. Label versi title v149.

## Verifikasi
- Autotest **5441 cek PASS** (naik dari 5416), frame explore headless rata-rata 22,5ms.
- Audit 30 layar 844x390 + 740x360: OOB 0, overlap 0, target sentuh kecil 0 (termasuk battle149/reader149/boss149 baru).
- Cek v149 baru: geometri wajah MARAH/TAKUT/LUKA beda + arah alis, impuls recoil+cap 72, recoil terpental lalu reda, checkpoint/migrasi/fuzz phys149.
- Screenshot qc/v149-after/: shot-battle149_844x390.png, shot-battle149-740x360.png, shot-reader149_844x390.png, shot-boss149_844x390.png; contact sheet karakter-v149.png (19 kind stance); GIF siluet-ekspresi-v149.gif; qa-v149.json (alpha vs v148 + IoU).
- Visual dicek sendiri: guard pauldron+plume+wajah MARAH gigi terbaca+rantai besi gelap+darah; sipir perisai kotak terang persis+halaman Reader tanpa api; boss sayap kelelawar besar+mata TAKUT bulat+label TAKUT sinkron; party kecil portrait tarot panel bawah; layar tidak sumpek.

## Batas jujur
- Belum diuji HP fisik Klein — mata/HP Klein QC final; rasa recoil/hit-stop hanya bisa dinilai di HP.
- Siluet v149 adalah ekstensi bentuk di belakang sprite programmatic yang sama, bukan sheet gambar ulang penuh per kind dan bukan aset Gemini/ChatGPT Klein; pose samping/belakang memakai ekstensi simetris yang sama.
- Wajah emosi adalah glyph vektor di atas sprite (alis/mata/mulut), bukan frame wajah pixel per emosi di sheet.
- Fisika recoil/rantai/debu ringan (pegas/pendulum partikel), bukan rigid-body penuh.
- qa-v149.json stance_alpha adalah jalan idempoten kedua; bukti sebelum/sesudah di stance_alpha_vs_v148 (dihitung dari sheet HEAD v148).
