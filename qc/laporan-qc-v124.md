# QC v124 — Ingatan NPC jangka panjang + sheet varian + declutter elegan

Siklus mandat 21 Des 2026 sampai 22:00 WIB. Basis v123 commit 7623386.
Main: https://gareui.github.io/penjara-tudor-godot/?v=124

## Feedback Klein: visual memenuhi layar → declutter (riset dulu)
Riset pola notifikasi/HUD elegan:
- HUD = antrean prioritas: fakta persisten sedikit, kejadian transient
  muncul saat penting lalu pergi sendiri
  (https://skillmd.com/skills/bindaksu/gamedev-hud-engineer).
- Toast: masalah utamanya prioritas — terlalu banyak/intrusif melatih
  pemain mengabaikan; perlu antrean + tingkat keparahan
  (https://gamedesign.gg/articles/game-ui-design-patterns/).
- Satu kolom status: toast maks ~3, duplikat digabung, banner antre,
  tidak di atas hero/target; hierarki survival > tujuan > feedback >
  flavour; pusat layar bersih
  (https://skillmd.com/skills/felixarvid2/mobile-portrait-game-ui).

Diterapkan:
- Notifikasi ambient (banter party, obrolan antar-NPC, tukar tugas,
  reaksi waspada) masuk ANTREAN maks 3, duplikat digabung, tidak
  menimpa pesan penting, tidak menumpuk banner.
- Pesan tampil sebagai pill kecil satu baris di tepi bawah (ikon
  jurnal, teks dipotong elegan, chip +n antrean); teks penuh selalu
  masuk jurnal Bukti > Catatan Terakhir; ketuk pill membuka jurnal.
- Satu transient satu waktu: pill zona disembunyikan saat pesan/hint
  tampil; pencapaian jadi pill kecil kanan-atas, bukan banner tengah;
  hint lebih ramping.
- HUD kiri ramping (166px, baris 25px, alpha turun), chip status
  maks 2 + ringkasan "+n status · TAS".
- Panel Sela ramping (202px, tombol kendali/order 38px).
- Tujuan jadi pill ramping 40px, pip bukti sebaris, penanda ikon saja
  tanpa label teks.
- Pesan battle pill kiri 60% (dulu banner 84%), telegraf/spesial pill
  kiri pendek "JAGA / patahkan", hint battle di bawahnya.
- Label duplikat dibuang: morale party satu tempat (warna ring kaki +
  Loadout), formasi terbaca lebar ring, MARAH tanpa label (alis),
  bubble NPC ramping tanpa titik-titik, INGAT tanpa angka hubungan.
- Screenshot sebelum/sesudah layar terpadat (ingatan/party/monster/
  senjata) 844x390 + 740x360: `qc/v124-before/` vs `qc/v124-after/`.
  Audit geometri semua shot v124 dua ukuran OOB/overlap 0.

## Ingatan NPC jangka panjang + hubungan antar-NPC
- Tiap NPC (8) mengingat maks 12 kejadian: battle (nama musuh
  tumbang), quest (tahap garam/arsip), pathway (label+Seq), party
  (n/4), artefak (nama), rendezvous + sosial (pasangan terlibat saja).
- Hubungan antar-NPC -50..50 (akrab/hangat/biasa/waspada/tegang)
  bergeser oleh kejadian: battle menegangkan Petugas–Tahanan tapi
  menghangatkan Bram–Tahanan & Garam–Pendengar, pathway, artefak,
  party, quest; rendezvous selesai +6, skill sosial ikut obrolan +4.
- Rendezvous memilih pasangan PALING TEGANG dulu (hubungan diperbaiki
  lewat bertemu), seri = rotasi lama.
- Dialog memakai ingatan + hubungan dengan pasangan rendezvous;
  banter party menyebut ingatan anggota; baris rendezvous menyebut
  hubungan + ingatan; bubble INGAT n · label hubungan; skill indra
  menyebut jumlah ingatan, skill ingatan/nama memakai jumlah ingatan
  sebagai fokus ritual/crafting.
- Tersimpan checkpoint v124; migrasi v123 ingatan kosong; fuzz
  ingatan/hubungan (NPC hantu, kejadian hantu, relasi 999, diri
  sendiri) disanitasi.

## Varian musuh monster/non-monster
- Sheet lapis akhir explore+battle: animasi khas (ekor tikus
  bersegmen, lutut laba + kantong racun berdenyut, sayap gagak
  berlapis mengepak, rantai cap Reader berayun, lilin bahu Provoker
  berdenyut bukan api, kipas kartu Clown, jebakan Hunter menyentak,
  rantai tahanan), shading rim lentera/bayangan, ekspresi TAKUT,
  luka streak menyilang, stump kedua bila buntung >1, gore tetap.
- Counter party diperluas: garam segel vs Gagak bound 2, Bram vs
  Tikus Kanal +20%, tusuk buntung vs Tahanan Mengamuk +25%.
- Drop fan baru ditandai: Sisa Jaring Laba Tudor (fan) + kelenjar
  canon, Cap Kertas Sita Tudor (fan) + bahan Reader, Kartu Borgol
  Clown Tudor (fan) + bahan Seer. Characteristic tetap hanya
  Beyonder; sumber canon sama v122/v123 (LOTM Wiki).

## Party4 + props/senjata
- Ring formasi/morale di kaki (lebar/rapat/jaga, warna morale),
  ekspresi alis, balutan garam di stump luka, chip Lv+order —
  explore+battle; morale/formasi/skill/loadout/luka v123 tetap.
- Props: rantai kait berayun, tong label TUDOR + keran, peti kunci
  emas, percik bengkel, uap racik, percik asah.
- Senjata detail: gerigi pisau, silinder pistol, baut+bidik senapan.

## Skill luar battle + balance/performa/loading
- Audit: sosial (hubungan+ingatan), indra (ingatan NPC), ingatan/
  nama (fokus ritual/crafting dari ingatan), eksplorasi tetap;
  api Seq.8 ditolak, Pyromaniac Seq.7 berfungsi (autotest).
- Tanpa aset baru (loading sama), ingatan dibatasi 12/tokoh,
  antrean notifikasi maks 3, draw varian hanya aktor di layar.
- Balance party4+artefak+combo v123 tetap <56 dmg/turn (autotest).

## Save/QC
- Checkpoint v124 migrasi v123, fuzz ingatan/hubungan disanitasi.
- Autotest **2853 cek PASS** (v123: 2811), termasuk ingatan/hubungan,
  rendezvous pasangan tegang, counter/drop baru, skill ingatan,
  playthrough party4 vs Penjaga Hunter, antrean notifikasi/jurnal,
  audit UI 8 shot v124 di 844x390 + 740x360 OOB/overlap 0.
- Screenshot `qc/v124-after/`: ingatan/monster/musuh/party/props/
  senjata/ekspresi/luka + sebelum-sesudah declutter dua ukuran.

## Batas jujur
- Varian tetap sheet kind dasar + overlay prosedural khas, bukan
  sheet frame-by-frame terpisah per varian.
- Ingatan NPC berupa catatan kejadian terstruktur (maks 12), bukan
  simulasi kebutuhan/emosi penuh; hubungan hanya pasangan rendezvous.
- Pill notifikasi memotong teks panjang — teks penuh di jurnal;
  rasa elegan/kepadatan akhir tetap verdict playtest HP Klein.
