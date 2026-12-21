# QC Penjara Tudor v30 — revisi screenshot Klein

- Penyebab desync: animasi jalan maju dari input walau posisi tertahan tembok; fase jalan Sela 9x kecepatan posisi; musuh selalu dianggap bergerak. Sekarang hero/Sela/musuh memakai perpindahan aktual untuk moving + fase kaki.
- Dialog: kamera dunia digeser kiri (tokoh aktif ~30% lebar), portrait diperkecil utuh, pilihan 2 kolom kanan; sprite dunia tidak tertutup.
- Skala: muka tembok menghadap lantai menjulang 58px ala FnH, aktor eksplorasi 134->118px, kaki tetap di lantai/y-sort.
- Altar: ritual naik Sequence bisa di tempat aman via TAS > Bukti > Ritual di tempat aman (lentera -15, madness +3); potion pertama tetap altar bukti.
- Acting non-tempur terbaca per Sequence di tab Bukti; cermin (Conspirer/Provoker), lilin doa (Pyromaniac), bicara Sela (Provoker/Conspirer) memberi acting sosial/lingkungan.
- Skill baru: Jejak Hunter Seq.9, Ejek Luka Provoker Seq.8, Api Padat Pyromaniac Seq.7; animasi masing-masing. Gagak Api digambar sebagai gagak api terbang menyambar (badan/paruh/sayap mengepak/ekor bara), bukan semburan/pilar.
- Autotest: PASS 1115 cek (10 cek v30 baru). Screenshot 844x390 audit tombol oob=0 overlap=0: dialog/explore/acting/skill/gagak.
- Batas: gagak prosedural vektor-pixel, bukan sheet frame; tembok tinggi hanya muka menghadap lantai; belum playtest HP fisik Klein.
