# QC v157 — Visual Gemini Klein terpasang

Tanggal: 22 Des 2026. Persetujuan flag Klein 10:25 WIB + aset pelengkap menyusul.

## Terpasang (tools/install_gemini_v157.py, 150 aset)
- Keying latar hijau + despill, potong komponen per frame, sejajar garis kaki/skala.
- Party: sheet Hero lengkap (10x6), Sela, Bram, Garam -> kombo 52 frame + explore 6x7 + battle 6x5. Sela wraith dari sheet Sela dipucat.
- Musuh: guard ksatria, cultist merah, anjing zombie, wraith, guard_elite algojo, boss top-hat mace (sheet khusus), cultist_elite ular, dog_elite -> sheet v145 30 frame + explore/battle + portrait.
- Mask limb digenerasi ulang: partisi siluet alpha ke anchor limb (anchor disesuaikan ke badan Gemini, elite anchor sendiri, frame mati anchor ikut turun). Alpha mask == alpha sheet persis. Highlight terang/redup persis bentuk anggota, tanpa bulat, satu label — dipertahankan.
- Tileset: floor/wall + barrel/crate/altar/torch/chains/bones/panji dari tileset Gemini.
- Ikon item 21 + ikon skill Gemini (gagak/tombak/ular/ledakan/rantai/topeng/pistol/mata) di chip skill.
- UI: gear-eye + lentera gantung di title, rantai/inventory/panel/hotbar/bar tekstur termuat, wajah party dari panel UI (panel bernama baked tidak dipakai sebagai UI dinamis).
- Portrait tarot Hero, Sela, Bram, Garam (288x360 + varian waspada/lelah tint/crop) + portrait musuh dari frame Gemini.
- VFX Gemini: gagak api, tombak api, ular api, rantai, darah — terpasang di skill fire/tombak/ular/chain + impact darah. Api tetap hanya Pyromaniac Seq.7 (gerbang logika tidak diubah; shot battle157 Seq.8 tanpa api).
- Fisika props/skill, declutter pill maks2, checkpoint v157 migrasi v156 fuzz phys157 dipertahankan.
- PNG besar dikuantisasi palet 255 agar PCK web ramping: 13,9 MB (dari 34 MB mentah; v156 4,8 MB — loading lebih berat, dicatat jujur).

## Verifikasi
- Autotest PASS 5629 cek, frame explore headless ~17,5 ms.
- Screenshot qc/v157-after/: battle157, boss157, title di 844x390 + 740x360; contact sheet party/musuh; GIF walk Gemini; qa-v157.json.
- Cek lama v147/v152/v154/v155/v156 disesuaikan ke geometri/mask Gemini (anchor, titik frame28/29, ambang cover frame mati) — semantik sama: anchor jatuh di anggota, mask sejajar sheet.

## Batas jujur
- Belum dites di HP Klein; verdict mata/HP Klein final.
- Bram walk frame sumber lebih kecil, sedikit lebih lembut dari Sela/Garam/Hero.
- Arah atas/bawah party memakai frame arah sheet Gemini seadanya; walk samping frame asli.
- Musuh non-Gemini (sipir, penakar, prisoner, petugas, pendengar, dll) tetap sheet lama.
- PCK 13,9 MB: loading awal lebih berat dari v156.
