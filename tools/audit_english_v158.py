#!/usr/bin/env python3
"""Audit lokalisasi EN Penjara Tudor v158 (READ-ONLY).

Memindai string literal GDScript di scripts/main.gd (+ teks web/shell.html,
project.godot, identifier assets/level/*.ldtk), mendeteksi kata Bahasa
Indonesia, dan mengklasifikasikan tiap literal:
  scope    : autotest/shot | data (const) | gameplay
  visibilitas: visible (tampak pemain) | internal (key/id/path/check)
               | ambiguous (satu kata, perlu mata manusia)
  kategori : title/HUD/dialog/battle/journal/... (heuristik func/const)

Tidak mengubah file apa pun. Pakai:
  python3 tools/audit_english_v158.py                 # ringkasan baseline
  python3 tools/audit_english_v158.py --list battle   # daftar ID per kategori
  python3 tools/audit_english_v158.py --list-visible  # semua ID tampak pemain
  python3 tools/audit_english_v158.py --json /tmp/a.json
  python3 tools/audit_english_v158.py --fail-over 0   # gate CI: exit 1 bila
                                                      # ID visible > N
Catatan kejujuran: deteksi berbasis kamus kata + imbuhan -nya; string
Indonesia satu kata yang tidak ada di kamus bisa lolos (lihat daftar
ambiguous). Angka "visible ID" adalah batas bawah yang sangat dekat,
bukan bukti mutlak nol — verifikasi akhir tetap main + screenshot.
"""
import argparse, collections, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# --- Kamus kata Indonesia (fungsi + kosakata game + umum) -------------------
ID_WORDS = set("""
yang dan di ke dari untuk dengan tidak bukan belum sudah akan ada ini itu
atau tapi karena saat ketika sebelum sesudah setelah lalu kemudian hanya
juga masih lagi sangat lebih paling bisa harus jangan pernah selalu semua
setiap satu dua tiga empat lima enam tujuh delapan sembilan sepuluh
pertama kedua ketiga terakhir berikutnya lain sama sendiri bersama tanpa
dalam luar atas bawah antara tentang seperti menjadi jadi kalau jika maka
agar supaya oleh pada bagi para ia dia kau kamu aku kami kita mereka
namamu namanya tubuhmu pikiranmu lukamu darahmu tangannya kepalanya
mata tangan kaki kepala torso badan tubuh luka berdarah darah infeksi
lapar kenyang perut pikiran gila kegilaan bisikan bisik dengar mendengar
suara bunyi lonceng napas jantung denyut berdenyut kulit tulang daging
rambut wajah mata mulut rahang leher bahu punggung dada perut jari kuku
gigi lidah telinga hidung pipi dahi dagu lutut siku pergelangan
penjara tahanan penjaga sipir pemuja pendengar pengikis juru arsip sita
sitaan daftar nama dicoret coretan papan ruang sel jeruji labirin gudang
dapur kapel garam sumur kanal pembuangan lubang cuci bak timbangan timbang
menara gerbang pintu kunci gelang rantai borgol perisai topeng kerudung
panji hangus reruntuhan keluarga bukti jejak catatan kesaksian ritual
altar lilin lentera cahaya gelap bayang bayangan dinding lantai tembok
atap tangga lorong sayap timur barat utara selatan tengah awal baru lama
tua muda besar kecil panjang pendek tinggi rendah berat ringan kuat lemah
keras lunak tajam tumpul panas dingin basah kering bersih kotor busuk
pahit manis asin asam bau wangi busuk segar lapuk retak patah rusak utuh
penuh kosong terbuka tertutup terkunci bebas aman bahaya waspada lelah
tidur bangun mimpi bermimpi ingat ingatan lupa hafal tahu kenal sadar
takut berani marah sedih senang benci cinta percaya ragu yakin harap
ingin mau butuh cukup kurang tambah naik turun masuk keluar pergi datang
kembali pulang kabur lari jalan berjalan berhenti duduk berdiri berlutut
tidur makan minum masak bakar nyala padam menyala menyalakan mematikan
ambil ambilkan beri berikan terima tolak buang simpan bawa pakai lepas
pasang buka tutup kunci baca tulis gambar coret hapus cari temukan
lihat menatap dengar bicara berkata berbisik berteriak tanya jawab
serang menyerang pukul memukul tusuk menebas tembak menembak lempar
menangkap ikat mengikat jaga menjaga lindungi melindungi bantu tolong
bunuh membunuh mati meninggal hidup lahir berubah menelan cerna mencerna
main memainkan peran bertindak pura menyamar meniru menebak ramal meramal
koin nasib segel kepala ekor lentera padam gerhana sisi mendarat dilempar
roti keras penenang kain minyak peluru perak besi daun jamur abu arang
daging anjing tikus laba gagak burung ular kuda kambing sapi ikan ayam
pisau belati pedang senapan pistol jebakan perangkap sumbu rompi jubah
mantel sarung selendang topi kaca pena kartu buku dokumen surat resep
bahan kering racik rakit bengkel meja batu asah stasiun halaman dasar
jalur pohon skill dipelajari belajar ajarkan mengajar poin slot daftarkan
serangan anggota sasaran target giliran musuh lawan kawan party ikut
tunggu perintah formasi rapat lebar  combo menghantam memakai
kehilangan gentar provokasi hasutan hasut ejek mengejek tantang menantang
samar menyatu bayang indra menajam tepat akurat akurasi buta membutakan
api gagak tombak akar padat menyambar berdarah perisai menembus hantaman
simpulan menyimpulkan bantahan membantah rekonstruksi susun ulang kejadian
ensiklopedia hidup putusan agung saksi nama utuh tiru jurus pengalihan
langkah licin senyum badut tukar tempat kertas pengganti wajah lain
tubuh lentur ramalan pasti intuisi bahaya terasa sebelum datang tebakan
tanda bukti tandai ditandai ingatan arsip pulih pulihkan pikiran turun
naik sekian persen otomatis untuk tembakan kepala balut sumbu cahaya
penuh sebentar obat tahap suap ruang cek belum ditemukan sudah punya
pasang ganti ketuk tekan tahan geser  kiri kanan tombol aksi
periksa memeriksa dekat lantai menggerakkan tercatat jurnal membuka
sasar badan ketuk lagi pukul geser  ketuk badan  gerak
bertarung perintahnya mengikat melindungi item memakai tab atas gear
hero satu pemakai belum dipelajari kosong poin dari stasiun fisik
langkah terakhir menipis cari obor pintu utama jalan pintas quest
bermainkan namamu membunuh variasi aksi musuh pola mengeras hadiah
ingatan resep galeri terbawa galeri akhir pencapaian dokumen belum
didapat hanya bayangannya mulai run baru lanjut kesulitan pengaturan
kembali lewat petunjuk kontrol penanda nyala mati samar musik suara
teks kecil sedang besar getar selalu walau  mengunci tunggu
sebentar browser menolak kunci tetap diputar gagal manual
pilihan aktif hijau kelabu gading kuning busuk merah darah krem tulang
hitam hijau pilihan senjata tangan kosong terpasang tersimpan bila
dipakai belum ditemukan cek ruang rakit jalur ganti sudah punya pasang
belum menemani menemani gearnya tetap bisa dirakit artefak tersegel
belum terbaca manusia biasa belum tahu benda berdenyut itu ikuti dulu
ketuk ganti punya kelola samping tersegel efek samping tidak hilang
total murnikan cadangan non aktif disentuh tingkatkan aktif efek naik
samping naik segel garam efek samping meja racik tidak hilang total
bahan potion jalurmu ketuk jual semua perak gear bahan halaman jalur
senjata luka buntung bersih rawat untuk memakai gearnya sendiri dari
tas bersama rakit lalu pasang loadout gear jalur belum terbaca manusia
biasa belum tahu jalurnya ikuti bukti dulu sudah punya pasang loadout
terkunci naik sequence dulu syarat ritual lingkaran portabel tempat
khasmu aman characteristic quest samping catatan terakhir kepala
penjara tumbang gerbang timur terbuka keluar selesaikan urusanmu dulu
belum ditemukan belum terungkap yang kau temukan belum punya nama tulis
saja apa adanya samping langkah hadiah cabang fase label zona sesaat
papan pintu tetap tenggang anti ulang setelah kabur dialog per
 highlight limb dari terang redup tanpa lingkaran bebas urutan
jumlah kasur sama berulang dicatat patroli throttle peringatan
bertahap dipertahankan untuk lama tahap sumber kebenaran bersih
kesulitan run ini siklus run biasa props interaktif sekali pakai
 senjata tangan bisa dilepas armor tambalan awal rompi garam
rakitan inventori gear bersama senjata sendiri halaman resep dasar
party jalur animasi equip craft  konteks stasiun fisik tidak
disimpan checkpoint quest samping bebas daun besi elite selesai
selesai ditolak suara zona teredam berkala cuaca zona digambar tiap
 pencapaian peta gambar akses kesulitan hadiah bermakna elite
miniboss boss quest memberi bahan ekstra siklus perak juga sumber
karena dipanggil jalur klaim kematian sekali jalan dipakai layar bekal
sebelum run jalan musuh sudah  diskala rasio bukan reset bekal
posisi aman atomik tulis tmp lalu rename tab browser mati tengah tulis
tidak mengkorup utama checkpoint meta tetap utuh  platform
tanpa rename over tulis langsung onboarding diegetik tuntas satu
 tiap petunjuk sekali konteks nyata bukan popup beruntun bisa
dilewati semua diulang galeri pencapaian resep dokumen hanya dikenal
  hanya dikenal  ingatan peta zona benar dikunjungi
jurnal peta ingatan stasiun altar boss gerbang pernah ditemui dialog
tease boss sudah terbaca akhir galeri syarat tanpa spoiler penuh acting
tuntas aksi non combat combat per pathway sequence label tempat cara
jurnal menyarankan belum dicoba run ini kunci jumlah per sequence
berjalan milestone terbayar pemilik log ganti sequence log baru buku
akhir pencapaian dokumen party maks hero rekrut skill luar battle
musuh berpathway dunia hidup luka buntung gore drop monster beyonder
canon wiki mati characteristic mengendap monster bahan potion artefak
tersegel characteristic menyatu benda efek efek samping grade nama
bahan bawah canon artefak tudor kreasi fan ditandai dunia hidup
benar berjalan antar ruangan mengikuti jadwal kerja istirahat waspada
monster beyonder varian per zona memakai mekanik kind dasar limb
telegraf drop khas interaksi antar rendezvous terjadwal pergi ngobrol
tukar tugas reaksi kejadian  formasi ingatan jangka panjang
hubungan antar antrean notifikasi  maks jurnal catatan terakhir
maks party bisa dikendalikan penanda bukti opsional pacing lambat
kebutuhan terpisah perintah battle jejak pilihan jangka panjang
efek dirender jadi strip lisensi kredit pengaturan target limb badan
animasi party trail landscape terkunci debu kontak langkah pengikut
tersangkut jejak langkah basah  saja tidak disimpan matriks
gambar aktif rotasi flip bersarang aman cache prop statis dulu scan
tiap  cache pusat obor job preload tertunda lepas party ketuk
dua kali barisnya elegan ringkas tersimpan checkpoint fisika prop
environment skill tersimpan checkpoint arah battle pose fisika
sekunder  environment geometri  fisika idle samping
multi   musuh baru anjing proporsional special persis fisika
satu lapis ekspresi sinkron impact identitas beku sesaat kontak
battle tetes darah maks sentakan impact arah sentakan siluet per kind
wajah emosi recoil simpangan pegas musuh kena pukul kecepatan pegas
interior per kind wajah pixel squash pegas musuh kena pukul squash
rantai environment impact battle geometri alpha wajah per 
antisipasi stretch windup musuh motif samping belakang wajah per pose
keadaan pendulum dorong per prop terlihat saja hemat alpha label dunia
menurut jarak pickup terdekat dihitung sekali per  gambar memo
zona per tile lantai tembok tiap  semua ikon digambar vektor
orisinal tanpa emoji aset luar terbaca satu bahasa garis krem amber
darah border popup tudor papan nama pintu area baru entry exit terbaca
bukan panah bukti fondasi pathway playable ritual meja arsip bila
jejak kanal daftar arsip terbaca digestion simpulan bukti ending saksi
tanpa api playable ritual timbangan nasib bila jejak koin kanal diambil
digestion tebakan pertunjukan ending pertunjukan terakhir tanpa api
tiga pathway satu game canon api hanya red priest pyromaniac jalur
lain tanpa api dokumen tanpa angka basi fondasi skill tree suara khas
tiap pathway reader kertas cap seer kartu topeng koin conspirer bisik
api hanya skill api red priest satu sumber biaya skill target dipakai
refund batal pohon reader sendiri tanpa api sama sekali pohon seer
sendiri koin nasib inti tanpa api polymath meniru menghafal memutuskan
tanpa api faceless wajah tubuh ramalan tanpa api  gear slot
who pathway seq gerbang logika equip rakit gear butuh bahan potion
jalur sendiri tier seq ini stasiun fisik resep berat butuh tempatnya
bukan menu mana saja crafting sederhana bahan penjara sendiri tanpa
toko semua ikon digambar vektor orisinal terbaca bahasa garis
aksi serang jaga kabur tas bukti rakit senjata karakter buku peta
profil pengaturan kembali lanjut mulai baru tamat dulu kesulitan
bekal pilih bekalmu makanan awal perjalanan tidur istirahat kasur
mimpi buruk terbangun segar lelah lapar haus dingin basah infeksi
berdarah ringan berat tahap anggota pemicu serangan nasib antrean
notifikasi jurnal catatan terakhir ingatan hubungan label reaksi
jadwal kerja istirahat waspada pergi ngobrol tukar tugas banter
obrolan mereka tugasmu bergerak kau berubah jadi party bertambah
artefak tersegel berdenyut tukar tugas antar ikut obrolan mereka
ada yang tumbang tugas bergerak berubah jadi bertambah berdenyut
tukar tugas ikut obrolan asing akrab percaya curiga benci takut
hormat segan waspada lelah netral senang marah sedih gembira
terkejut bingung paham mengerti lupa ingat janji utang lunas bayar
harga mahal murah gratis jual beli tukar hadiah curi rampas renggut
paksa ancam bujuk rayu bohong jujur rahasia sembunyi sembunyikan
ungkap buktikan tuduh bela maaf terima kasih tolong permisi maafkan
selamat datang pergi dulu sampai jumpa hati hati jangan percaya
dinding manusia biasa ikuti bukti jangan percaya dinding menyalakan
lentera menyiapkan unduhan mengunduh penjara menyiapkan sel gerbang
terbuka lentera padam kesalahan tidak dikenal muat ulang halaman
fitur browser dibutuhkan belum tersedia browser ini tidak mendukung
canvas javascript landscape  kiri gerak tombol kanan aksi
reruntuhan keluarga mati keluar memakai tubuh kita gerbang bukan dari
kita sesuatu ingin keluar memakai tubuh ditangkap mencuri roti pasar
hukumannya seharusnya tiga hari gerbang ditutup belakangmu bukan
gerbang penjara kota penjaga tidak menanyakan namamu sini nama
dicabut seperti gigi tahanan lain berbisik bukti ditinggalkan keluarga
jalan keluar jalan naik cuma manusia lapar takut gelap hanya membawa
satu lentera ada ditinggalkan keluarga bawah sini ikuti jejaknya cari
kunci kabur jejak kaki telanjang berhenti tengah sel berjalan sini
tidak keluar lewat pintu ujung jejak sidik jari berdarah menunjuk
timur tahanan baru jangan diberi nama nama membuat mereka ingat siapa
dirinya ingat mulai bermimpi bermimpi mulai mendengar panji berkibar
sela berbisik keluarga tidak mati mereka hanya berhenti jadi manusia
bawah sini kepala penjara menjaga gerbang bukan dari kita dari sesuatu
ingin keluar memakai tubuh kita lilin meleleh arah sama dinding
utara balik dinding kata sela ruang tidak digambar denah penjara mana
bahan kering berbau besi garam diikat rapi catatan robek tidak
dicerna membunuh cerna memainkan namanya nama halaman berikutnya
hilang benda sebesar kepalan masih hangat dalamnya sesuatu berdenyut
jantung kedua kau tidak tahu namanya altar timur mungkin tahu
sisa santai capai ditimbang diukur jebak lacak mendengarkan koridor bisu
pelan ejekan semburan kelenjar racun gema cermin petugas mengunci dikunci
terbuka membuka menutup ditutup mengangkat diangkat mengangkatnya membakar
dibakar membawanya membawa ditinggalkan meninggalkan ditinggal pergi
menemukan ditemukan mencari dicari melihat dilihat mendengar didengar
berkata mengatakan berkata bertanya menjawab meminta memohon mengancam
membujuk merayu berbohong menyembunyikan mengungkapkan membuktikan
menuduh membela memaafkan mengampuni menyambut mengantar menemani
mengikuti diikuti mengejar dikejar menyerang diserang memukul dipukul
menusuk ditebas menembak ditembak melempar dilempar menangkap ditangkap
mengikat diikat menjaga dijaga melindungi dilindungi membantu dibantu
membunuh dibunuh menelan ditelan mencerna dicerna memainkan dimainkan
meniru ditiru menebak ditebak meramal diramal menyamar berakting
mengambil diambil memberi diberi menerima diterima menolak ditolak
membuang dibuang menyimpan disimpan memakai dipakai melepas dilepas
memasang dipasang membaca dibaca menulis ditulis menggambar digambar
menghapus dihapus memasak dimasak memakan dimakan meminum diminum
tidur tertidur bangun terbangun bermimpi mengingat diingat melupakan
dilupakan menghafal dihafal mengetahui diketahui mengenal dikenal
menyadari disadari takut ditakuti berani memberanikan marah dimarahi
sedih menyedihkan senang menyenangkan membenci dibenci mencintai
dicintai percaya dipercaya meragukan diragukan berharap diharapkan
menginginkan diinginkan membutuhkan dibutuhkan mencukupi mencukupi
mengurangi dikurangi menambah ditambah menaikkan dinaikkan menurunkan
diturunkan memasuki dimasuki mengeluarkan dikeluarkan mendatangi
didatangi kembali mengembalikan dikembalikan melarikan melarikan
berjalan dijalani berhenti memberhentikan duduk menduduki berdiri
mendirikan berlutut berbaring membaringkan merangkak memanjat melompat
berenang menyelam terbang mendarat jatuh menjatuhkan bangkit
mengangkatkan menurunkan menaikkan mendorong didorong menarik ditarik
memutar diputar menggeser digeser menekan ditekan menahan ditahan
melepaskan dilepaskan mengikatkan melepaskan membuka membukakan
menutupkan menguncikan menyalakan dinyalakan memadamkan dipadamkan
membakar dibakar memanggang merebus menggoreng mengukus mencuci
dicuci membersihkan dibersihkan mengotori dikotori membasahi dibasahi
mengeringkan dikeringkan memanaskan dipanaskan mendinginkan didinginkan
memotong dipotong membelah dibelah mematahkan dipatahkan merusak
dirusak memperbaiki diperbaiki menyembuhkan disembuhkan mengobati
diobati membalut dibalut menjahit dijahit menambal ditambal merakit
dirakit meracik diracik mengasah diasah menempa ditempa mengukir
diukir memahat dipahat melukis dilukis menyanyi dinyanyikan menari
ditari memainkan dimainkan menonton ditonton mendengarkan didengarkan
berbicara dibicarakan berbisik dibisikkan berteriak diteriakkan
menangis ditangisi tertawa ditertawakan tersenyum disenyumi cemberut
mengangguk menggeleng mengedip berkedip menguap bersin batuk muntah
gemetar menggigil berkeringat berdarah membusuk membengkak memar
lecet sobek robek retak pecah hancur lebur lenyap hilang muncul
timbul tenggelam terapung melayang berputar bergoyang bergetar
berdenyut berdetak bernafas menghela menahan nafas sesak lega
lapar dahaga kenyang mual pusing pening lemas letih lesu segar
bugar sehat sakit demam menggigil meriang batuk pilek flu masuk
angin keracunan terinfeksi terlukai terluka patah terkilir keseleo
memar bengkak benjol gatal perih nyeri sakit pegal kram kesemutan
baal mati rasa lumpuh buta tuli bisu gagap cadel juling rabun
runtuhan gulungan siram kepakan meleset melewati menyapu barisanmu
lenteramu terguncang hebat lumut tercerna menang kalah berguna melonjak
sekarang dihancurkan dtk petak tanaman liar pengetahuan menghalangi
jalanmu terkoyak siasat dimuat penjara tinggalkan siaga rak kendalikan
tenang buat tinta urungkan bersihkan capaian putar pilihanmu campur
telan keilahian kini sekaranglah nantinya besok kemarin lusa dulu
nanti sebentar segera langsung tiba tiba mendadak perlahan pelan pelan
cepat lambat deras derasnya rintik gerimis hujan badai petir guntur
kilat angin sepoi sejuk hangat gerah pengap lembab keringat debu
jelaga asap uap embun kabut awan mendung cerah terang redup samar
jelas buram kabur fokus tajam tumpul halus kasar licin kesat lengket
berminyak berdebu berlumpur berpasir berkerikil berbatu berumput
berlumut berjamur berkarat lapuk rapuh kokoh kuat lemah lentur kaku
elastis kenyal keras lunak padat cair gas beku leleh mendidih membeku
menguap mengembun meresap menyerap bocor tetes menetes mengalir deras
meluap banjir genangan kubangan rawa lumpur pasir kerikil batu karang
tebing jurang lembah bukit gunung dataran padang hutan rimba belantara
semak belukar pohon kayu daun ranting akar batang kulit buah biji
bunga kelopak putik benang sari nektar madu getah damar rotan bambu
""".split())

