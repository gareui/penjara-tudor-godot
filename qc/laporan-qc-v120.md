# Laporan QC v120 — Penjara Tudor

Siklus mandat Klein 21 Des 2026 sampai 22:00 WIB. Basis v119 live
(commit 31c94c6, autotest 2606). Link: https://gareui.github.io/penjara-tudor-godot/?v=120

## Temuan audit + perbaikan nyata

1. **Input ganda mouse↔touch** — emulasi silang Godot aktif dua arah
   sementara `_input()` menangani touch dan mouse asli: satu ketuk bisa
   jadi dua event, analog bocor sesudah menekan tombol. Emulasi
   dimatikan dua arah di `project.godot`.
2. **Tombol basi lintas state** — `_action()` hampir tanpa guard;
   ditambah guard state untuk semua aksi menu/battle/dialog/ritual/
   koin/craft/party, tombol dibersihkan saat transisi
   battle/koin/mati/ending, analog di-reset saat mati/ending.
3. **Refund SP batal target salah** — api refund 9 padahal biaya 10
   (zona api 8) = loop SP gratis di zona api; Ramalan/Lempar Koin
   tidak refund. Satu sumber biaya `_pending_cost120`, refund persis
   + cooldown batal dibersihkan.
4. **Musuh sekarat dieksploitasi** — item/kabur saat `death_t > 0`
   kini ditolak, tidak memberi giliran musuh mati.
5. **Sasaran Sela hancur membuang giliran** — kini pilih ulang,
   giliran Sela utuh, musuh tidak dapat giliran gratis.
6. **Save korup/NaN** — `_num/_int` menolak NaN/Inf; save meta atomik
   tmp+rename.
7. **Kanvas peta multi-touch** — melepas jari lain tidak lagi menutup
   coretan peta.
8. **Skill musuh menelan pola elite** — skill pathway elite digeser ke
   giliran 5/9/13… agar pola elite giliran kelipatan 4 tetap hidup
   (ditemukan autotest lama "serangan pola elite").

## Advice Klein yang dilengkapi

- **Party maksimal 4** — hero + Sela + 2 rekrut (Bram senapan tua,
  Tahanan Sel Baru pisau sel, Pengikis Garam garam segel anti-wraith).
  Rekrut via dialog (roti/perak/quest garam), tolak penuh/duplikat,
  kelola perintah SERANG/IKUT/TUNGGU + lepas di TAS > Loadout, bust
  party 4 di menu, formasi explore y-sort + battle baris belakang,
  anggota ekstra menyerang di battle dan bisa tumbang (madness +14),
  save/load/fuzz party.
- **Skill luar pertarungan** — semua skill terpelajari punya fungsi
  nyata via tombol PAKAI LUAR BATTLE di panel Skill: jebakan koridor,
  indra/ramalan eksplorasi, samar stealth, provoke sosial (suap
  Petugas -1), api Seq.7 lentera+bonus rakitan, Reader/Seer
  mind/acting/kertas/tukar tempat. Cooldown 25 dtk anti-spam.
  Api tetap hanya Pyromaniac Seq.7 — ditolak sebelum Seq.7 dan untuk
  Reader/Seer (autotest).
- **Musuh berpathway memakai skill** — cultist Pyromaniac Seq.7 api,
  cultist elite/boss Conspirer Seq.6 hasutan/konspirasi, wraith
  Magician Seq.7 pengalihan, sipir Reader Student/Detective
  tanda/simpulan. Tiap 4 giliran (elite digeser), cooldown, JAGA
  memotong efek separuh. Tag MANUSIA / MONSTER / BEYONDER + pathway
  terbaca di battle. Anjing monster + penjaga manusia biasa tanpa
  pathway skill.
