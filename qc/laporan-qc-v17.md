# Laporan QC v17 siklus 2

## Roster sisa + portrait tinta (tools/draw_v17.py)
- Sela/tahanan/pemuja/boss/gema/Sela wraith sheet eksplorasi 37 frame +
  battle 25 frame digambar ulang rangka tubuh berbeda (kartu-identitas-v17.md),
  anjing kurus kering rusuk menonjol + ekor sengat. Dimensi/pivot sama v16
  sehingga target limb badan, animasi, save tidak berubah.
- Portrait tinta 192x224 per tokoh untuk 10 tokoh (bidang tinta, bayang sepia
  keunguan, arsiran tangan, panel kain, rim amber); file game 288x360 tanpa
  stretch. Bukti: qc/portrait-tinta-roster.png.
- Siluet hitam seluruh roster depan/samping/belakang tanpa senjata:
  qc/siluet-roster-v17.png (+besar), 3 alternatif tokoh sisa:
  qc/siluet-alternatif-v17.png, contact: qc/contact-roster-v17.png (+2x).
  Tinjauan mandiri, bukan uji buta manusia.
- Batas jujur: punggung boss masih topeng pucat; kerudung Sela wraith masih
  bidang datar; wajah sprite kecil tetap bidang terang (detail di bust).
  Belum diuji di HP fisik.

## Map labirin + ruang sita nyata (56x34, area lama 40x24 persis)
- Sayap timur: Ruang Sita (meja timbang bersegel solid, lemari arsip miring,
  jendela jeruji, petugas sita dialog suap/provoke, daftar sitaan), Arsip
  Sitaan jalan buntu berhadiah, Lorong Labirin, Gudang Timur, Sel Baru
  (tahanan baru: roti->penenang/info, renggut->characteristic/madness),
  Ruang Jeruji, Labirin Jeruji, Lorong Bawah.
- Labirin selatan: Sel/Gudang/Ruang Doa/Arsip Bawah + labirin zigzag dengan
  jalan buntu berhadiah (minyak/roti/penenang/peluru/peti).
- Entry-exit: pintu '+' berbingkai kusen+ambang+berlian, papan nama ruangan
  di pintu area baru, toast zona + label zona HUD. Ruang panji tetap hanya
  via dinding retak (tidak ada pintu baru ke sana).
- 4 musuh baru (Penjaga Labirin/Jeruji, Anjing Labirin, Pemuja Bawah) +
  pickup minyak/penenang/peluru/roti/peti/tong; semua ditambah di akhir
  daftar agar indeks checkpoint lama tidak bergeser. Checkpoint lama tanpa
  musuh v17 termigrasi (ditambah sekali, tanpa duplikat).
- LDtk dibangun ulang 56x34 (85 entities, 436 decor).

## UI profesional + ikon/props
- Panel arang keunguan #201B24, pilihan aktif hijau kelabu #34504D, teks
  gading #E3D7BB (bahasa dialog skill), bar beruas 25%, chip ikon cincin
  ganda + 4 berlian, ikon baru timbangan/lemari/pintu/peta.
- Props baru meja_sita/lemari_arsip/jendela_jeruji; props lama, lantai,
  tembok, item (segel berlian Tudor) diperbagus satu palet.

## Dipertahankan v16
- Party control GANTI + perintah IKUT/TUNGGU/SERANG, ritual potion 4 langkah,
  eksplorasi bebas penanda opsional, pacing lambat, kanon api hanya
  Pyromaniac Seq.7 (autotest Seq.8 terkunci), save aman, target limb badan.

## Uji
- Autotest Godot headless: PASS (lihat commit; cek v17 termasuk BFS rute
  spawn->sita->arsip->labirin->gudang/sel->jeruji->bawah->labirin selatan->
  sel bawah->gerbang, semua lantai non-rahasia terjangkau, semua pickup
  terjangkau, jalan nyata lewat pintu sita, furnitur solid, dialog
  petugas/tahanan2, checkpoint lama termigrasi).
- Screenshot: qc/shot-v17-*.png (sita/labirin/selbaru/bawah/petugas/boss/dog).
- Belum diuji: HP fisik, rasa labirin/pacing di tangan Klein, portrait di
  layar kecil.
