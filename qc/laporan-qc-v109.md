# QC v109 — Kanal Bawah (siklus 76)

Perluasan bermakna, eksplorasi bebas (bukan koridor terkunci):
- Map 56x43 -> 56x50: Kanal Bawah 7 baris selatan, dua pintu masuk
  (Ruang Cuci c5 + Lubang Pembuangan c31), lima ruang terhubung pintu,
  lorong kanal dua baris melingkar, papan nama KANAL/KANAL BAWAH,
  zona + cuaca "air kanal bawah", LDtk dibangun ulang cocok MAP.
- Musuh baru: Anjing Kanal (dog 0.72), Pemuja Air (cultist 1.32),
  Sipir Kanal (sipir 1.60). Persediaan: roti, kasur, penenang, garam,
  peti, daun, minyak. Pickup/enemy append-akhir: indeks checkpoint lama aman.
- Quest pintu air: engkol tanpa pegangan, butuh 1 besi rongsok untuk
  membuka; putar lagi = ending cabang ke-11 "Jalan Kanal" (Sela wajib
  ikut sampai, has_banner+madness>=60 tetap Dipimpin Panji,
  madness>=80 tetap Keluar Tidak Sendiri). Pencapaian "Jalan Kanal"
  (total 27), hitungan ending UI /11.
- Dokumen ke-21 "Catatan kanal bawah": misteri bertahap (air menunggu
  izin, yang keluar tidak dicatat), tanpa menyebut Beyonder/Sequence.
- Subtitle loading shell: "CAPAI KEILAHIAN" diganti
  "JANGAN PERCAYA DINDING" — tidak men-tease keilahian sejak loading.
- Manusia->evidence->potion->Beyonder, api Seq.7 saja, party
  controllable, menu terpisah, skill kosong, lentera anti-pusing,
  audio tanpa static, text diet: tidak berubah.

Autotest: 2177 PASS (map 50 baris, BFS kanal dua pintu, zona, dokumen
tanpa info-dump, pintu air macet tanpa besi -> terbuka dengan besi ->
ending kanal, migrasi checkpoint v108, roundtrip v109; tes lama
hitungan dokumen 21/pencapaian 27/map 50 diselaraskan).
Screenshot 844x390 audit oob=0 overlap=0: kanal109, pintu109, title.

Batas jujur: lantai kanal masih memakai tile batu umum (air kanal
digambar sebagai prop/cuaca, strip air lantai menyusul polish v110);
belum playtest HP fisik Klein.
