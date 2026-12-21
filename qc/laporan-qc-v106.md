# QC v106 — environment/props/lighting siklus 73 (+ lentera anti-pusing Klein)

## Audit penyebab pusing (teknik pencahayaan lentera)
1. `_lantern_radius` flicker `sin(time*6.3)*4 + sin(time*17)*2` — tepi
   cahaya berdenyut ~1-2,7 Hz terus-menerus.
2. Bayer dither titik 7x7 grid 22px tetap LAYAR di pita transisi — saat
   jalan titik merayap relatif dunia (shimmer).
3. Bayer per-tile di `_lut_color` (±0,07) — checkerboard tile melompat
   level cahaya saat pemain bergerak (pop).
4. Falloff darkness 8 cincin kuantisasi bertepi keras.
5. Kolam cahaya napas `sin 2.8 + sin 7.3`, ayunan lentera 2.2/3.1 rad/s,
   kabut gelap ellipse bergeser di tepi.

## Perbaikan (gelap tetap terbatas 27% penuh / 13% padam)
- Radius stabil murni fungsi bahan bakar lentera, tanpa komponen waktu.
- Bayer titik + Bayer tile dihapus; LUT diinterpolasi kontinu antar dua
  sel terdekat (warna tetap dari tabel manual, tanpa pola/pop).
- Falloff 28 cincin smoothstep `_darkness_alpha106`, inti terbaca, luar
  radius nyaris hitam total.
- Napas kolam 0,9 rad/s amplitudo 1,8%; ayunan amplitudo separuh, lambat;
  kabut tepi alpha separuh dan lebih lambat; kehangatan inti diturunkan.
- Environment: `tools/draw_v106.py` lantai lempeng batu hangat gelap
  (retak/lumut/noda basah beda tiap lempeng) + tembok ashlar (jelaga atas,
  lumut kaki, retak gugus), grid kasar upscale NEAREST. Merah terang
  kasur/sumur/altar dikusamkan ke palet Tudor.

## Tes
- Autotest PASS 2003 cek (radius stabil antar waktu, 27% lebar, falloff
  monoton halus tanpa lompatan, LUT kontinu posisi dekat, tekstur 256,
  checkpoint v105 termigrasi + v106 roundtrip).
- Screenshot HP 844x390 `qc/v106-after/` (explore106 kamera sama
  explore104/105 — tepi cahaya kini gradasi halus tanpa titik Bayer,
  sita106, title, lantai-tembok-v106), audit oob/overlap 0.
- Export Web, docs diperbarui, push + tag v106.

## Batas jujur
- Rasa nyaman mata final tetap verdict Klein di HP fisik; screenshot diam
  tidak membuktikan ketiadaan flicker — bukti kode/autotest radius stabil.
