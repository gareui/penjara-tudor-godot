# Audit UI/Border v157 → Spesifikasi v158 (Art/UI + Technical Artist)

Tanggal: 25 Des 2026. Basis: screenshot `qc/v157-after/` (title/battle/boss 844x390 + 740x360),
`qc/v146-after/shot-dialog146`, dan shot layar menu terakhir yang ada (`qc/v125-after/f125_*120`,
loadout `qc/v121-after`, explore `qc/v120-after`) — layar menu/journal/skill/settings/ending/coin
belum pernah di-shot ulang sejak v125, jadi cacatnya dibaca dari shot itu + kode gambar saat ini
(ornamen `_panel_rect` versi v145 berlaku ke semuanya). **v158 wajib shot ulang semua layar di
844x390 dan 740x360** sebelum dinyatakan beres; shot lama tidak cukup jadi bukti.

Arsitektur gambar: immediate-mode. `_draw()` (main.gd:8482) dispatch per state, tombol
didaftarkan `_btn()` (7319) selama draw lalu digambar terakhir oleh `_draw_buttons()` (8363).
Tidak ada StyleBox/Control UI — semua border = `draw_rect` manual. Itu kabar baik: bahasa
border bisa diganti di 2 fungsi pusat.

## 1. Cacat konkret per layar

### Title (v157, dua ukuran sama)
- Dua tombol atas beda dunia warna: RUN BARU teal terang (`SEL_GREEN #34504D` + edge mint
  `0.55,0.72,0.66`), NG+ merah jenuh, LANJUT/KESULITAN/PENGATURAN hitam. Teal-mint bukan
  palet horror-dark (hitam/kuning-hijau busuk/merah darah/krem tulang) — terlihat seperti
  UI game lain ditempel.
- Semua tombol double-border + berlian di 4 sudut; 5 tombol bertumpuk = 20 berlian + 10 garis.
  Ornamen tarot kehilangan makna karena di mana-mana.
