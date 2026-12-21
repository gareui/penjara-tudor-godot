# QC v35 — lingkungan/props/item/ikon/UI menyusul karakter v34 (siklus 2 mandat 21 Des 2026)

## Audit sebelum (v34)
- Lantai tekstur mean RGB ~40 lalu ditint LUT gelap lagi: eksplorasi nyaris
  hitam, karakter tenggelam, props melayang dengan tint tetap ~0.85.
- Lantai & tembok pola bata sama; latar battle wallpaper datar berulang.
- Props/item gaya lama: siluet kecil, tanpa volume bidang atas/sisi.
- NPC Bram/petugas/garam/tahanan2/pemuja memakai sheet aktor terdekat
  (Bram=guard, garam/tahanan2=prisoner sama persis).
- Portrait satu ekspresi; telegraf musuh idle (ancaman hanya lingkaran).
- Label versi title tertinggal "v30".
- Bukti: qc/v35-before/ (explore/dialog/bossbattle/party/target/gudang/
  items/sita).

## Perubahan (tools/draw_v35.py di atas painter v34, dimensi file tetap)
- floor_stone: lempeng besar berbevel, nilai tengah terang (LUT yang
  menggelapkan), satu lempeng per tile (kuadran tekstur), retak/lumut jarang.
- wall_stone: balok ashlar besar berselang, lebih dingin/gelap dari lantai.
- 12 props (tong/peti/kasur/altar/tulang/rantai/obor/meja sita+ timbangan
  bersegel/lemari/rak/jendela jeruji/sumur) + 18 item: siluet besar
  bervolume 3 nilai (atas terang, muka tengah, sisi gelap), outline bakar
  + rim amber kiri, bayangan kontak, penanda fungsi (gigi kunci patah,
  segel dokumen, tetes minyak amber, tag belah ketupat Tudor).
  Contact: qc/lingkungan-v35.png, qc/item-v35.png.
- Sheet eksplorasi NPC khusus 5: Bram (tua berjanggut, topi, gelang kunci),
  petugas (ramping biru, epaulet), garam (bertudung, kantong garam),
  tahanan2 (belenggu), pemuja sekarat (bungkuk dalam). qc/npc-v35.png.
- Portrait waspada/lelah 7 tokoh (hero/Sela/Bram/petugas/tahanan2/pemuja/
  garam): alis+mulut digambar ulang, kelopak/bawah mata lelah; dipilih
  keadaan nyata (madness/mind tinggi-rendah, lapar, lentera padam, lapar/
  pikiran Sela), bukan acak. qc/portrait-ekspresi-v35.png.
- Lighting: tint props/item/NPC/pintu/rantai mengikuti brightness LUT yang
  sama (dekat lentera hangat, jauh ungu gelap); inti darkness terbaca lebih
  lebar (radius lentera 27%/13% terkunci tidak berubah); kolam cahaya
  hangat di kaki hero/Sela; rim amber halo aktor sisi lentera.
  LUT per-piksel shader TIDAK dipasang: tint per-objek dari brightness yang
  sama memberi hasil setara tanpa risiko performa/kompatibilitas web;
  dicatat sebagai batas jujur.
- Battle: dinding region bergeser per kolom, lantai perspektif 4 pita
  menyempit ke horizon + garis sambungan titik hilang; telegraf memakai
  pose antisipasi serangan (baris serangan F0/F1) + busur ayun dari anggota
  pemicu; busur tebasan hero hanya di jendela kontak pose F3-F4.
- Pintu bervolume: kusen kayu 3 nilai, ambang batu terang, engsel besi,
  tint LUT.
- Konten kecil: 3 persediaan jalan buntu (kain labirin selatan barat,
  minyak sel timur bawah, daun gudang bawah) append akhir daftar pickup —
  denah/pacing/eksplorasi bebas/indeks checkpoint lama tidak berubah.
- Label title v35; checkpoint v35 (v34 ke bawah termigrasi, autotest).

## Tes
- Autotest headless PASS 1186 cek, frame explore ~11,8 ms. Cek baru v35:
  sheet NPC 5, portrait ekspresi 4 sampel, dimensi aset, lantai tidak
  nyaris hitam, tint props jarak cahaya + hue ungu jauh, dialog
  waspada/lelah/netral, persediaan baru, checkpoint v35 + migrasi v34.
- Screenshot sesudah qc/v35-after/: explore, sita35 (Ruang Sita+petugas),
  garam35, gudang, dialog, dialoglelah35, bossbattle, target, party,
  elite24 (telegraf pose), items24 + f29 explore/dialog/target (844x390);
  audit tombol oob/overlap 0 semua.
- Mekanik utuh per autotest: manusia→6 bukti→Beyonder, party/potion,
  api terkunci <Seq.7, skill tree, audio tanpa static (tidak disentuh),
  save/checkpoint migrasi.

## Batas jujur
- Masih prosedural polygon pixel, bukan hand-painted; rak buku agak cerah
  dibanding ruangan, latar battle umum masih sederhana.
- LUT per-piksel shader belum; tint per-objek (lantai/tembok per tile,
  props/item/NPC per objek) — aktor sendiri tidak ditint jarak.
- Hero di sel awal sebagian tertutup tembok muka (y-sort, sama v34).
- Belum playtest HP Klein.

## Saran siklus berikutnya
1. Shader LUT per-piksel untuk aktor/props bila performa web terbukti aman,
   atau tint aktor jarak jauh.
2. Variasi lantai/tembok per zona sebagai tekstur (bukan overlay saja).
3. Portrait ekspresi musuh battle + sprite NPC battle bila NPC bisa dilawan.