# Kata yang sama di EN / proper name / istilah LOTM: bukan penanda Indonesia.
WHITELIST = set("""
tudor sela bram tingen alista beyonder sequence pathway potion
characteristic spirituality digestion madness hunger lantern ritual
elite boss party menu dialog area normal total final moral senior
run checkpoint save loadout skill gear item icon profile combo
provoke provoker hunter reader seer clown magician faceless polymath
detective student ratiocination pyromaniac conspirer red priest
ng hp sp dmG lv ui npc fan canon grade lv seq x y a i
altar acting craft crafting quest battle limb who hero armor equip over
drop torso target landscape exit main monster special tab environment
ending kind cap liar prop pickup milestone pistol gore browser tree slot
canvas javascript non game combat
""".lower().split())  # v158: kata Inggris homograf kamus ID bukan penanda ID

# --- Kategori ---------------------------------------------------------------
AUTOTEST_FUNCS = {"_setup_shot", "_capture_shot", "_check",
                  "_autotest_fight", "_run_autotest"}
FUNC_CATEGORY = {
    "_draw_loading": "title/loading", "_draw_title": "title/loading",
    "_draw_prolog": "prolog", "_draw_doc": "popup/doc",
    "_dialog_data": "dialog/NPC", "_draw_dialog": "dialog/NPC",
    "_dialog_action": "dialog/NPC", "_draw_settings": "settings",
    "_draw_portrait_gate": "settings", "_landscape_label": "settings",
    "_draw_end": "ending", "_finish_ending": "ending", "_win": "ending",
    "_die": "ending", "_epilogue": "ending", "_choices_summary": "ending",
    "_draw_coin": "coin/ritual", "_draw_coin_face": "coin/ritual",
    "_coin_flip": "coin/ritual", "_pick_coin": "coin/ritual",
    "_resolve_coin": "coin/ritual", "_coin_stakes": "coin/ritual",
    "_draw_ritual": "coin/ritual", "_draw_choice": "popup/dialog",
    "_draw_skill_tree": "skill", "_skill_def": "skill",
    "_learn_skill": "skill", "_act_skill": "skill/battle",
    "_use_skill_explore120": "skill", "_draw_buku": "journal/book",
    "_draw_profile": "menu/profile", "_profile_data": "menu/profile",
    "_portrait_conditions": "menu/profile", "_draw_battle": "battle",
    "_start_battle": "battle", "_end_battle": "battle",
    "_attack_limb": "battle", "_foe_turn": "battle",
    "_foe_turn_real": "battle", "_sela_battle_action": "battle",
    "_sela_strike": "battle", "_hurt_player": "battle",
    "_part_destroyed_msg": "battle", "_foe_died": "battle",
    "_party_battle_strike120": "battle", "_foe_skill120": "battle",
    "_draw_explore": "HUD/explore", "_objective_text": "HUD/objective",
    "_objective_short125": "HUD/objective", "_hud_rows125": "HUD/explore",
    "_hud_alerts51": "HUD/explore", "_status_texts": "HUD/explore",
    "_hint": "hint", "_draw_hint": "hint", "_say": "notif",
    "_notify124": "notif", "_interact": "explore/interact",
    "_use_item": "item", "_craft": "crafting", "_craft_desc": "crafting",
    "_can_craft": "crafting", "_equip_gear115": "loadout",
    "_cycle_gear115": "loadout", "_recruit120": "NPC/party",
    "_make_foe": "enemy", "_reset_run": "enemy/world",
    "_zone_at_cell": "zone", "_zone_weather_raw": "zone/HUD",
    "_limb_defs": "battle/limb", "_limb_label": "battle/limb",
    "_acting_guide": "journal/acting", "_acting_journal119": "journal/acting",
    "_acting_next119": "journal/acting", "_quest_side116": "journal/quest",
    "_boss_journal116": "journal/quest", "_gain_evidence": "journal/evidence",
    "_show_doc": "popup/doc", "_action": "menu/action",
    "_draw_menu": "menu", "_draw_menu_tabs": "menu",
    "_menu_bottom_buttons": "menu", "_draw_journal_map": "journal/map",
    "_check_achievements": "achievement", "_achieve": "achievement",
    "_npc_pair_line123": "NPC/dialog", "_party_banter122": "NPC/dialog",
    "_npc_reaction121": "NPC/dialog", "_npc_memory_line124": "NPC/dialog",
    "_npc_rel_label124": "NPC/dialog",
    "_load_checkpoint": "enemy/save-migration", "_telegraph_spec": "battle/telegraph",
    "_telegraph_spec2": "battle/telegraph", "_special_spec48": "battle/telegraph",
    "_special_spec48_raw": "battle/telegraph", "_foe_special48": "battle/telegraph",
    "_battle_bg_key": "zone/key", "_draw_zone_floor": "zone/key",
    "_zone_wall_tint": "zone/key", "_draw_ceiling54": "zone/key",
    "_audio_desired119": "zone/key", "_fire_cost": "zone/key",
    "_update_explore": "HUD/explore", "_art_action121": "item/artifact",
    "_draw_intro": "prolog", "_drop120": "item/material",
    "_sell_bahan120": "item/material", "_shortcut116": "journal/map",
    "_acting": "journal/acting", "_boss_counter116": "battle",
    "_variant_counter123": "battle", "_quest_arsip118_text": "journal/quest",
    "_foe_counter121": "battle", "_party_detail121": "loadout/party",
    "_build_load_queue": "title/loading", "_foe_pathway120": "enemy/pathway",
    "_limb_rename122": "battle/limb", "_update_npc_meet123": "NPC/dialog",
    "_vol_label": "settings", "_pathway_label112": "pathway",
    "_diff_label": "title/settings", "_ng_bonus119": "notif",
    "_load_meta": "internal/save", "_save_meta": "internal/save",
    "_save_checkpoint": "internal/save", "_ready": "title/loading",
    "_update_companion": "NPC/party", "_party_skill_name122": "NPC/party",
    "_party_upgrade122": "loadout/party", "_party_rawat122": "loadout/party",
    "_boss_phase_label116": "battle", "_advance_syarat_text114": "coin/ritual",
    "_advance_bahan114": "coin/ritual", "_acting_rows119": "journal/acting",
    "_ev_missing": "journal/evidence", "_set_evidence": "journal/evidence",
    "_objective_pos": "HUD/objective", "_pick_bekal": "title/bekal",
    "_new_game": "title/loading", "_key": "internal/input",
    "_press": "internal/input", "_input": "internal/input",
}
CONST_CATEGORY = {
    "EVIDENCE": "journal/evidence", "DOCS": "popup/doc",
    "PROLOG": "prolog", "SIGNS": "zone/sign", "DIFFS": "title/settings",
    "ACHIEVEMENTS": "achievement", "PATHWAYS111": "pathway",
    "ENDINGS119": "ending", "ACTING119": "journal/acting",
    "NPC_MEM_LABEL124": "NPC/dialog", "NPC_NAME123": "NPC",
    "BAHAN120": "item/material", "ARTEFAK120": "item/artifact",
    "CRAFTS": "crafting", "GEAR115": "loadout", "MAT_SOURCE115": "crafting",
    "STATION_LABEL": "crafting", "HINTS117": "hint",
    "VAGUE_HINTS": "hint/journal", "ZONES116": "zone",
    "LANDMARKS116": "journal/map", "PARTY120": "NPC/party",
    "SKILL_TREE": "skill", "ICON_KINDS": "internal/icon",
    "MAP": "internal/map", "NPC_ROUTE122": "internal/NPC",
    "NPC_PAIRS123": "internal/NPC", "KIND122": "internal/enemy",
    "CRAFT_STATION": "internal/crafting", "GEAR_BAHAN121": "internal/loadout",
    "OLD_NAME158": "internal/migration",  # v158 kunci nama lama save
}
MENU_TAB_CATEGORY = {"item": "inventory/item", "loadout": "loadout",
                     "rakit": "crafting", "bukti": "journal/evidence",
                     "buku": "journal/book", "karakter": "menu/profile",
                     "skill": "skill", "peta": "journal/map"}

