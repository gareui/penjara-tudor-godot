# Laporan QC v121 — Penjara Tudor

Siklus mandat Klein 21 Des 2026 sampai 22:00 WIB. Basis v120 live
(commit db2514d, autotest 2683). Link: https://gareui.github.io/penjara-tudor-godot/?v=121

## Advice Klein yang dilengkapi (sisa v120)

- **Artefak tersegel lifecycle** — halaman baru Rakit > Artefak &
  Bahan, semua di stasiun fisik:
  - Rakit (Bengkel/Racik): 2 bahan potion jalur sendiri + 2 perak +
    1 garam → artefak fan belum dimiliki Lv.1. Ditandai di UI/pesan
    bukan cara Paragon canon (canon: rakitan artefak butuh Paragon
    Seq.6+; cara Tudor ini kreasi fan).
  - Murnikan (Meja Racik): artefak cadangan (non-aktif) →
    characteristic +1 + perak segrade×2. Canon wiki: artefak yang
    dimurnikan/dihancurkan mengembalikan characteristic/bahan utama.
  - Tingkatkan (Bengkel): artefak aktif Lv.1→3, 1 bahan jalur +
    perak segrade; efek naik (lentera drain, party DMG Jantung,
    radius lihat Topeng), efek samping naik 1,5×/2×.
  - Segel garam (Meja Racik): 2 garam + 1 kain, samping artefak
    aktif -70%. Canon wiki: samping bisa dikurangi, tidak pernah
    hilang total — sisa 30% tetap menagih.
  - Manusia biasa ditolak (evidence dulu), tanpa stasiun ditolak.
  - Loadout jelas: nama + Lv + status samping tersegel, bahan
    potion total + jumlah jalur sendiri.
- **Gear berbahan potion/characteristic** — 6 resep fan baru di
  halaman Jalur: senjata Seq.7 (1 besi + 1 bahan jalur Seq.7+,
  DMG+5) dan armor Seq.6 (2 kain + 1 bahan jalur Seq.6) per
  pathway: Belati Magma/Mantel Salamander (Red Priest), Pena
  Naga/Jubah Kulit Naga (Reader), Kartu Kabut/Jubah Kulit Bayangan
  (Seer). Bahan terlemah dikonsumsi dulu. Lintas pathway/sequence
  ditolak logika. Nama bahan tetap canon v120; gear-nya fan.
- **Party ekstra sheet battle khusus** — Bram senapan tua + pistol
  sita, Tahanan pisau sel, Pengikis kantong garam + percik segel;
  aksen warna khas, ekspresi WASPADA/LELAH menurut HP, pose lunge
  saat menyerang, formasi explore/battle berjenjang rapi. Luka
  buntung per anggota: HP <40% saat kena → luka permanen run ini,
  damage -30%, stump + tetes gore di explore/battle, tersimpan save.
- **Props/senjata detail** — tong tetes air + genangan berdenyut,
  peti debu melayang, rantai berayun + kilau berjalan; pisau,
  pistol (baru), senapan detail overlay konsisten di
  explore/battle/loadout.
- **Dunia hidup** — NPC jadwal kerja/istirahat/waspada berganti
  tiap ±45 dtk offset per tokoh (aktivitas penuh saat kerja, chip
  waspada, "z" istirahat); reaksi dialog satu baris ke
  pathway/Sequence, party 4, quest garam/arsip selesai, artefak
  aktif. Suara lingkungan zona + kabut/air/rantai gerak v120 tetap.
- **Skill luar battle audit** — autotest menjalankan semua 36 skill
  (14 Red Priest + 11 Reader + 11 Seer) di luar battle: semua
  fungsi nyata. Celah ditemukan+ditutup: skill luar battle belum
  cek pathway — Reader/Seer dengan skill api (save korup) kini
  ditolak logika; api tetap hanya Pyromaniac Seq.7. Tantang kini
  eksplisit (berjaga+sosial), bukan fallback generik.
- **Musuh pathway counter jelas** — pill counter di bawah tag
  BEYONDER: api → JAGA/patahkan tangan/abu; hasutan → JAGA/
  penenang/cepat; pengalihan → garam/JAGA/waspada; simpulan →
  ganti sasaran/abu/JAGA.
- **Drop balance** — artefak Beyonder biasa 35%→25% (elite/boss
  tetap pasti), cap bahan 9 per jenis anti-farm.
- **Loadout party 4** — 11 baris tidak lagi menimpa pesan bawah
  (overflow sejak v120 diperbaiki, terlihat di screenshot).

## Riset

Lord of the Mysteries Wiki (Fandom) — Sealed Artifact: artefak
dimurnikan/dihancurkan mengembalikan characteristic/bahan utama;
samping bisa dikurangi (Artisan/Death Seq.4+) tapi selalu ada sisa;
rakitan canon oleh Paragon Seq.6+. Prosedur Tudor (rakit bengkel,
segel garam) ditandai fan di UI, tidak diklaim canon. Tidak ada
nama canon baru; gear/artefak Tudor tetap kreasi fan.

## QC

- Autotest: **2721 cek PASS** (2683 v120 + 38 baru: playthrough
  party4+artefak+crafting gear bahan, rakit/tingkat/segel/murni
  artefak + penolakan manusia/tanpa stasiun/lintas pathway, audit
  36 skill luar battle + guard api Seer, counter musuh, reaksi +
  jadwal NPC, luka party, checkpoint v121 + migrasi v120 + fuzz
  tingkat/segel/luka, cap bahan, geometri 23 layar × 844×390 +
  740×360 OOB/overlap 0).
- Screenshot 844×390 di `qc/v121-after/`: party, partybattle,
  musuh (counter Reader), rakit artefak, loadout Lv/segel, props,
  ekspresi/reaksi dialog. Audit tombol OOB/overlap 0 semua.
  Audit mata: counter pill dipendekkan (terpotong), overlay
  senapan Bram dikecilkan, loadout overflow diperbaiki — semua
  sesudah screenshot pertama.
- Frame explore headless rata-rata ±18-19 ms (<50 ms).

## Batas jujur / sisa

- Sprite party ekstra tetap sheet explore NPC + overlay senjata
  khas (bukan sheet battle terpisah per frame); portrait bust
  tetap portrait NPC.
- Artefak tetap 4 kreasi fan grade 3/2; belum grade 1/0.
- Jadwal NPC visual/dialog saja; NPC tidak berpindah ruangan.
- Autotest/headless tidak membuktikan rasa audio, kenyamanan
  lentera, ekspresi, gore, atau fun di HP fisik — verdict Klein
  final, terutama balance party4+gear bahan+artefak Lv.3.
