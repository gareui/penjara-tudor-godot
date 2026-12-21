# QC v37 — visual + balance (siklus 4 mandat 21 Des 2026)

## Visual
- Model item Garam Segel (`tools/draw_v37.py`, 128×128 keluarga item
  lain): kantong linen 3 nilai + tambalan berjahit, kristal garam
  menyembul berkilau, cap segel lilin merah stempel belah ketupat, tag
  amber Tudor. Tampil sebagai pickup dunia (mengganti poligon v36) dan
  thumbnail menu Item (sebelumnya ikon fallback).
- Sipir Isolasi kind khusus `sipir_isolasi`: sheet explore+battle,
  portrait, mask limb sendiri. Armor baja pucat berpatina hijau,
  kerak garam putih di tepi atas bahu/helm/perisai + bintik garam,
  lelehan patina, mata pucat lelah (tidak pernah tidur), merah segel
  dikusamkan; portrait + cincin kunci jeruji besar + cap segel dada.
  Mekanik/anggota/telegraf mengikuti sipir lewat `_base_kind`, teks
  telegraf khusus (rantai garam / perisai segel). Checkpoint v36
  berkind `sipir` termigrasi per nama; skala fallback 1,55.
- Poles keterbacaan roster 20 aktor (hero/Sela/penjaga/tahanan/
  pemuja/boss/sipir/gema/Sela wraith/anjing/sipir sumur/penakar/
  3 elite/5 NPC): regang nilai menjauhi abu tengah ×1,10, saturasi
  ×1,08, tepi siluet terang digelapkan 1px. Siluet, mask, pivot,
  frame animasi tidak berubah — wajah/pakaian lepas dari latar gelap
  di layar HP.
- Latar battle khusus: Kapel/Gudang Garam (tumpukan kristal, garis
  kapur segel lantai, lilin) dan Lubang Pembuangan (jeruji besar,
  saluran hijau mengalir beranimasi, rantai) — sebelumnya meminjam
  doa/sumur. Semua zona battle + vignette tepi + debu melayang
  deterministik, tengah tetap bersih.
- VFX tabur garam: collect_burst putih saat garam dipakai di battle
  (vs yang tak berdarah) dan eksplorasi (obat).

## Balance / pacing (sim playthrough di autotest)
- Drain lentera 0,22 → 0,16/dtk. Sim membuktikan 0,19 pun masih
  mencekik rute Beyonder 22 mnt (lentera −30 dengan 3 minyak);
  0,16: penuh 10,4 mnt, minyak +40 = 4,2 mnt.
- Rute manusia → pembuangan 14 mnt (tungku sekali, 1 roti, 2 minyak,
  Sela makan sekali): margin lapar/lentera/Sela semua > ambang.
- Rute Beyonder 22 mnt (3 minyak, 2 roti): waras. Lapar 0,10/dtk
  tidak dilonggarkan — tekanan FnH tetap, yang dilonggarkan hanya
  choke lentera yang memaksa backtrack minyak.
- Persediaan dunia diaudit: 7 roti, 5 minyak, 2 garam pickup
  (+NPC/loot) cukup kedua rute tanpa grind.
- Playthrough manusia v36 (tungku→dialog→garam→battle Sipir
  Isolasi→ending pembuangan) dan matriks acak 36 run tetap lulus;
  api Seq.7/party/potion/eksplorasi/audio tidak disentuh.

## Tes
- Autotest PASS 1234 cek, frame explore ~13,7 ms headless,
  matriks 36 run (tumbang 24, hero mati 12, terpusat NG tinggi).
- Cek baru v37: kind khusus + base kind, aset sheet/portrait/model/
  mask termuat (13 mask), telegraf khusus, anggota utuh, migrasi
  checkpoint v36→kind baru, sim pacing manusia/Beyonder, audit
  persediaan. Cek lama disesuaikan: battle bg garam/pembuangan,
  versi checkpoint 37.
- Screenshot qc/v37-after/: karakter37 (hero+Sela+Sipir Isolasi
  eksplorasi), battle37 (telegraf rantai garam + portrait waspada
  berkunci + latar jeruji pembuangan), dialog37, item37 (model garam
  di menu), skilltree37, aset-v37 (contact item/sheet/portrait).
  Audit tombol oob=0 overlap=0 semua; dilihat visual satu per satu.

## Batas jujur
- Belum playtest HP fisik Klein: keterbacaan poles roster dan rasa
  pacing lentera baru menunggu verdict-nya.
- Sheet Sipir Isolasi diturunkan dari pose sipir (identitas warna/
  kerak/kunci), bukan pose gambar-ulang dari nol.
- Label kolom skill tree masih sedikit berimpit di 1280×720
  (warisan v33, tidak memburuk).