WORD_RE = re.compile(r"[A-Za-z]+")
ID_LIKE = re.compile(r"^[a-z][a-z0-9_]*$|^[a-z]+:[a-z0-9_]+$")


def id_words_in(text):
    """Kata Indonesia terdeteksi dalam teks (whitelist dibuang).

    v158: prefix protokol ikon label tombol ("garam|TEKS",
    "circle:daun|TAKE|...") adalah id ikon internal, bukan teks
    pemain — buang segmen sebelum "|" terakhir yang berupa id.
    """
    if "|" in text:
        parts = text.split("|")
        if re.fullmatch(r"(circle|primary|danger|menu|cmd):[a-z_]+|[a-z_]+",
                        parts[0]):
            text = "|".join(parts[1:])
    hits = []
    for w in WORD_RE.findall(text.lower()):
        if w in WHITELIST:
            continue
        if w in ID_WORDS or w in ("nya", "pemicu", "patahkan") or (len(w) > 5 and w.endswith("nya")):  # v158 QA fragmen konkatenasi
            hits.append(w)
    return hits


def lex_gdscript(src):
    """Yield (line, value, next_nonspace_char) untuk tiap string literal."""
    i, line, n = 0, 1, len(src)
    while i < n:
        c = src[i]
        if c == "\n":
            line += 1; i += 1
        elif c == "#":
            while i < n and src[i] != "\n":
                i += 1
        elif c in "\"'":
            start_line = line
            if src.startswith(c * 3, i):
                end = src.find(c * 3, i + 3)
                end = n if end < 0 else end
                value = src[i + 3:end]
                line += value.count("\n")
                i = end + 3
            else:
                j, buf = i + 1, []
                while j < n and src[j] != c and src[j] != "\n":
                    if src[j] == "\\" and j + 1 < n:
                        esc = src[j + 1]
                        buf.append({"n": "\n", "t": "\t"}.get(esc, esc))
                        j += 2
                    else:
                        buf.append(src[j]); j += 1
                value = "".join(buf)
                i = j + 1
            k = i
            while k < n and src[k] in " \t":
                k += 1
            yield start_line, value, (src[k] if k < n else "")
        else:
            i += 1


