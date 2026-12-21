# QC v43 — poles visual + animasi halus (siklus 10)

## Visual satu bahasa warna (tools/draw_v43.py)
- Grade tunggal 125 file (semua sheet, portrait, item, props,
  lantai/tembok, title/splash): kurva S halus, saturasi +7%, split-tone
  bayangan dingin ungu-biru vs highlight hangat amber (sejalan LUT v33).
  Aksen identitas (merah kusam, kuningan, teal Pendengar, ungu Sela)
  lebih terbaca di HP; alpha persis sama (assert) → mask/pivot/save aman.
  Penanda applied.json mencegah grade menumpuk bila generator jalan lagi.
- Contact `qc/v43-after/roster-v43.png`, `lingkungan-v43.png`,
  `item-v43.png`, `portrait-v43.png`; sebelum di `qc/v43-before/`.
- UI: panel gradasi cahaya atas, bar penanda berlian penuh/kritis
  berdenyut, chip ikon kilau lentera kiri-atas.
- Latar battle: debu melayang deterministik di berkas cahaya +
  vignette sudut; tengah tetap bersih untuk sasaran anggota.

## Animasi lebih halus
- Terjang hero/Sela/musuh: kurva antisipasi mundur → puncak tepat
  jendela kontak (F3 @280ms) → pulang meluruh (`_lunge_curve`),
  menggantikan sin simetris v40. Afterimage + busur tebasan tetap.
- Kena: recoil sentakan cepat meluruh (`_recoil_curve`).
- Telegraf: getar amplitudo berdenyut + condong maju, pose antisipasi
  6 langkah tarik-tahan-ayun-tahan (dulu 4).
- Mati musuh: merosot 12px + memudar meluruh + bayangan melebar.
- Jalan eksplorasi: debu hanya pada transisi frame kontak F0/F3 kaki
  bergantian (dulu acak tiap frame); bayangan Sela battle tetap di
  kaki asal saat menerjang (dulu ikut bergeser).

## Tes
- Autotest PASS 1477 cek ×2 run (v42: 1462–1464; +15 v43: kurva
  terjang/recoil, debu kontak, aset tergrade, checkpoint v43 +
  migrasi v42). Playthrough acak v26 masih sesekali flake RNG —
  perbaikan determinisme dijadwalkan v44.
- Screenshot `qc/v43-after/` battle/explore/telegraf/skilltree/dialog/
  title 844×390: audit oob=0 overlap=0, dilihat visual.
- Frame explore headless ~14,2ms (indikator terbatas, bukan FPS HP).

## Batas jujur
- Belum playtest HP fisik Klein; rasa easing menunggu verdict-nya.
- Grade programmatic; sprite tetap bukan lukisan tangan.
