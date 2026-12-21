# QC v48 — variasi musuh ranged/area (siklus 15)

## Perubahan
- Spesial musuh tiap giliran ke-4 (2, 6, 10, ...): ranged pemuja
  (sumbu lilin), penakar (rantai ukur), Penjaga Arang (abu balik);
  area sipir sumur (siram ember), boss (hantaman gerbang), gema
  (kepakan kabut). Pemicu = anggota khusus yang bisa dipatahkan.
- Ranged: akurasi + abu buta + JAGA berlaku, sasaran bisa Sela,
  efek samping pikiran/perdarahan/lentera per jenis.
- Area: hero+Sela sekaligus, JAGA mengurangi, JAGA Sela meniadakan
  bagian Sela, efek infeksi/lentera/madness per jenis.
- Chip peringatan JARAK JAUH/AREA giliran sebelumnya + FX proyektil
  melengkung & gelombang area. Terikat/hasut/gentar tetap membatalkan
  atau melemahkan. Api pemain tetap Seq.7 (sumbu = lilin fisik).
- Checkpoint v48; save v47 ke bawah termigrasi. Riset:
  research/riset-v48-fnh-lotm-ranged-area.md.

## Tes
- Autotest PASS 1582 cek (12 cek baru v48: peta ranged/area, pemicu
  anggota nyata semua musuh, ranged jalan/berhenti saat pemicu patah,
  area mengenai hero+Sela, JAGA Sela meniadakan, abu menurunkan
  akurasi ranged, terikat membatalkan, checkpoint v48 + migrasi v47).
- Screenshot 844x390 qc/v48-after/: ranged48 (chip JARAK JAUH
  terbaca), area48 (gelombang siram terlihat), battle46, title —
  audit tombol oob=0 overlap=0 semua; ranged48+area48 dilihat visual.

## Batas jujur
- Belum playtest HP fisik Klein v45-v48; rasa damage spesial
  (ranged 0,9x, area 0,62x) menunggu verdict. Di giliran 6 telegraf
  menang atas spesial. Sprite programmatic, satu penjara, Seq.6.
