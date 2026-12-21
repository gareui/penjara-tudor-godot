# QC v32 — akar api + siluet merah membara + tombak tebal

- Akar Api (id internal tetap "ular" demi save): api menjalar di tanah seperti akar bercabang — akar utama berkelok rendah, 9 cabang menyebar makin tipis + ranting, retakan membara, lidah obor di simpul/ujung. Tanpa kepala/lidah/mata ular. Label skill "Akar", pesan "menjalar di tanah seperti akar".
- Gagak Api: tiga siluet api merah saja (sayap/badan/ekor lapisan merah tua->oranye->kuning), tanpa mata, tanpa badan gelap/detail burung sejati; 3 burung 3 hit nyata tetap, ekor bara membara.
- Tombak Api tebal bervolume: badan solid berlapis 30/22/13/5px, lilitan bara, mata tombak besar 118x84 berlapis nilai + sayap api pangkal, nyala obor sepanjang badan+mata, ekor bara, cahaya membara. Tetap menembus perisai.
- Semua api membara seperti obor (_draw_torch_flame): lidah berdenyut menjilat, inti kuning-putih, bara naik, cahaya — dipakai gagak, akar, tombak, Api Padat, Transformasi Api.
- Api tetap terkunci sebelum Pyromaniac Seq.7 (autotest Akar terkunci Seq.8, terbuka Seq.7, kena+berdarah).
- Autotest PASS 1123 cek. Screenshot 1280x720 audit oob=0 overlap=0: akar32/gagak32/tombak32.
- Batas: efek prosedural poligon, bukan sheet frame; lidah obor bentuk segitiga membara terbaca di HP perlu verdict Klein; belum playtest HP fisik.
