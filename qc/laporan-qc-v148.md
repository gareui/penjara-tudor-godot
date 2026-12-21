# QC v148 — Identitas per kind, ekspresi sinkron, battle impact

Siklus 5 mandat fokus sampai 07:00 WIB 22 Des 2026, persetujuan flag Klein semua siklus. Melanjutkan perubahan worker sebelumnya yang belum commit (sheet + main.gd parsial, fungsi impact belum ada — dilengkapi siklus ini).
Artstyle Klein: horror dark retro dithered, palet hitam / hijau kekuningan busuk / merah darah / krem tulang, musuh besar, portrait party kecil, UI tarot occult orisinal.

## Yang dikerjakan
- **Identitas badan per kind** (`tools/draw_v148.py`): audit v147 — 15 sheet musuh/NPC memakai mantel hijau + selempang merah yang sama, identitas hanya prop. Ramp mantel/selempang dipetakan khas per kind (boss darah-hitam, wraith kabut tulang pucat, Sela wraith plum kabut, sipir besi kelabu-hijau, isolasi kapur dingin, sumur teal basah, penakar kuningan, tahanan cokelat abu, petugas tinta arsip, pemuja amber lilin, tahanan2 kelabu sel, pendengar teal, anjing cokelat-abu; party Sela plum gelap, Bram cokelat-olive, Garam pucat, Hero olive tetap). Luminansi dijaga, gore merah gelap tidak disentuh, geometri alpha tidak berubah sehingga mask limb/special v147 tetap persis. Contact sheet qc/v148-after/karakter-v148.png.
- **Ekspresi sinkron satu sumber** `_expr148`: MARAH saat telegraf, LUKA saat baru kena, TAKUT saat torso+kepala <35%. Portrait tarot (berkas waspada/lelah nyata), label ekspresi, dan tint sprite membaca nilai yang sama — tidak lagi portrait waspada sementara label kosong.
- **Battle impact**: hit-stop animasi battle 0,12x selama 45-85ms saat kontak (dunia tetap jalan), darah menyembur searah pukulan dengan gravitasi, memantul di lantai (restitusi 0,34 + gesekan), lalu splat merah gelap memudar; tebasan miring krem+darah. Maks 90 partikel, bersih sendiri <~2,7 detik. Dipicu serangan limb ke musuh dan luka hero.
- **Skill pathway fisika unik**: lilitan trap/chain kini rantai besi gelap kendur bersegmen (sag parabola + mata rantai gelap) menggantikan busur lingkaran putih; proyektil rantai mata rantai gelap; Reader cap tinta darah persegi berputar menghantam sasaran di akhir arc halaman; Seer kabut busuk + berlian koin tetap; api hanya Pyromaniac Seq.7 (Seq.8 ditolak autotest).
- **Environment aksen zona hidup** `_zone_accent148` di battle mengikuti cuaca zona: streak tetes basah (sumur), bara/jelaga naik (doa/dapur), debu melayang (arsip/garam/spora), streak kabut/angin miring — tipis, pusat bersih, tanpa teks baru.
- **Secondary walk**: debu langkah Sela + party ekstra mengikuti frame kontak jalan yang sama dengan hero.
- **Declutter**: nama + bar HP party ekstra di battle hanya tampil saat luka atau sedang menyerang; highlight limb terang/redup persis bentuk tanpa bulat, notif pill maks2, pusat bersih dijaga.
- **Checkpoint v148** menyimpan phys148, migrasi v147, fuzz phys148 disanitasi. Label versi title v148.

## Verifikasi
- Autotest **5416 cek PASS** (naik dari 5392), frame explore headless rata-rata 23,0ms.
- Audit 27 layar 844x390 + 740x360: OOB 0, overlap 0, target sentuh kecil 0 (termasuk battle148/reader148/boss148 baru).
- Cek v148 baru: ekspresi MARAH/LUKA/TAKUT + pemetaan berkas portrait, hit-stop terbit, darah memantul jadi splat, impact bersih sendiri, checkpoint/migrasi/fuzz phys148.
- Screenshot qc/v148-after/: shot-battle148_844x390.png, shot-battle148-740x360.png, shot-reader148_844x390.png, shot-boss148_844x390.png; contact sheet karakter-v148.png; GIF impact-ekspresi-v148.gif; qa-v148.json.
- Visual dicek sendiri: guard olive selempang kuningan + rantai gelap + darah impact + label MARAH; sipir besi + cap tinta merah di torso + halaman Reader; boss mantel darah-hitam besar + label TAKUT + lilin zona doa; party kecil portrait tarot panel bawah; layar tidak sumpek.

## Batas jujur
- Belum diuji HP fisik Klein — mata/HP Klein QC final; hit-stop terasa/tidak hanya bisa dinilai di HP.
- Sheet/portrait pixel programmatic, bukan aset Gemini/ChatGPT Klein; identitas v148 adalah ramp warna per kind di atas geometri sheet yang sama, bukan siluet baru per kind.
- Ekspresi wajah sprite tidak digambar ulang per ekspresi; sinkronisasi lewat portrait tarot + label + tint + pose yang sudah ada.
- Fisika impact/skill/environment ringan (gravitasi/pegas/pendulum partikel), bukan rigid-body penuh.
- qa-v148.json mencatat jalan kedua tool (idempoten, 0 piksel) karena worker sebelumnya sudah menjalankan recolor; bukti visual di contact sheet.
