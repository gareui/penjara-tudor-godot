# QC v156 — Geometri lengan khas per kind + badan pose unik

Siklus 13 mandat fokus karakter/skill/environment/animasi, diselesaikan dan di-deploy 22 Des 2026 dengan persetujuan flag terbaru Klein. Mandat 07:00 WIB sudah lewat; tidak ada siklus baru dimulai.
Artstyle Klein: horror dark retro dithered, palet hitam / hijau kekuningan busuk / merah darah / krem tulang, musuh besar, portrait party kecil panel bawah, UI tarot occult orisinal.

## Yang dikerjakan
- **Geometri lengan khas per kind** (`tools/draw_v156.py` IDEMPOTEN): frame28/29 lengan digambar geometri sendiri per kind — bahu/siku/kepalan/tebal/jari/ornamen pauldron guard, cakar cultist, membran boss, compang wraith, rantai Sela, tali perisai sipir, bantalan isolasi, tali basah sumur, timbangan penakar, borgol prisoner, buku petugas, lonceng lilin padam pemuja, perban tahanan2, kabel pendengar, cakar anjing.
- **Badan pose unik**: mantel bahu + baji torso + motif dada khas kind; frame28 tegak, frame29 amblas asimetris terpilin.
- **Mask persis**: lengan = tangan persis, badan = torso persis, prop jatuh special tetap menang, kolam darah bukan anggota; hash lengan/badan 15 kind beda semua.
- **Fisika secondary**: sway badan pegas tertinggal kecepatan settle + gelombang lateral rantai skill + harmonik keenam rantai environment.
- **Declutter/performa**: cap impact 32 + aksen zona 6/4. Api hanya Pyromaniac Seq.7, highlight terang/redup persis bentuk tanpa bulat.
- **Checkpoint v156** migrasi v155, fuzz phys156 disanitasi.

## Verifikasi
- Autotest **5609 cek PASS** (dijalankan ulang 22 Des 2026 sebelum export), frame explore headless rata-rata 24,0ms.
- Export Web Godot 4.7.2 berhasil; PCK 4.763.984 → 4.767.952 byte, disalin ke `docs/` untuk GitHub Pages.
- Screenshot qc/v156-after/: shot-battle156/reader156/boss156 844x390 + 740x360; contact sheet karakter-v156.png; GIF animasi-pose-v156.gif; qa-v156.json.
- Visual dicek sendiri dari screenshot battle + contact sheet: lengan pauldron guard terbaca, highlight persis bentuk tanpa bulat, layar tidak sumpek, pusat bersih.

## Batas jujur
- Belum diuji HP fisik Klein — mata/HP Klein QC final.
- Sprite masih programmatic per pose, bukan hand-painted dan bukan aset Gemini Klein.
- Fisika pegas/sag/harmonik ringan, bukan rigid-body penuh.