def classify(value, func, const, line_text, next_char):
    """(scope, visibility, category) heuristik, lihat docstring."""
    if func in AUTOTEST_FUNCS:
        return "autotest/shot", "internal", "autotest/shot"
    scope = "data" if const else "gameplay"
    cat = CONST_CATEGORY.get(const) or FUNC_CATEGORY.get(func) or "other"
    if func == "_draw_menu":
        cat = "menu"  # diperhalus pemanggil via menu_tab terakhir
    v = value.strip()
    # --- internal pasti ---
    if (not v or len(v) == 1 or ID_LIKE.match(v)
            or v.startswith(("res://", "user://", "--", ":"))
            or re.search(r"\.(png|json|ogg|wav|tscn|gd|svg|import)$", v)
            or re.fullmatch(r"[#.+A-Za-z]{20,}", v)          # baris MAP
            or re.fullmatch(r"[\d\s\W_]+", v)                 # angka/simbol
            or (next_char == ":" and " " not in v)            # /match key
            or re.fullmatch(r"[a-z]+(_[a-z0-9]+)+", v)       # snake id
            or re.fullmatch(r"[a-z0-9_]+:[a-z0-9_]*", v)     # action protocol
            or re.fullmatch(r"_[a-z0-9_]+", v)                # suffix id
            or re.fullmatch(r"\|[a-z0-9_]+", v)               # memo key suffix
            or v.startswith(".")                              # .tmp dsb
            or re.fullmatch(r"#[0-9a-fA-F]{3,8}", v)          # warna hex
            or "@" in v or "__" in v                          # prop key / JS bridge
            or re.fullmatch(r"[a-z]+[A-Z]\w*", v)):           # camelCase key LDtk
        return scope, "internal", cat
    if cat.startswith("internal"):
        return scope, "internal", cat
    # --- tampak pemain ---
    if (id_words_in(v) and WORD_RE.search(v)                  # fragmen concat ID
            or " " in v and WORD_RE.search(v)
            or re.fullmatch(r"[A-Z][A-Z ]{2,}", v)
            or const in CONST_CATEGORY and not cat.startswith("internal")
            or re.search(r"_txt\(|_btn\(|_say\(|_notify|_hint\(|_show_doc\(",
                         line_text)):
        return scope, "visible", cat
    return scope, "ambiguous", cat


