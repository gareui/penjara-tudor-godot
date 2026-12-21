# QC v154 — Frame sprite recover2/death2 unik, settle pegas, declutter

Siklus 11 mandat fokus sampai 07:00 WIB 22 Des 2026, persetujuan flag Klein semua siklus.
Artstyle Klein: horror dark retro dithered, palet hitam / hijau kekuningan busuk / merah darah / krem tulang, musuh besar, portrait party kecil panel bawah, UI tarot occult orisinal.

## Yang dikerjakan
- **Frame sprite recover2/death2 UNIK** (`tools/draw_v154.py`): menutup batas jujur v153 (wajah sudah pisah, sprite masih berbagi frame 23/26). Sheet musuh/NPC 15 kind diperluas 28→30 frame (2688→2880): frame 28 recover2 badan atas naik mengendap + keringat/embus napas + prop mengendap khas kind (plume guard, tudung cultist, sayap boss, shred wraith/Sela, tepi perisai sipir, ember sumur, balok penakar rata, bola borgol, tas arsip, halo lilin padam pemuja, ekor perban, corong pendengar; anjing kepala naik ekor turun lidah keluar); frame 29 death2 badan amblas lebih dalam, kepala terkulai miring, palet menggelap hijau-hitam, kolam darah lantai melebar, prop khas jatuh di kaki (gelang kunci, lentera tumbang padam, serpih topeng, panji rebah, gulungan rantai, perisai miring+kunci, ember tumbang, panci+koin tumpah, bola borgol, kertas arsip berserak, lilin padam rebah, ekor perban terlepas, corong rebah, kalung anjing putus). Diff vs frame lama: recover2 2.815–4.128 piksel, death2 4.637–6.208 piksel per kind (qa-v154.json). Hash 12 frame battle stance..death3 semua beda per kind (assert tool); party recover/recover2/death/death2/death3 hash beda terverifikasi ulang.
- **Mask limb sinkron** 13 kind diperluas 30 frame; frame 28/29 di-warp dengan pemetaan piksel yang sama dari mask 23/26 + aksen terklasifikasi, kolam darah lantai bukan anggota — highlight terang/redup persis bentuk tanpa bulat sejajar gambar termasuk frame baru.
- **Runtime**: `_foe_frame145` recover2=28, death2=29 (fallback frame lama bila phys154 mati, teruji autotest); mask/ketuk/highlight ikut frame aktif yang sama.
- **Fisika/animasi**: settle pegas musuh (recover2 badan naik mengendap, death2 amblas, anchor ikut), sag gravitasi tengah rantai skill, jejak proyektil jatuh gravitasi lebih berat, harmonik keempat rantai environment.
- **Declutter/performa**: cap partikel impact 44→40, aksen zona 9/4→8/4, notif pill maks2, highlight tanpa bulat. Api hanya Pyromaniac Seq.7 (battle154 Seq.8 tanpa api, reader154 cap tinta tanpa api, lilin pemuja padam).
- **Checkpoint v154** menyimpan phys154, migrasi v153, fuzz phys154 disanitasi. Label versi title v154.
- **Tool IDEMPOTEN terbukti**: rerun penuh md5 sheet identik; frame 28/29 digenerasi deterministik dari frame 23/26 yang tidak disentuh.

## Verifikasi
- Autotest **5555 cek PASS** (naik dari 5519), frame explore headless rata-rata 21,1ms (v153 20,1ms — selisih dalam noise headless; PCK 4.698.096→4.763.520 byte karena 2 frame baru x 15 sheet + mask).
- Audit layar 844x390 + 740x360 di autotest termasuk battle154/reader154/boss154 baru: OOB 0, overlap 0, target sentuh kecil 0; audit shot xvfb juga oob/overlap 0.
- Cek v154 baru: pemetaan frame recover2/death2 + fallback, sheet+mask 2880 dan cover mask frame 28/29 untuk cultist/boss/sipir/dog, cap impact 40, settle pegas mencapai target, checkpoint/migrasi/fuzz phys154.
- Screenshot qc/v154-after/: shot-battle154_844x390.png, shot-battle154_740x360.png, shot-reader154_844x390.png, shot-boss154_844x390.png; contact sheet karakter-v154.png (15 kind recover/recover2/death/death2/death3); GIF animasi-recover-death-v154.gif (contact→recover→recover2→stance→hit→death→death2→death3); qa-v154.json.
- Visual dicek sendiri dari contact sheet + screenshot: recover2 terbaca lebih tegak dari recover, death2 lebih amblas+gelap dari death dengan kolam darah dan prop jatuh, urutan menuju death3 masuk akal; layar tidak sumpek, pusat bersih.

## Batas jujur
- Belum diuji HP fisik Klein — mata/HP Klein QC final; rasa settle/sag hanya bisa dinilai di HP.
- Frame 28/29 adalah pose turunan warp badan dari frame recover/death + aksen/prop khas per kind, bukan sheet gambar ulang penuh dari nol dan bukan aset Gemini/ChatGPT Klein; sebagian siluet dasar tetap berbagi dengan frame induknya.
- Cover mask frame 28/29 100% di atas baris kolam karena aksen tak terklasifikasi diisi limb terdekat/torso — ketuk prop jatuh bisa terbaca torso, bukan special persis.
- Fisika pegas/sag/gravitasi ringan, bukan rigid-body penuh.