- **Drop monster/Beyonder (canon LOTM, riset wiki)** — Beyonder mati
  meninggalkan characteristic yang mengendap + bahan utama potion
  pathway-nya; monster menjatuhkan bahan potion; manusia biasa tanpa
  characteristic. Elite/boss Beyonder pasti artefak tersegel, Beyonder
  biasa 35%. Bahan bisa dijual perak (harga per tier Sequence) atau
  2 bahan jalur sendiri mengganti characteristic di ritual naik
  Sequence (canon: characteristic = gabungan bahan utama).
  - Nama bahan canon dari wiki: Blood Red Chestnut, Crystal of
    Activated Marsh, Magma Elf Core, Fire Salamander Gland, Black
    Hunting Spider Composite Eyes (Red Priest); Worm of Book Biting,
    Knowledge Addiction Root, Brain of a Naga Priest, Liver of a
    Six-Armed Naga, Scalp of a Deep Sea Naga (White Tower/Reader);
    Lavos Squid's Blood, Star Crystal, Human-Faced Rose, Hornacis
    Gray Mountain Goat Horn, Mist Treant's True Root, Human-Skinned
    Shadow's Characteristic (Fool/Seer).
  - Artefak tersegel Tudor = **kreasi fan** (ditandai di UI):
    Lentera Daging Tudor (Grade 3, lentera -30% drain, samping
    madness saat gelap), Rantai Penakar (Grade 3, ikat +1 giliran,
    samping lapar +20%), Topeng Sipir Besi (Grade 2, radius lihat
    musuh -20%, samping pikiran drain), Jantung Panji Kecil (Grade 2,
    party DMG +2, samping madness naik pelan). Satu aktif di Loadout.
  - Sumber riset: Lord of the Mysteries Wiki (Fandom) — Beyonder
    Characteristics, Sealed Artifact, List of Mysticism Ingredients,
    Red Priest Pathway/Advancement, White Tower Pathway/Advancement,
    Creatures and Plants.
- **Visual** — props tong (papan vertikal, hoop besi, highlight
  lentera), peti (papan, paku, engsel, gembok), rantai mata bergantian
  berayun; pisau (bilah highlight, guard, gagang lilit) dan senapan
  (laras, popor, pelatuk, magasin) detail overlay; portrait
  ekspresi/shading rim amber sisi lentera + bayangan sisi jauh +
  alis/mulut waspada/lelah + aksen warna unik per karakter; luka gore
  genangan/tetes/streak menurut HP, buntung stump gelap-merah +
  tetes darah (foe, hero, party); dunia hidup aktivitas NPC (Bram
  senapan waspada, Garam mengikis percik garam, Pemuja lilin, Petugas/
  Juru Arsip timbangan berayun, Tahanan rantai berayun) + debu/kabut
  melayang. Komposisi battle party 4 baris belakang, hero/Sela geser
  kanan, foe kanan bebas target limb.

## Balance/performa

- Pacing explore TUDOR 600 dtk tanpa makan/minyak: lapar, lentera,
  pikiran dalam rentang masuk akal (autotest).
- Matriks v27: 36 run, musuh tumbang 27, hero mati 9; SANTAI selalu
  menang, HANGUS tetap mematikan. Party 4 + drop bahan membuat run
  lebih kuat — diimbangi skill musuh pathway + anggota party bisa
  tumbang. Perlu verdict playtest Klein apakah terlalu mudah.
- Frame explore headless rata-rata ±26 ms (naik dari ±18 ms karena
  overlay visual/debu; masih jauh di bawah 50 ms). PCK ±4,2 MB.

## QC

- Autotest: **2683 cek PASS** (termasuk party cap/order/lepas/fuzz,
  skill luar tiap kelompok + penolakan api, skill musuh pathway +
  cooldown, drop pasti Beyonder/monster/manusia, artefak, ritual
  bahan, save/load bahan/artefak/party, geometri 16 layar).
- Screenshot: 16 layar utama × 844×390 + 740×360 di `qc/v120-after/`
  (title/explore/battle/boss/dialog/menu/skill/ritual/coin/settings/
  ending/party/partybattle/loadout/props/ekspresi), audit tombol
  OOB/overlap = 0 semua. Audit visual mata: formasi battle party 4,
  tag pathway, bust party 4, tombol PAKAI LUAR BATTLE diperbaiki
  sesudah screenshot pertama (overlap/clipping ditemukan dan dibetulkan).
- Checkpoint v120, migrasi save v119 teruji.

## Batas jujur / sisa siklus berikut

- Autotest/headless tidak membuktikan rasa audio, kenyamanan lentera,
  ekspresi, gore, atau fun di HP fisik — verdict Klein final.
- Sprite party ekstra memakai sheet explore NPC yang sama (bukan sheet
  battle khusus); portrait bust memakai portrait NPC.
- Artefak tersegel baru 4 kreasi fan grade 3/2; belum ada artefak
  grade 1/0, belum bisa dirakit/dimurnikan jadi characteristic.
- Bahan potion belum dipakai crafting gear (baru jual + ritual);
  resep gear berbahan canon bisa jadi siklus berikut.
- Frame headless naik ±8 ms; perlu cek FPS HP fisik saat party 4 +
  banyak musuh.