def scan_main():
    path = ROOT / "scripts" / "main.gd"
    src = path.read_text(encoding="utf-8")
    lines = src.splitlines()
    # peta baris -> func/const/menu_tab aktif
    func_at, const_at, tab_at = {}, {}, {}
    func = const = tab = ""
    for idx, ln in enumerate(lines, 1):
        m = re.match(r"func\s+(\w+)", ln)
        if m:
            func, const, tab = m.group(1), "", ""
        m = re.match(r"const\s+(\w+)", ln)
        if m:
            const = m.group(1)
        m = re.search(r'menu_tab\s*==\s*"(\w+)"', ln)
        if m:
            tab = m.group(1)
        func_at[idx], const_at[idx], tab_at[idx] = func, const, tab
    rows = []
    for line, value, nxt in lex_gdscript(src):
        func, const = func_at.get(line, ""), const_at.get(line, "")
        scope, vis, cat = classify(value, func, const,
                                   lines[line - 1] if line <= len(lines) else "",
                                   nxt)
        if func == "_draw_menu" and tab_at.get(line):
            cat = MENU_TAB_CATEGORY.get(tab_at[line], "menu")
        hits = id_words_in(value)
        rows.append({"file": "scripts/main.gd", "line": line, "value": value,
                     "func": func, "const": const, "scope": scope,
                     "visibility": vis, "category": cat, "id_words": hits})
    return rows


