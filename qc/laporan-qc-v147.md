# QC v147 — Perbaiki batas v146: anjing proporsional, phys bersih, special persis

Siklus 4 mandat fokus sampai 07:00 WIB 22 Des 2026, persetujuan flag Klein semua siklus.
Artstyle Klein: horror dark retro dithered, palet hitam / hijau kekuningan busuk / merah darah / krem tulang, musuh besar mengancam, portrait party kecil panel bawah, UI tarot occult orisinal.

## Yang dikerjakan
- **Rect anjing proporsional**: frame 96x128 digambar rasio 0,75 persis di battle (tinggi 0,60 layar agar tetap besar) dan explore (dog 138, dog_elite 148, tikus kanal 110, laba hitam 128, semua wr 0,75) — tidak lagi meregang 1,33x. Geometri tap = geometri gambar (`_foe_h147`/`_foe_w147`/`_foe_geom`).
- **Phys lama dibersihkan**: fungsi mati `_actor_phys145`/`_skill_phys145`/`_env_phys145` dihapus; tumpukan actor/skill/environment 143+144+146 (12 fungsi) dilebur menjadi SATU lapis `_actor_phys147`/`_skill_phys147`/`_env_phys147`. Keadaan pendulum prop 143 tetap dipakai sebagai state bersama.
- **Segmentasi special lebih tepat** (`tools/draw_v147.py`): prop special digambar ulang sebagai bentuk khas di sheet (gelang+3 kunci emas, sangkar lentera lilin, topeng tulang mata darah, pelat perisai berpaku, mata rantai berselang, bulu sayap kabut, kain panji berlian, kerudung wajah, ember berair, rahang kaliper, moncong+taring+lidah anjing, ekor sengat tulang) dan mask special = piksel bentuk itu persis, bukan zona elips v146 yang menelan lengan/torso. Piksel non-prop di zona lama kembali ke anggota dasar. Anchor = piksel mask terdekat centroid (centroid cincin/rantai jatuh di lubang). Cakupan special frame stance: gelang 134, lentera 363, topeng 325, perisai 678, rantai borgol 176, sayap 488, panji 581, rantai Sela 176, kerudung 393, ember 437, rantai basah 253, rahang ukur 204, gulungan 220, rahang anjing 369, ekor sengat 219 piksel.
- **Karakter ekspresi/volume/animasi**: sheet musuh/boss/NPC 15 + party kombo 4 dipoles rim cahaya sisi lentera, bayangan sisi jauh, dither gelap badan bawah, alis miring/mata/gigi menggeram (battle), mata samping (idle/walk samping), tanpa wajah tampak belakang, gore streak torso, anjing mata darah/telinga/rusuk. Animasi battle multi-frame (windup/contact/recover/hit/death) dan explore semua arah tetap, dipakai explore/battle/party/NPC.
- **Skill tiga pathway fisika visual satu lapis**: antisipasi partikel spiral masuk, jejak meregang menurut kecepatan arc, impact tetes pantul gravitasi-gesekan; Red Priest bara spiral hanya api Pyromaniac Seq.7 (Seq.8 ditolak autotest), Reader halaman flutter + garis tinta/darah, Seer pita kabut busuk + berlian koin orbit, rantai lag-arc tarik debu, provoke gelombang debu, area tetes jatuh — Reader/Seer tanpa bara.
- **Environment props lighting dunia hidup**: lentera dinding pendulum dari braket, kolam cahaya napas lambat anti-pusing mengikuti ayunan, bara naik miring angin, debu melayang di berkas cahaya; rantai gantung dua pendulum, panji gelombang, pintu ayun engsel celah cahaya, tong/peti dorong pegas hoop miring pisau bergetar, genangan riak + pantulan cahaya berdenyut, bengkel/asah glint bilah + palu pendulum + percik pantul gravitasi.
- **Declutter**: ikon melayang dog/armor di explore dihapus (identitas dari sprite+prop), label jadwal NPC KERJA/ISTIRAHAT dihapus (PATROLI waspada tetap), notif pill maks2 dedup, pusat bersih, satu info satu tempat, highlight limb terang persis bentuk + sisanya redup + buntung merah gelap tanpa bulat/ikon, satu label kecil, analog battle kiri-atas bebas party.
- **Checkpoint v147** menyimpan phys147, migrasi v146, fuzz phys147 disanitasi. Label versi title v147.

## Verifikasi
- Autotest **5392 cek PASS** (naik dari 5144), frame explore headless rata-rata 20,6ms.
- Audit 24 layar 844x390 + 740x360: OOB 0, overlap 0, target sentuh kecil 0.
- Cek v147 baru: rasio anjing 0,75 + tetap besar, 13 mask 2688x128, anchor semua limb semua kind jatuh di ID benar, cakupan piksel special 60–900, ketuk rahang/ekor anjing + gelang kunci special persis, tangan kanan bukan special, analog bebas party, notif maks2, api Seq.8 ditolak Seq.7 berfungsi, skill kosong tetap, playthrough party4 vs Penjaga Hunter, checkpoint/migrasi/fuzz, highlight boss/dog/sipir.
- Screenshot qc/v147-after/: shot-arah147_844x390.png, shot-dog147_844x390.png, shot-dog147-740x360.png, shot-battle147_844x390.png, shot-battle147-740x360.png, shot-boss147_844x390.png, shot-reader147_844x390.png, shot-api147_844x390.png; contact sheet karakter-v147.png; GIF highlight-special-v147.gif; qa-v147.json.
- Visual dicek sendiri: anjing berkaki empat proporsional rahang terang persis moncong, gelang kunci/topeng/perisai terang persis propnya tanpa bulat, party kecil portrait tarot panel bawah, musuh besar, environment busuk dithered lentera berkolam cahaya, layar tidak sumpek.

## Batas jujur
- Belum diuji HP fisik Klein — mata/HP Klein QC final.
- Sheet/portrait pixel programmatic, bukan aset Gemini/ChatGPT Klein.
- Special kini persis piksel prop yang digambar tool, tetapi prop itu sendiri digambar programmatic mengikuti pose lean/drop, bukan segmentasi manual per piksel oleh artist; pose ekstrem (death) prop mengikuti drop separuh.
- Fisika sekunder ringan satu lapis (pegas/pendulum/gravitasi partikel), bukan rigid-body penuh.
- Variabel phys143–146 lama masih tersimpan di checkpoint demi migrasi save, walau fungsi lapisannya sudah dilebur ke phys147.
- Up/down walk musuh memakai frame sheet yang ada; ekspresi wajah tampak belakang sengaja kosong.
