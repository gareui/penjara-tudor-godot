# QC v33
- Penyebab tertinggal: flip jalan-kiri rect negatif menggeser sprite selebar rect (88px) dari posisi kaki; diperbaiki mirror transform di pusat rect + _actor_rect satu sumber kaki.
- Lighting LUT bertahap: PALETTE_LUT 6 baris x 8 level, brightness dijumlah lalu baca tabel, hue shift batu ke ungu gelap, Bayer 4x4 dither tepi, falloff terkuantisasi. Sisa shader LUT penuh dicatat di skill penjara-tudor-pixel-art.
- Skill tree Red Priest: 14 node berlian Hunter/Provoker/Pyromaniac/Conspirer, panel detail, PELAJARI/DAFTARKAN, 6 slot battle, cooldown/SP, poin evidence/digestion/Sequence, api tetap Seq.7, migrasi save lama.
- Autotest PASS 1152 cek, frame explore ~11,9 ms.
- Screenshot: sinkron-cermin-v33.png, lighting-before-v33.png, lighting-after-v33.png, lut-v33.png, skilltree-v33.png, skillslot-v33.png.
- Batas: belum playtest HP Klein; LUT belum shader per piksel sprite/props.