- Baris meta di bawah tombol ("NG+: musuh+pola keras · hadiah naik · ingatan, resep & galeri
  terbawa") font ±13px, mepet tombol, dan stats pojok kiri bawah ("mati 3 · keluar 47 · akhir
  5/15…") nyaris tak terbaca di atas latar. Text diet dilanggar di layar pertama.
- Ornamen gear-eye kiri atas dan lentera kanan atas melayang asimetris tanpa jangkar; subtitle
  "reruntuhan keluarga Tudor" kecil lowercase kalah oleh garis merah di atasnya.
- Ikon tombol (lilin/bulan) kecil dan tidak sejajar optik dengan teks kapital.

### Battle (v157)
- **Analog target kiri-atas menimpa pill zona**: teks zona terpotong jadi "…R BAWAH" di kedua
  ukuran. Ini cacat tabrakan paling jelas di v157.
- Pill pesan kiri-atas ("Visual Gemini Klein." di shot — pastikan ini teks harness shot, bukan
  teks pemain; kalau pemain bisa melihatnya, itu bocor dev) bertumpuk dengan analog + zona:
  tiga elemen berebut pojok yang sama.
- Label anggota tubuh ("Tangan kanan 15/15") dan tag pathway ("Manusia biasa") melayang
  jauh dari badan musuh, dua pill terpisah di kanan-atas-tengah; hubungan label↔anggota yang
  di-highlight tidak terbaca sekilas. Kartu tarot musuh pojok kanan nama terpotong
  ("Penjaga Tu").
- Panel bawah = slab hitam pekat selebar layar dengan garis amber 3px + berlian; kaki sprite
  party terpotong tepi panel. Isi kiri padat: 4 kartu tarot mini + Seq + 2 bar + 4 angka
  limb + lapar/madness — info dobel (kartu tarot berisi HP, bar HP di sebelahnya, nama party
  juga di atas kepala sprite).
- D-pad arah = 3 kotak double-border berisi segitiga, terlihat seperti tombol menu, bukan
  kontrol sentuh; hint "ketuk badan musuh" + ikon bendera mengambang di atasnya.
- SERANG teal besar vs BALIK hitam: hierarki ada, tapi warnanya keluar palet (sama seperti title).

### Boss (v157)
- Dua pill bertumpuk kiri-atas saling menimpa tepi ("Kepala Penjara Gemini." + pill telegraf
  panjang "Hantaman gerbang area — JAGA / patahkan tangan kanan"), ikon pill kedua menimpa
  awal teks.
- Kluster kanan-atas 4 kotak bertumpuk: nameplate boss + bar HP tipis + "FASE 1" + pill
  "Conspirer Seq.6" + kartu tarot — menimpa topi boss, dan fase disebut dua kali (nameplate
  dan pill telegraf). Satu info, tiga tempat.
- Label anggota ("Topeng Kepala Penjara 42/42") melayang di tengah-atas, jauh dari topengnya.

### Dialog (v146)
- Panel narasi bawah full-width double-border; nameplate pembicara menimpa tepi atas panel
  (kotak di atas kotak). Teks 4 baris kecil rapat — dinding teks, bukan diet.
- Pilihan kanan: lebar dan ukuran font tidak konsisten antar pilihan ("Terima: carikan daun
  pahit" font kecil vs "Tolak dulu" besar), kotak melayang tanpa jangkar, ikon jejak kaki di
  "Pergi" tidak sejajar.
- Bust tarot kecil pojok kanan-atas jauh dari panel teks; label dunia "cem…" terpotong gelap
  di kanan NPC; "BUKTI 1/6" emas melayang di dunia. Tidak ada X/close (memang dialog pilihan,
  tapi tidak ada penanda cara keluar selain memilih).

### Explore HUD (v120, struktur sama sampai v157)
- Empat penjuru penuh: panel stat kiri-atas (4 bar berborder), banner tujuan tengah-atas +
  pill zona menimpa tepi bawahnya, panel perintah Sela kanan-atas 3 kotak bertumpuk
  (status/KENDALIKAN/IKUT-TUNGGU-SERANG) menimpa sprite obor, analog kiri-bawah, AKSI/TAS
  kanan-bawah. Tengah bersih, tapi bingkai layar sumpek — persis keluhan Klein.
- Sublabel tombol lingkaran ("dekat"/"menu") oranye kecil di dalam lingkaran, kontras rendah.
- Ikon gear melayang di atas kepala Sela tanpa konteks.

### Menu shell: Journal/Bukti, Item, Rakit, Loadout (v125/v121)
- Shell-nya sendiri paling mendekati tarot yang benar: satu panel besar, garis ganda tipis,
  berlian sudut, tab ikon+label di atas. Masalahnya isi:
- **List menembus zona tombol**: baris terakhir journal ("Kepala Penjara · FASE 1…") dan hint
  loadout berjalan di bawah/menimpa tombol PENGATURAN/TUTUP. Tidak ada batas scroll/clip.
- Subteks baris ±12-13px italic redup, beberapa terpotong tepi kanan; baris tanpa pemisah
  sehingga list panjang (loadout 12 baris) jadi dinding teks — text diet dilanggar paling
  parah di Loadout; kolom kiri loadout terpotong di bawah ("lengan 30/30", baris berikutnya
  hilang di balik portrait party yang menimpa tepi panel).
- Inkonsistensi angka: bar di rail kiri menu tanpa angka, di Profil dengan angka, di battle
  dengan angka — pemain harus belajar ulang tiap layar.
- Aksi baris Rakit/Loadout (BUAT/GANTI/JUAL/LEPAS) hanya kata emas tanpa affordance tombol;
  target sentuh tidak terlihat. Ikon item kotak gelap kecil, nyaris hitam-di-atas-hitam.
- Rail kiri (nama + 3 bar + portrait) menyisakan ruang kosong besar di journal/item/rakit.

### Skill (v125)
- Tengah layar didominasi grid berlian kosong pucat (skill belum dipelajari) — ruang mati
  terbesar di game, hierarki terbalik: yang kosong paling menonjol.
- Panel detail kanan: kotak bersarang 3 lapis (panel > tombol PAKAI LUAR BATTLE >
  PELAJARI/SLOT), label "Slot aktif battle" terpotong tepi kiri panel, grid slot 1-6 kecil.
- Teks detail rapat, spasi kata terlihat menyatu di ukuran HP.

### Settings (v125) — layar terbersih, jadikan acuan ritme
- Tetap double-border + berlian di semua tombol; tombol pertama teal (keluar palet lagi);
  subteks dan kredit "pixelfx MIT · audio orisinal" ±11px; panel lebih sempit dari menu
  shell sehingga bahasa panel tidak konsisten antar modal.

### Coin / Ritual / Ending (v125)
- Coin: bersih, tapi tengah kosong besar, ikon judul menimpa tepi atas panel, PILIH KEPALA
  teal vs PILIH EKOR merah jenuh (palet lagi).
- Ending: panel raksasa hampir kosong, ikon dua orang menimpa judul "DUA ORANG KELUAR",
  teks isi kecil di tengah ruang mati, tombol Kembali menimpa tepi bawah panel (straddle).
- Pola berulang: elemen "menimpa tepi panel" (nameplate dialog, ikon coin/ending, tombol
  ending, portrait loadout) — sekali terlihat sebagai gaya, lima kali terlihat sebagai bug.

### Umum
- **Tidak ada tombol X di seluruh game** (grep `✕` = 0). Close selalu tombol teks bawah
  (TUTUP/KEMBALI/BALIK) dengan gaya beda-beda; lock Klein "X/close jelas" belum terpenuhi.
- Ornamen `_panel_rect` (berlian 4 sudut + tick sudut + berlian darah tengah-atas + dither
  tepi bawah) muncul di **setiap** panel >70x44px: pill, nameplate, panel HUD, modal — semua
  sama ramai. Norak karena repetisi, bukan karena ornamennya.
- Tombol menambah double-border + berlian sendiri di dalam panel berornamen: modal menu =
  3-4 lapis garis bersarang.
- Warna di luar palet yang berulang: teal/mint primary, merah danger jenuh, oranye sublabel,
  biru pucat bar Pikiran, hijau terang bar HP party. Palet horror-dark hanya menang di latar.
- Font: banyak teks 12-15px (subteks, pill, tag) di 844x390; di 740x360 makin kecil karena
  skala `k = vp.y/720`. Teks Inggris v158 umumnya lebih panjang dari Indonesia untuk label
  yang sama (Settings, Continue, Back, Crafting) — tab, grid `cmd:` (teks mulai x+56), dan
  pill lebar-tetap adalah titik potong pertama; shrink-to-fit di `_draw_buttons` sudah ada
  tapi berhenti di 12px lalu elipsis.

## 2. Fungsi pusat (satu perubahan menyebar konsisten)

| Fungsi | Baris | Peran | Pemanggil |
|---|---|---|---|
| `_panel_rect(r, alpha)` | 7918 | **Satu-satunya bahasa border panel**: bayangan, isi `PANEL`, gradasi atas, garis tulang 2px, garis dalam olive, berlian sudut+tick, berlian darah tengah-atas, dither bawah | 39 call site: menu shell (13617), settings (14149), coin (14388), dialog bust (8980-an), battle nameplate/tag/portrait/chip/pesan (13063/13102/13082/13123/13391), explore HUD (12282/12295/12306/12330/12344/12365), skill detail (14031), profil (14280), achievement pill (8522), loading (8560) |
| `_draw_buttons()` | 8363 | **Satu-satunya gambar tombol**, 3 jalur: `circle:` (AKSI/TAS), `primary:/danger:/menu:/cmd:` (fill+edge per kind, double-border, berlian sudut, shrink-to-fit), polos (pilihan dialog) | semua tombol via `_btn()` 7319; gaya dipilih dari prefix label |
| `_btn_style(b)` | 8356 | state disabled/pressed/hover tombol | `_draw_buttons` |
| `_bar(r, frac, col)` | 7948 | bahasa bar HP/stat (rel, isi, ruas 25%, berlian ujung) | battle, menu rail, profil, loading |
| `_txt(...)` + `_text_scale()` | 7908 / 1096 | semua teks + skala aksesibilitas 3 tingkat | di mana-mana |
| `_diamond(c, rad, col)` | 7915 | motif berlian tarot | panel, tombol, bar, emblem |
| `_icon` / `_icon_chip` | 7965 / 8336 | ikon vektor + chip lingkaran | tombol, pill, HUD |
| `_draw()` | 8482 | dispatch state + achievement pill + tombol terakhir (selalu di atas) | — |
| `_draw_title` 8571 · `_draw_dialog` 8956 · `_draw_explore` 11532 (HUD 12282-12455, analog 12376) · `_draw_battle` 13000 (kluster atas 13063-13160, slab bawah 13447-13550, analog target ±13505) · `_draw_menu` 13613 + `_draw_menu_tabs` 13552 + `_menu_bottom_buttons` 13570 · `_draw_skill_tree` 13969 · `_draw_settings` 14143 · `_draw_profile` 14272 · `_draw_coin` 14386 · `_draw_ritual` 14424 · `_draw_end` 14511 | | layout per layar; border-nya tetap dari dua fungsi pusat di atas | |
| `_notify124` 2177 + pill explore 12326-12338 + `_pill_w127` 13898 + `_fit_text127` 13903 | | antrean notifikasi + pill lebar-isi + shrink font | explore; battle punya pill pesan sendiri (13391) dan achievement pill sendiri (8518) — **tiga sistem pill, tiga posisi** (bawah-tengah, kiri-atas, kanan-atas) |
| Konstanta palet | 37-48 | `CREAM, CREAM_DIM, BLOOD, BLOOD_LT, AMBER, MIND_COL, HUNGER_COL, PANEL, SEL_GREEN, IVORY, PANEL_LINE` | — |

Border ad-hoc di luar fungsi pusat hanya ±15 `draw_rect(...,false)` (bust dialog 8985,
tab aktif 13564, bust party 13595, peta 13855, ritual 14485, highlight target battle
13407/13421) — cukup sedikit untuk disapu sekalian, bukan sumber kekacauan utama.
Sumber kekacauan: ornamen penuh di semua panel + ornamen penuh di semua tombol + warna
primary/danger di luar palet + tiga sistem pill.

## 3. Spesifikasi v158

### 3.1 Bahasa border Tudor — 4 tier, satu fungsi
Tambah parameter tier ke `_panel_rect(r, alpha := 0.88, tier := 2)`. Call site lama tidak
berubah perilaku sampai diberi tier; migrasi per layar aman di monolit.

- **Tier 0 — seamless** (HUD explore, slab battle, pill di atas dunia ramai): tanpa garis.
  Isi hitam-hijau alpha 0.55-0.75 atau gradasi scrim memudar ke tepi; pemisah hanya
  hairline 1px `PANEL_LINE` alpha 0.25 bila perlu. Ini wujud lock "tidak semua diborder".
- **Tier 1 — chip/pill** (notifikasi, zona, label anggota, tag, nameplate kecil): garis
  tunggal 1px tulang alpha 0.45, isi alpha 0.82, **tanpa** berlian/tick/dither/berlian
  darah. Sudut siku (tarot = siku, bukan rounded).
- **Tier 2 — panel** (detail skill, bust dialog, panel perintah party, dialog narasi):
  garis 1.5px tulang alpha 0.75; garis dalam olive hanya bila panel >260x160; berlian sudut
  kecil (r=4) hanya 4 sudut, tanpa tick, tanpa dither, tanpa berlian tengah-atas.
- **Tier 3 — tarot hero** (menu shell, settings, coin, ritual, ending, loading): bahasa
  v145 penuh dipertahankan — garis ganda, berlian sudut r=5.5 + tick, berlian darah
  tengah-atas, dither bawah. Ornamen jadi penanda "layar penting", bukan wallpaper.
- Warna garis selalu keluarga tulang (`PANEL_LINE`/CREAM alpha), aksen hanya AMBER untuk
  aktif/terpilih dan BLOOD_LT untuk bahaya/kritis. Tidak ada garis mint/teal/oranye.

### 3.2 Tombol (`_draw_buttons`, tiga jalur diseragamkan)
- Satu garis 2px, **hapus garis dalam + berlian sudut** dari semua tombol kecuali primary
  (primary boleh berlian kecil di tengah tepi atas saja — satu motif, bukan empat).
- Primary: isi cokelat-amber gelap (turunan AMBER digelapkan, mis. `Color(0.23,0.18,0.07)`)
  + edge AMBER + teks IVORY. **Teal `SEL_GREEN` pensiun** dari primary; hijau busuk
  `MIND_COL` hanya untuk stat Pikiran/terpilih-lembut. Danger: isi BLOOD gelap + edge
  BLOOD_LT (sudah benar, turunkan saturasi isi). Menu/plain: isi nyaris hitam + edge tulang
  alpha 0.55. Terpilih/aktif: edge AMBER + isi naik satu tingkat — bukan ganti hue.
- `cmd:` (grid battle/menu): rata kiri tetap, tapi ikon 28px di x+22, teks mulai x+48,
  padding kanan 12; label Inggris panjang shrink sampai 14px minimum lalu elipsis
  (bukan 12px — di bawah itu tidak terbaca di HP).
- Tinggi tombol minimum 44px target sentuh (visual boleh 40 dengan hit rect 44); jarak
  antar tombol ≥8px; padding teks horizontal ≥14px.
- Lingkaran AKSI/TAS: satu ring 2px + ring dalam alpha 0.18 (sudah), hapus berlian 4 arah;
  sublabel warna CREAM_DIM, bukan oranye.

### 3.3 Tipografi & padding
Skala tetap (sebelum `_text_scale`): judul layar 30-34 · judul panel/nama 24-27 ·
tombol 22-24 (menu 24) · isi/list 19-20 · subteks 15-16 minimum · pill/tag 15-16 ·
meta/kredit 13 minimum dan hanya di settings. **Tidak ada teks pemain di bawah 13px**;
subteks list naik dari 12-13 ke 15 dengan memangkas kata (text diet), bukan mengecilkan font.
Padding panel: 16px sisi, 12px atas-bawah; baris list tinggi ≥44, pemisah hairline
alpha 0.18 antar baris, subteks satu baris elipsis. Rail kiri menu: bar selalu dengan
angka (samakan dengan profil/battle) atau tanpa angka di semua tempat — pilih **dengan
angka**, itu yang sudah dipelajari pemain di battle.

### 3.4 Popup/modal/close
- Satu modal pada satu waktu (sudah: state tunggal) + scrim dunia alpha 0.62-0.72 di
  belakang modal tier 3; dialog narasi scrim 0.48 tetap.
- **X close**: chip 44x44 di pojok kanan-atas *di dalam* panel tier 3 (menu, settings,
  coin/ritual bila boleh batal), glyph ✕ krem 20px, tier 1 border, target sentuh penuh.
  Dengan X ada, tombol TUTUP bawah di menu boleh dihapus (satu cara keluar yang jelas,
  ruang bawah bebas untuk list — menyelesaikan list menembus tombol). Settings: X +
  KEMBALI boleh salah satu; pilih X saja agar konsisten. Ending/choice/coin wajib-pilih:
  tanpa X (keputusan), tombol aksi tetap.
- Tidak ada elemen menimpa tepi panel kecuali berlian tier 3: nameplate dialog masuk ke
  dalam panel (baris nama di atas teks, sejajar padding), ikon coin/ending di dalam panel
  di atas judul dengan jarak, tombol ending di dalam panel. Portrait party menu tidak
  melewati tepi bawah shell.
- List di dalam shell wajib clip ke rect konten di atas zona tombol/X; baris terakhir
  tidak pernah di bawah tombol.

### 3.5 Pill notifikasi — satu sistem, satu tempat
Satukan tiga pill (explore bawah-tengah 12328, battle kiri-atas 13391, achievement
kanan-atas 8518) menjadi **satu tumpukan pill tepi atas-tengah, maks 2 terlihat** (lock
Klein), antrean prioritas `_notify124` dipertahankan. Bentuk: tier 1, tinggi 26,
lebar mengikuti isi maks 56% vp, ikon 16 + teks 15-16 satu baris shrink-lalu-elipsis,
jarak antar pill 6, masuk/keluar fade+geser 6px. Battle: pesan/telegraf memakai tumpukan
yang sama (telegraf prioritas tertinggi, tidak didobel di nameplate). Achievement masuk
antrean yang sama. Pill zona explore tetap sesaat tapi bentuk tier 1 dan tidak menimpa
banner tujuan (tujuan turun jadi satu baris tier 0/1 atau pindah ke journal saja saat
tidak berubah).

### 3.6 HUD
- Explore: panel stat kiri-atas jadi tier 0 scrim (bar + ikon saja, tanpa kotak); panel
  perintah party kanan-atas satu panel tier 2 berisi status + 3 tombol order (bukan 3
  kotak bertumpuk), atau ciut jadi satu baris tombol bila party 1. Analog kiri-bawah dan
  AKSI/TAS kanan-bawah tetap; analog tidak pernah menimpa pill (pill sudah pindah atas).
- Battle: kluster musuh jadi **satu nameplate tier 2** kanan-atas berisi nama + bar HP +
  fase/tag satu baris; kartu tarot musuh menyatu di sisi nameplate (nama tidak terpotong,
  atau nama di kartu dihapus karena sudah di nameplate). Label anggota tubuh: satu pill
  tier 1 menempel di atas badan musuh (mengikuti posisi musuh, bukan melayang tengah),
  teks "Right hand 15/15" saja. Analog target kiri-atas tetap, tapi pill zona battle
  dihapus/dipindah ke bawah analog — tidak ada teks di bawah analog.
- Slab bawah battle: tier 0 — gradasi hitam dari bar_y, hairline tulang 1px di tepi atas,
  tanpa garis amber 3px dan berlian; kaki sprite tidak terpotong keras (gradasi menelan
  tepi). Kartu tarot party tetap (identitas), tapi bar HP besar di sebelahnya dihapus —
  HP cukup di kartu + angka; Seq + lapar/madness satu baris ikon+angka; limb 4 ikon+angka
  satu baris. D-pad: segitiga seamless tanpa kotak, target sentuh tetap. SERANG primary
  amber-gelap, BALIK plain.
- Limb highlight: **tidak disentuh** — highlight bentuk persis tanpa lingkaran/ikon di
  badan sudah sesuai lock; hanya labelnya yang dipindah (di atas).

### 3.7 Per layar (selain aturan umum)
- Title: satu primary (Continue bila ada save, selain itu New Run), sisanya plain; NG+
  danger-lembut hanya bila siklus aktif; baris meta NG+ dan stats bawah dihapus dari title
  (pindah ke settings/journal) atau satu baris 13px di bawah tombol dengan jarak 12.
  Ornamen gear/lentera: pertahankan satu (lentera kanan) atau jadikan pasangan simetris
  kecil; subtitle naik 16px letterspaced krem redup.
- Dialog: pilihan lebar seragam (lebar pilihan terpanjang, maks 46% vp), font sama 20,
  rata kiri dengan ikon opsional; narasi maks 3 baris per halaman (pecah halaman, bukan
  font kecil); bust tetap kanan-atas tier 2.
- Skill: berlian kosong diganti titik/berlian sangat redup alpha 0.12 tanpa label; node
  tersedia berlabel; panel detail tier 2, tombol di dalamnya plain/primary tanpa sarang
  garis; label slot di dalam panel dengan padding.
- Loadout/Rakit/Item/Journal: baris 44px + hairline + aksi kanan berupa chip tier 1
  (BUAT/GANTI/dll jadi tombol terlihat) atau seluruh baris tappable dengan chevron;
  loadout dipecah dua kolom/tab bila >8 baris di 740x360, bukan font dikecilkan.
- Ending/Coin: panel tier 3 lebih kecil mengikuti isi (maks 72% lebar, tinggi isi+padding),
  bukan 90% layar; ruang mati hilang, hierarki judul>isi>tombol terbaca.

## 4. Prioritas implementasi (dampak terbesar, realistis di monolit)

1. **P0 — `_panel_rect` tier + `_draw_buttons` de-ornamen + primary amber** (7918, 8363,
   konstanta 37-48). Dua fungsi, menyentuh semua layar sekaligus; ini 70% kesan "border
   norak/tidak konsisten". Tanpa mengubah layout mana pun.
2. **P0 — X close tier 3 + hapus TUTUP bawah + clip list menu** (13570, 13613). Menyelesaikan
   lock X jelas dan cacat list menembus tombol.
3. **P1 — Satu tumpukan pill atas-tengah maks 2** (12326, 13391, 8518, `_notify124`).
   Menghapus tabrakan analog/zona/pesan dan info dobel telegraf.
4. **P1 — Battle: nameplate gabungan + label anggota menempel musuh + slab tier 0 +
   D-pad seamless** (13063-13160, 13447-13550). Layar yang paling lama dilihat pemain.
5. **P1 — Explore HUD tier 0/2** (12282-12455): stat seamless, perintah party satu panel.
6. **P2 — Title diet + dialog pilihan seragam + skill ruang mati + loadout dua kolom +
   ending/coin panel seukuran isi.** Layout per layar, kerjakan setelah P0-P1 terbukti
   di shot dua ukuran.
7. **P2 — Sapu border ad-hoc** (8985, 13564, 13595, 13855, 14485) ke tier yang sesuai dan
   cek label Inggris terpanjang di tab/cmd/pill pada 740x360 (Settings/Continue/Crafting/
   Right hand) — shrink minimum 14px, bukan elipsis diam-diam.

Catatan batas: audit ini tidak mengubah `scripts/main.gd`. Angka warna primary baru dan
tier adalah usulan untuk diuji di shot v158; mata/HP Klein tetap QC final. Teks Inggris
adalah pekerjaan terpisah tim v158 — spesifikasi di atas hanya memastikan wadahnya muat.
