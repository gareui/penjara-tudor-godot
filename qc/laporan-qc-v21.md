# Laporan QC v21 siklus 6 — status tubuh, tidur/koin, telegraf, sumur vertikal

Riset: `research/riset-v21-fnh-lotm-status.md` (FnH status/telegraf/save,
LOTM Hunter hemostatik/Danger Intuition). Semua aset/teks orisinal.

## Status tubuh/infeksi/perdarahan
- Perdarahan bertahap ringan/berat: menguras tubuh di eksplorasi (lebih
  cepat saat bergerak) dan per giliran battle; kain menurunkan satu
  tahap (berat butuh dua kain); damage/kecepatan turun saat berat.
- Infeksi per anggota (lengan/kaki) tahap 1–3: pikiran terkuras, tahap 2
  melemahkan anggota itu (kaki lambat / lengan damage turun), tahap 3
  menguras tubuh. Daun pahit (item baru, model `item_daun.png`) obatnya:
  tahap −2. SEBELUMNYA infeksi adalah timer mati 150 detik tanpa obat
  sama sekali — bug counterplay, kini tertutup.
- Status terbaca di HUD (berdarah berat / infeksi kaki 2/3), menu,
  profil, dan kondisi potret; anggota nyaris patah ikut tercatat.

## Tidur/save berisiko + koin nasib
- Taruhan koin tidur dinamis dan terbaca sebelum lempar: tidur pertama
  aman; berdarah/infeksi = tidur bukan obat (heal kecil, infeksi maju);
  Sela hidup berjaga = kalah coin tetap checkpoint tapi lapar berdua
  dibayar; kasur yang sama berulang dicatat patroli.
- Koin baru: peti jebakan ruang timbang (menang daun/kain/perak, kalah
  berdarah + infeksi kaki). Taruhan koin battle menyebut nama serangan
  nasibnya; Beyonder (Danger Intuition) menanggung damage lebih kecil.

## Musuh telegraf
- Semua jenis musuh menelegraf serangan nasib lewat anggota pemicunya:
  gelang kunci (penjaga), rantai borgol (sipir), lentera lilin (pemuja),
  ekor sengat (anjing), sayap kabut (gema), rantai (Sela wraith),
  topeng (boss). Anggota pemicu berdenyut amber di badan musuh;
  menghancurkannya selama jendela telegraf membatalkan serangan nasib.
  JAGA, rantai Sela, Konspirasi, dan Transformasi Api tetap meniadakan.
- Kalah coin battle kini per jenis: sengat = infeksi kaki, lentera =
  pikiran/madness, kabut = madness, rantai borgol = lengan berdarah.
- Danger Intuition Hunter: peringatan arah niat bermusuhan di eksplorasi.

## Labirin vertikal + rahasia kedua + rute bukti alternatif
- Peta 56×34 → 56×43: sumur vertikal selatan (shaft + landing), Sumur
  Bawah (kasur, daun, kain, roti, retak sumur), Ruang Timbang Bawah
  rahasia kedua via retak sumur (peti jebakan, dokumen ke-10, daun).
  Area lama persis di koordinat sama; LDtk dibangun ulang 56×43.
- Rute bukti alternatif: catatan penjaga (bukti 2) di landing sumur,
  bahan potion (bukti 5) di vault timbang. Jalur kedua yang diambil
  memberi persediaan (daun+kain), bukan bukti/characteristic ganda.
- Miniboss baru: Sipir Sumur (sipir skala 1,7, selempang amber + gelang
  rantai, characteristic + daun) dan Penakar Rantai (penjaga manusia
  skala 1,25, segel merah + gelang kunci, tanpa characteristic).

## Visual roster/props/ikon
- `tools/draw_v21.py`: model daun pahit + prop sumur (bibir batu, mulut
  hitam, rantai, ember) digambar di grid akhir, 11–12 warna opak.
- Strip siluet hitam roster `qc/siluet-v21.png` + contact 2×: massa
  tubuh 8 tokoh terbaca beda tanpa warna (topi hero, kolom+perisai
  sipir, sayap gema, anjing berkaki empat). Tinjauan mandiri, bukan uji
  buta manusia.
- Ikon vektor baru daun/sumur/patah (beda siluet dari leaf/infection).
- Dari screenshot ditemukan & diperbaiki: teks menu item 8 baris dan
  profil tumpang di layar kecil, label vault terlalu padat.

## Bug hunt ekonomi/softlock
- BFS autotest: semua pintu terjangkau, kunci + gerbang + altar
  terjangkau, sumur terjangkau jalan kaki, vault hanya via retak,
  tidak ada pickup/musuh di petak solid (selain furnitur sita yang
  memang solid), persediaan daun/kain/kasur cukup.
- Bukti jalur kedua tidak menggandakan bukti/characteristic; loot
  tong/peti/musuh kini bisa daun; checkpoint v21 menyimpan tahap
  status, checkpoint lama bool termigrasi tahap 1, musuh baru
  ditambahkan ke checkpoint lama tanpa duplikat.

## Bukti uji
- Autotest headless: **PASS 647 cek** (50 cek v21 baru), frame explore
  headless ~7,5 ms.
- Screenshot 844×390 di `qc/shot-v21-*.png` (sumur, secret2, miniboss,
  status, coinjebakan, telegraphdog, menu, profile, battle), audit
  tombol oob=0 overlap=0, dilihat manual.

## Batas jujur
- Belum diuji di HP fisik; frame time headless xvfb.
- Miniboss memakai sheet sipir/penjaga yang ada + overlay selempang/
  segel, bukan sheet baru; siluet dasarnya sama dengan jenisnya.
- Last stand musuh FnH tidak diterapkan (menghukum tanpa counterplay).
- Infeksi tahap 3 tidak lagi timer mati instan, tapi tetap menguras
  tubuh sampai daun ditemukan.
