# QC v42 — Pendengar khusus + tab/skill tree HP rapi (siklus 9)

## Pendengar khusus (tools/draw_v42.py)
- Audit v41: Pendengar memakai sheet+portrait tahanan2 (berjanggut, mata
  terbuka) padahal cerita mata tertutup kain kotor + telinga berdarah.
- Sheet eksplorasi khusus 864×1344: badan kurus bungkuk dalam
  (sh15/hip10/hs0.86/hunch12), mantel panjang abu-teal #46524e (satu-satunya
  teal NPC), penutup mata kain krem + simpul + ujung kain di semua frame
  idle/jalan 3 arah/serangan/kena/mati rebah, balutan telinga kanan
  berdarah, janggut/rambut abu, belenggu tangan. Rim amber v40 diterapkan.
- Portrait bust 288×360 tiga ekspresi: netral (pita miring mendengar),
  waspada (pita rapat, mulut terbuka, darah balutan lebih besar), lelah
  (pita melorot, grade dingin bahu). Corong kuningan kecil di bahu.
  Dipakai dialog + ekspresi mengikuti madness/lapar seperti NPC lain.
- Contact + siluet hitam + pembanding tahanan2: `qc/v42-after/pendengar-v42.png`.

## Tab menu + skill tree HP
- Tab: ikon di atas, label utuh di bawah (fit font), pill amber tab aktif
  (`_draw_menu_tabs`, dipakai menu + profil). Dulu ikon+label sebaris
  menimpa di 844×390.
- Tab Skill layar kecil: kolom party kiri disembunyikan, pohon memakai
  lebar penuh panel — nama node utuh (tidak lagi singkatan), node lebih
  besar, panel detail + slot battle lebih lega (slot 24→30px, tombol
  PELAJARI/SLOT 34→40px, teks detail 13→14).
- Tombol PENGATURAN/TUTUP proporsional di HP (208/132px, dulu 360/160).

## Tes
- Autotest PASS 1462–1464 cek (v41: 1440; +22 v42: aset pendengar,
  sprite/portrait dialog + waspada, geometri label skill HP lebar penuh
  tanpa tumpang tindih, checkpoint v42 + migrasi v41). Cek geometri v38
  diperbarui ke vp logis HP nyata 1168×540.
- Screenshot `qc/v42-after/` (skilltree/dialog/sel/menu/profile/title
  844×390): audit tombol oob=0 overlap=0 semua, dilihat visual.
- Catatan: playthrough acak v26/v28 sesekali gagal karena RNG tidak
  di-seed di autotest (2 dari 3 run PASS) — dijadwalkan diperbaiki v44.

## Batas jujur
- Belum playtest HP fisik Klein; keterbacaan tab/pohon baru menunggu verdict.
- Sprite/portrait programmatic per pose, bukan lukisan tangan.
