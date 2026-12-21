# QC v146 — Portrait/environment penuh + mask geometri sheet + analog bebas party

Siklus 3 mandat fokus sampai 07:00 WIB 22 Des 2026, persetujuan flag Klein semua siklus.
Artstyle Klein: horror dark retro dithered, palet hitam / hijau kekuningan busuk / merah darah / krem tulang, musuh besar mengancam, portrait party kecil panel bawah, UI tarot occult orisinal.

## Yang dikerjakan
- **Portrait digambar ulang penuh** (`tools/draw_v146.py`): 22 kind x 3 ekspresi = 66 berkas 288x360 (party Hero/Sela/Bram/Garam; NPC/musuh/boss guard, guard_elite, cultist, cultist_elite, boss, dog, dog_elite, sipir, sipir_isolasi, sipir_sumur, penakar, prisoner, petugas, pemuja, tahanan2, pendengar, wraith, sela_wraith). Guard + prisoner kini punya waspada/lelah. Digambar low-res 96x120 upscale NEAREST x3, kuantisasi 16 warna + Bayer dither, bust besar terbaca di kartu tarot kecil panel bawah, lengkung tarot runcing + mata berlian darah orisinal + pilar berlian sudut. Identitas per kind (topi/syal/lentera, rambut+sabit+rantai, gelang kunci, hood+half-mask+belati, helm/tombak, crest elite, mask tulang, mahkota+medali boss, rahang/kalung anjing, perisai, veil rantai, helm ember, timbangan, belenggu, buku, lilin, perban, corong telinga, hood hampa). Waspada: alis miring mata pupil darah mulut gigi; lelah: kepala turun kelopak turun kantung mata.
- **Environment digambar ulang**: floor_stone/wall_stone 256x256 bata-lempeng busuk lumut retak noda darah genangan; props 96x96 altar/barrel/bed/bones/chains/crate/torch/meja_sita/lemari_arsip/jendela_jeruji/rak_arsip; sumur 128x128; title_bg 1280x720 tembok busuk lengkung tarot mata berlian jeruji boss besar party kecil lentera kabut dither. LUT batu/lantai + tint props + tint battle bg digeser dari ungu ke hijau kekuningan busuk.
- **Mask limb geometri sheet baru**: 13 berkas assets/mask/*_battle_mask.png kini 2688x128 = 28 frame 96x128 sejajar sheet *_v145_sheet.png; encoding R=(indeks limb+1)*24. Klasifikasi alpha sheet + geometri badan per pose (kepala/torso/tangan anatomis/kaki/special prop). Highlight membaca frame pose aktif (termasuk telegraph windup), terang alpha150 persis bentuk anggota terpilih, sisanya redup 118, buntung merah gelap 165, tanpa lingkaran/ikon/bulat, satu label kecil. Anchor = centroid piksel mask frame stance 18; geometri ketuk dibetulkan sama persis gambar (musuh 0,64 layar, anjing 0,44, pusat kaki 0,66/0,775). Anjing mengikuti sheet baru: rahang kanan, ekor sengat kiri.
- **Analog battle tidak menimpa party**: rumah tetap kiri-atas (56,150) radius38 knob17 penanda arah berlian tarot + berlian darah knob; posisi lama (82, 0,62 layar) radius48 menimpa Bram/party kiri. Geser jari kiri layar tetap menggerakkan knob rumah tetap.
- **Declutter elegan**: portrait musuh dobel di pill pesan battle dihapus (satu tempat di bust kanan, pill cukup ikon); notif pill maks2; pusat bersih; satu info satu tempat.
- **Fisika karakter/skill/environment v146**: hem/rambut lag fase berurutan, pendulum prop dua segmen (lag segmen bawah lebih besar), tetes darah gravitasi memipih/splat di lantai; skill antisipasi partikel spiral masuk, jejak meregang menurut kecepatan arc, impact tetes memantul gravitasi + gesekan lantai; environment bara obor naik miring angin memudar, debu jatuh, percik bengkel/asah pantul. Api hanya Pyromaniac Seq.7 — Seq.8 ditolak autotest, Reader krem/tinta, Seer hijau busuk/koin tanpa bara.
- **Checkpoint v146** menyimpan phys146, migrasi v145, fuzz phys146 disanitasi.

## Verifikasi
- Autotest **5144 cek PASS** (naik dari 4868), frame explore headless rata-rata 21,1ms.
- Audit 24 layar 844x390 + 740x360: OOB 0, overlap 0, target sentuh kecil 0.
- Cek v146 baru: portrait 12 kind x3 dimensi, tekstur environment termuat, 13 mask 2688x128, anchor semua limb semua kind jatuh di ID benar, ketuk tangan kanan/gelang kunci/kaki kiri guard, analog di atas kepala party, geometri ketuk = geometri gambar, notif maks2, api Seq.8 ditolak Seq.7 berfungsi, skill kosong tetap, playthrough party4 vs Penjaga Hunter, checkpoint/migrasi/fuzz, highlight boss/dog/guard_elite.
- Screenshot qc/v146-after/: shot-arah146_844x390.png, shot-battle146_844x390.png, shot-battle146-740x360.png, shot-boss146_844x390.png, shot-reader146_844x390.png, shot-dialog146_844x390.png; contact sheet portrait-party-npc-boss-v146.png, portrait-ekspresi-party-v146.png, environment-v146.png; GIF highlight-limb-geometri-v146.gif; qa-v146.json.
- Visual dicek sendiri: analog bebas party, highlight tangan kanan/topeng/perisai persis bentuk anggota tanpa bulat, portrait tarot kecil panel bawah terbaca, musuh besar party kecil, environment busuk dithered, layar tidak sumpek.

## Batas jujur
- Belum diuji HP fisik Klein — mata/HP Klein QC final.
- Portrait/environment pixel programmatic, bukan aset Gemini/ChatGPT Klein.
- Mask special adalah zona geometri prop di atas alpha sheet, bukan segmentasi manual per piksel oleh artist.
- Fisika sekunder ringan (pegas/pendulum/gravitasi partikel), bukan rigid-body penuh.
- Rect battle anjing masih meregangkan frame 96x128 ke rasio lebar 1,33x tinggi, walau mask/highlight sejajar rect tersebut.
- Fungsi phys145 lama masih ada di kode tetapi tidak dipanggil (diganti phys146).
