# QC v41 — riset FnH/LOTM + balance + bug hunt + audit HP (siklus 8)

## Riset (research/riset-v41-fnh-lotm.md)
- FnH: lumpuhkan anggota pemicu telegraf/koin, Guard pemimpin, Last Stand.
- LOTM Red Priest: Hunter amati/pakai lingkungan, Provoker pahami target
  + provokasi yang lebih kuat, api hanya Pyromaniac Seq 7.

## Diterapkan
- Last Stand: elite/miniboss/boss/Sipir Isolasi 30% menerjang sekali saat
  tumbang; JAGA meniadakan; tidak pernah membunuh (body min 1).
- Jurus api SP -2 di Kapel Garam/Dapur Bawah/Ruang Doa Bawah (api yang
  sudah ada mengurangi biaya); harga penuh di tempat lain.
- Acting Hunter: diam mendengar di corong Sel Dengar = digestion Hunter.
- Balance skill tree: Indra SP 4->3, Jejak CD 1->2, Tantang SP 6->5.
  Matriks acak 36 run: foe tumbang 24 / hero mati 12 (sebanding v38-v40,
  tidak ada lonjakan kesulitan).

## Bug hunt semua ending/rute
Autotest baru: Last Stand 12x tidak membunuh; semua musuh battle+JAGA
aman; semua 14 skill Seq 6 dicoba tanpa crash; api tetap terkunci Seq 9;
7 ending gerbang unik (manusia/berdua/gila/panji/panji_gila/pyromaniac/
conspirer; pembuangan+panji_dibakar+mati tercakup cek lama); checkpoint
v41 + migrasi v40. Total AUTOTEST PASS 1436 cek (v40: 1354).

## Audit 844x390 semua layar
24 layar f41_* (title/explore/Sel Dengar/dialog/battle/telegraf/
miniboss/boss/menu/profil/jurnal/ritual/koin/popup/prolog/dokumen/
skill tree/peta/item/craft/ending/pengaturan/party) — semua audit
tombol oob=0 overlap=0, screenshot `qc/v41-after/`, title+skill tree
dilihat visual (label v41, pohon terbaca).

## Performa
Frame explore headless ~14,3-14,8 ms (indikator terbatas, bukan FPS HP).
Cache lama dipertahankan (prop/obor/marker/limb, darkness ringan,
musuh jauh tidur, redraw statis 30fps).

## Batas jujur
- Belum playtest HP fisik Klein; rasa Last Stand/telegraf menunggu verdict.
- Matriks balance kecil (36 run acak); perubahan SP/CD konservatif.