def scan_aux():
    """Teks pemain di shell.html / project.godot / identifier LDtk."""
    rows = []
    shell = ROOT / "web" / "shell.html"
    if shell.exists():
        for i, ln in enumerate(shell.read_text(encoding="utf-8").splitlines(), 1):
            for text in re.findall(r">([^<>{}]{2,})<|'([^']{3,})'", ln):
                t = (text[0] or text[1]).strip()
                if t and WORD_RE.search(t):
                    rows.append({"file": "web/shell.html", "line": i,
                                 "value": t, "func": "", "const": "",
                                 "scope": "web", "visibility": "visible",
                                 "category": "title/loading",
                                 "id_words": id_words_in(t)})
    proj = ROOT / "project.godot"
    if proj.exists():
        for i, ln in enumerate(proj.read_text(encoding="utf-8").splitlines(), 1):
            m = re.match(r'config/(name|description)="(.*)"', ln)
            if m:
                rows.append({"file": "project.godot", "line": i,
                             "value": m.group(2), "func": "", "const": "",
                             "scope": "project", "visibility": "visible",
                             "category": "title/loading",
                             "id_words": id_words_in(m.group(2))})
    for ldtk in sorted((ROOT / "assets" / "level").glob("*.ldtk")):
        data = json.loads(ldtk.read_text(encoding="utf-8"))
        vals = []
        def walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ("identifier", "__identifier") and isinstance(v, str):
                        vals.append(v)
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(data)
        for v in vals:
            rows.append({"file": str(ldtk.relative_to(ROOT)), "line": 0,
                         "value": v, "func": "", "const": "", "scope": "level",
                         "visibility": "internal", "category": "internal/level",
                         "id_words": id_words_in(v.replace("_", " "))})
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--list", metavar="KATEGORI",
                    help="daftar string ID visible pada kategori (substring)")
    ap.add_argument("--list-visible", action="store_true",
                    help="daftar semua string ID visible")
    ap.add_argument("--list-ambiguous", action="store_true",
                    help="daftar string ambiguous ber-ID (cek manual)")
    ap.add_argument("--json", metavar="PATH", help="tulis semua baris ke JSON")
    ap.add_argument("--fail-over", type=int, metavar="N",
                    help="exit 1 bila ID visible main.gd > N")
    args = ap.parse_args()

    rows = scan_main()
    aux = scan_aux()
    id_rows = [r for r in rows if r["id_words"]]
    vis_id = [r for r in id_rows if r["visibility"] == "visible"]
    amb_id = [r for r in id_rows if r["visibility"] == "ambiguous"]
    int_id = [r for r in id_rows if r["visibility"] == "internal"]

    def show(sel, title):
        print(f"\n== {title} ({len(sel)}) ==")
        for r in sel:
            print(f"{r['file']}:{r['line']} [{r['category']}] "
                  f"{r['value']!r}  <- {','.join(sorted(set(r['id_words'])))}")

    if args.list or args.list_visible or args.list_ambiguous:
        if args.list:
            show([r for r in vis_id if args.list.lower() in r["category"].lower()],
                 f"ID visible kategori ~{args.list}")
        if args.list_visible:
            show(vis_id, "ID visible scripts/main.gd")
        if args.list_ambiguous:
            show(amb_id, "ID ambiguous (cek manual)")
        return 0

    print("AUDIT EN v158 — baseline (read-only)")
    print(f"scripts/main.gd: {len(rows)} string literal, "
          f"{len({r['value'] for r in rows})} unik")
    for scope, n in collections.Counter(r["scope"] for r in rows).most_common():
        print(f"  scope {scope}: {n}")
    for vis, n in collections.Counter(r["visibility"] for r in rows).most_common():
        print(f"  {vis}: {n}")
    print(f"terdeteksi Indonesia: {len(id_rows)} literal "
          f"({len({r['value'] for r in id_rows})} unik) = "
          f"visible {len(vis_id)} + ambiguous {len(amb_id)} + "
          f"internal {len(int_id)}")
    print(f"  visible unik: {len({r['value'] for r in vis_id})}, "
          f"ambiguous unik: {len({r['value'] for r in amb_id})}")
    print("\nID visible per kategori:")
    for cat, n in collections.Counter(r["category"] for r in vis_id).most_common():
        uniq = len({r["value"] for r in vis_id if r["category"] == cat})
        print(f"  {cat}: {n} literal ({uniq} unik)")
    print("\nID visible per func/const teratas:")
    top = collections.Counter(r["const"] or r["func"] or "(top)"
                              for r in vis_id)
    for name, n in top.most_common(15):
        print(f"  {name}: {n}")
    words = collections.Counter(w for r in vis_id for w in set(r["id_words"]))
    print("\nkata ID tersering (visible): " +
          ", ".join(f"{w}:{n}" for w, n in words.most_common(25)))
    print("\nfile lain:")
    for f in sorted({r["file"] for r in aux}):
        sel = [r for r in aux if r["file"] == f]
        sel_id = [r for r in sel if r["id_words"]]
        print(f"  {f}: {len(sel)} teks/identifier, {len(sel_id)} ber-ID "
              f"({sum(1 for r in sel_id if r['visibility']=='visible')} visible)")
        for r in sel_id:
            if r["visibility"] == "visible":
                print(f"    :{r['line']} {r['value']!r}")
    if args.json:
        Path(args.json).write_text(json.dumps(rows + aux, ensure_ascii=False,
                                              indent=1), encoding="utf-8")
        print(f"\nJSON: {args.json} ({len(rows)+len(aux)} baris)")
    if args.fail_over is not None and len(vis_id) > args.fail_over:
        print(f"\nGATE GAGAL: ID visible {len(vis_id)} > {args.fail_over}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
