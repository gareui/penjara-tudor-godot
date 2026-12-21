# QC v36 — perluasan + balance (siklus 3 mandat 21 Des 2026)

## Perluasan (sayap barat-daya, diukir dari batu kosong)
- Koordinat lama tidak bergeser: baris 33-41 kolom 35-55 utuh, pickup/
  musuh baru append akhir daftar, tile baru hanya ./+/#/T/o/J.
- 5 zona bermakna: Dapur Bawah (roti/tong/tungku, Penjaga+Anjing
  Dapur), Ruang Isolasi (NPC tahanan isolasi), Kapel Garam (Pemuja
  Elite Kapel, penenang, dokumen ke-11 "Daftar dapur bawah", garam),
  Gudang Garam (garam/peti/kasur), Lubang Pembuangan (Sipir Isolasi
  menjaga jeruji).
- Item Garam Segel: luar battle bleed-1/infect-1/madness-8 (anti-buang
  saat bersih), battle vs wraith/Sela wraith/cultist 14 torso+deterred,
  kunci jeruji pembuangan. Sumber: kapel, gudang, NPC (2), loot sipir.
- Quest NPC isolasi: beri roti -> 2 garam + pikiran; renggut ->
  characteristic+garam, pikiran/madness jatuh; jejak pilihan + epilog.
- Ending ke-10 JALAN PEMBUANGAN: Sipir Isolasi mati + 1 garam
  dikonsumsi + Sela dekat (tidak ditinggal); panji+madness>=60 tetap
  panji_gila, madness>=80 tetap gila. Pencapaian ke-19.
- Tungku dapur sekali pakai: lapar+14, acting Hunter (lingkungan/
  makanan) atau Pyromaniac (api kecil ditahan), anti-spam.

## Visual
- Lantai per zona: papan+jelaga dapur, garis kapur/hitungan isolasi,
  kristal/tumpukan garam kapel+gudang, aliran/genangan hijau
  pembuangan. Tint tembok per zona (hangat/dingin/pucat/krem/hijau).
- Cuaca+suara zona (jelaga/angin sel/debu garam/tetes pembuangan,
  SFX lama, tanpa static) + latar battle per zona (gudang/jeruji/
  doa/sumur).
- Tint aktor menurut jarak cahaya (musuh/NPC/Sela) dengan lantai
  minimum siluet terbaca — ancaman terlihat sebelum kontak.
- Portrait ekspresi battle kanan atas: WASPADA saat telegraf, LELAH
  saat torso+kepala sekarat, netral selain itu.
- LDtk dibangun ulang dari MAP baru (tools/build_ldtk_level.py).

## Balance skill tree / pacing
- Poin digestion 50%->40% (pilihan node di tengah Sequence).
- Gagak Api CD 2->3, SP 9->10; Jejak CD 2->1; Tantang CD 3->2.
- Dapur menambah makanan berisiko (dijaga), drain tidak dilonggarkan.

## Tes
- Autotest PASS 1221-1223 cek (jumlah cek kondisional), matriks acak
  36 run, frame explore ~13-14 ms headless.
- Cek baru v36: BFS sayap baru, 5 nama zona, cuaca/battle-bg/tint
  tembok+tint aktor, balance CD/SP, poin digestion 40%, playthrough
  manusia (tungku->dialog roti->garam obat/anti-buang->pembuangan
  ditolak saat sipir hidup->battle Sipir Isolasi->loot->Sela jauh
  ditolak->ending pembuangan+garam berkurang+meta tercatat),
  checkpoint v36 roundtrip + migrasi v35 (roster baru spawn).
- Bug ditemukan+diperbaiki saat QC: jendela J solid menutup pintu
  pembuangan; pintu kapel menghadap tembok; tungku tertutup tembok
  selatan; label WASPADA portrait terpotong; playthrough boss v26
  flaky RNG -> seed tetap di tes.
- Screenshot qc/v36-after/: dapur36, isolasi36, kapel36,
  pembuangan36, battle36 (Sipir Isolasi telegraf+portrait waspada),
  dialog36, skilltree36 (Gagak Api 10 SP CD 3), peta36; audit tombol
  oob=0 overlap=0 semua. Dilihat visual satu per satu.

## Batas jujur
- Belum playtest HP fisik Klein: rasa pacing dapur, sulit Sipir
  Isolasi sebagai manusia, dan keterbacaan tint jarak di layar kecil
  menunggu verdict-nya.
- Menu item garam memakai ikon fallback (belum ada model item_garam).
- Portrait battle memakai portrait kind dasar (sipir), bukan sheet
  khusus Sipir Isolasi.
