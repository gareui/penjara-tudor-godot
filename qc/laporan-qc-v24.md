# QC Penjara Tudor v24 (siklus 9)

## Pola serangan Run Baru+ baru
- Telegraf serangan nasib kini **bergantian dua pola** di Run+ dan
  musuh elite: pola pertama (gelang kunci, ember, rahang ukur, dst)
  lalu pola kedua dengan **anggota pemicu berbeda** (tangan kanan
  penjaga, perisai sipir, tangan kiri pemuja, rahang anjing, panji
  gema, kerudung Sela wraith, tangan gerbang boss, rantai basah
  Sipir Sumur, gulungan Penakar). Anggota pola yang hancur dilewati
  ke pola lain yang masih hidup. Counterplay tetap: potong anggota
  pemicu / JAGA / Segel Nasib.
- **Serangan pola berkala**: Run+ tiap giliran genap, elite tiap 4
  giliran (tidak bertabrakan siklus telegraf 3 giliran). Khas per
  jenis: anjing terkaman kaki+infeksi, pemuja/gema bisikan
  pikiran/madness, Sipir Sumur siraman kepala+infeksi, boss
  hantaman torso+lentera terguncang, lainnya serangan lengan+darah.
  Damage separuh, JAGA tetap mengurangi.

## Musuh elite labirin
- 3 elite baru (append akhir, checkpoint lama aman + ditambahkan
  bila belum ada): **Penjaga Elite Labirin** (labirin selatan,
  skala 1,35), **Anjing Elite Jeruji** (labirin jeruji, 0,95),
  **Pemuja Elite Bawah** (lorong labirin timur, 1,50). HP x1,25 dan
  damage x1,15 di atas skala, eva +0,04, tint hangat + label ELITE
  di eksplorasi, nameplate battle, loot 2 besi + 1 perak,
  pencapaian baru "Penjaga Elite". Semua terjangkau jalan kaki (BFS).

## Senjata/alat baru + crafting sederhana
- **Pisau Sita** di Ruang Sita (model+ikon baru): damage +3,
  peluang sasar anggota non-torso/kepala +12%, torso berdarah
  40%->55%. Pisau kedua jadi besi rongsok.
- **Besi Rongsok** (model+ikon): pickup gudang/labirin
  selatan/sumur bawah, loot elite, loot koin/tubuh.
- **Jebakan Besi** (model+ikon): item battle, mengikat musuh
  1 giliran + damage torso 9 + membatalkan telegraf; ditolak di
  luar battle tanpa membuang item/giliran.
- Crafting tab **Senjata** (tombol RAKIT per baris): 1 besi = 2
  peluru; 2 besi + 1 kain = jebakan besi; 1 daun + 1 minyak = 2
  penenang (**butuh resep** — dari Sela atau dokumen resep dapur
  bawah, yang kini benar-benar mengajarkan resepnya); 1 besi =
  asah Pisau Sita jadi Tajam (+5). Pencapaian "Tangan Sendiri"
  (total 16 pencapaian, Buku dirapatkan).
- Model 128x128 digambar `tools/draw_v24.py` (grid 64 upscale
  NEAREST, tag berlian amber, bayangan kontak) + ikon vektor
  pisau/besi/jebakan/craft satu keluarga.

## Visual battle latar per zona
- Zona asal battle dicatat dari posisi musuh; label zona kecil di
  bawah panel pesan. Latar: sita/arsip (cahaya jendela miring +
  lemari/rak siluet), gudang (tong/peti), jeruji/sel (jeruji
  vertikal + bayang lantai), doa (lingkaran lilin), sumur/timbang
  (sumur + genangan + rantai), labirin (lumut + goresan), tanpa
  denah (panji besar + noda), umum (lengkung/rantai/panji lama).
  Tint dinding/lantai per zona, tengah layar tetap bersih.

## Riset LOTM acting Red Priest diterapkan
- `research/riset-v24-acting-red-priest.md`: acting permukaan
  berulang menyusut (x0,65/pengulangan aksi sama, maks 3 tingkat),
  variasi penuh; digestion dari **umpan balik** — Indra/Gagak baru
  tercerna saat serangan benar kena, Hasutan saat musuh melukai
  dirinya, Konspirasi saat musuh menyerang bayangan, Provoke saat
  musuh benar-benar menyerang; Hunter memakai lingkungan (props
  pertama kali per run = acting kecil). Api tetap Seq.7, ritual
  altar + characteristic tetap.

## Bug hunt NG+/kesulitan/peta/props
- **Checkpoint NG5+HANGUS terpotong clamp**: damage boss 32
  dipotong clamp lama 30 dan skala HP diturunkan dari rasio damage
  (HP menyusut diam-diam). Sekarang clamp diperlebar dan max tiap
  anggota disimpan persis (`limb_max`).
- **Run baru tidak membersihkan checkpoint lama**: LANJUT bisa
  memuat run sebelumnya sesudah memulai Run Baru+. Sekarang
  checkpoint dibersihkan saat run baru dimulai.
- **Hapus peta menembus cap**: penghapus membelah coretan jadi
  segmen, jumlah bisa melewati cap 140 dalam sesi. Sekarang
  dipotong ke 140 terbaru.
- **Cooldown props masa depan**: save diedit dengan waktu cooldown
  > run_time membuat cermin/timba terkunci nyaris abadi; disanitasi
  terhadap run_time saat load.
- **Pending Gagak Api hilang sebelum kena**: `_confirm_target`
  membersihkan pending sebelum `_attack_limb`, sehingga acting
  umpan balik tidak akan pernah terbayar di gameplay nyata.
- Checkpoint v24 menyimpan senjata/acting/elite/tele_count;
  checkpoint v23 termigrasi (elite ditambahkan, senjata kosong).

## Bukti run
- `AUTOTEST PASS 837 cek` (v23: 769), frame explore rata-rata
  ~7,9 ms headless.
- Screenshot 1280x720 `qc/shot-v24-{elite24,craft24,items24,
  zonesita24,zonejeruji24,zonedoa24,zonesumur24,zonetanpa24,
  eliteexplore24}.png` + 844x390 craft/items, audit tombol
  oob=0 overlap=0 semua; audit yang sama di autotest teks besar.
  Dari screenshot diperbaiki: nameplate elite terpotong
  ("PENJAGA ELITE LABI"), label zona tertutup panel pesan,
  judul/deskripsi baris menu bertumpuk (langkah baris dinamis).
- Export Web PCK 2.172.148 byte (v23 2.147.976); verifikasi
  terkuat: autotest dari PCK hasil export (`--main-pack
  docs/index.pck -- --autotest`) = `AUTOTEST PASS 837 cek`.

## Batas jujur
- Elite memakai sheet kind asalnya (tint+label+nameplate), belum
  sheet khusus seperti miniboss v22. Crafting hanya 4 resep di tab
  Senjata, tanpa stasiun fisik. Latar zona adalah siluet props di
  belakang aktor, bukan ruangan 3D/isometrik baru. Acting
  anti-grind membuat spam satu skill jauh lebih lambat — disengaja,
  tapi belum diuji rasa pacing-nya di HP fisik Klein. Belum diuji
  di HP fisik.
