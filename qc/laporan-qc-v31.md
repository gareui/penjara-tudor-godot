# QC v31 — skill api siluet + sprite solid

- Gagak Api: 3 siluet burung api (sayap lebar mengepak, ekor bercabang, paruh api) terbang lewat sasaran berurutan; damage dibagi 3 hit nyata, 3 angka damage, label HIT 1-3 saat lewat.
- Tombak Api (Seq.7, 10 SP): tombak api dilempar menembus sasaran, mengabaikan pengurang perisai.
- Ular Api (Seq.7, 11 SP): siluet ular api menjalar berkelok di tanah, kepala menyambar + lidah api, menambah perdarahan + gentar.
- Variasi: Samar (Seq.9 Hunter, menghindar bayang tanpa api), Tantang (Seq.8 Provoker, provokasi + berjaga). Menu skill 15 tombol, grid 5x3, audit overlap/oob = 0.
- Api tetap terkunci sebelum Pyromaniac Seq.7 (autotest Tombak terkunci Seq.8).
- Sprite solid: tools/draw_v31.py memassakan 15 aktor (30 sheet, 20 portrait, 12 mask, 50 piskel) per segmen + bidang volume 3 nilai; dimensi/frame/pivot telapak/mask limb tidak berubah; massa idle battle hero 29,1%->41,0%, Sela 24,4%->34,8%, anjing 30,8%->45,7%, boss 53,2%->62,1%.
- Autotest PASS 1122 cek (7 cek v31 baru). Screenshot 1280x720 audit oob=0 overlap=0: burung31/tombak31/ular31/skill31/target/explore.
- Batas: pemassaan prosedural per segmen bukan gambar ulang tangan; aksesori kecil ikut menebal; explore lebih chunky; efek api siluet prosedural bukan sheet frame; belum playtest HP fisik Klein.
