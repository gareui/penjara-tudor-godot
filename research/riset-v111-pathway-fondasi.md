# Riset v111 — fondasi pathway tambahan (siklus 78)

Arahan Klein 21 Des: skala makin besar, tambah fitur + pathway biar megah,
terhubung ke sistem yang ada, bukan tumpukan sistem membingungkan.
Canon lock: mulai manusia biasa; evidence menuju Beyonder; api hanya
Red Priest Pyromaniac Sequence 7; narasi tease bertahap, karakter tidak
tahu istilah Beyonder sebelum diajarkan diegetik; skill kosong bila belum
didapat; menu Loadout/Skill/Rakit terpisah + bust party; lentera nyaman.

## Keputusan v111 (fondasi bersih, bukan setengah jadi)

- Registry `PATHWAYS111` di scripts/main.gd: 3 jalur terdaftar dengan
  identitas, tangga Sequence, ritual, digestion, arah ending, api_seq.
  - Red Priest (playable penuh): Hunter 9 → Provoker 8 → Pyromaniac 7
    (api terbuka di sini, satu-satunya) → Conspirer 6. Ritual altar bukti
    Tudor, digestion memainkan nama, ending panji/gerbang.
  - Reader (jejak): Reader 9 → Student of Ratiocination 8 → Detective 7.
    Identitas membaca jejak/menyimpulkan/membuktikan. Ritual meja arsip
    sitaan (membaca daftar nama tanpa mencoret). Digestion menyelesaikan
    simpulan dari bukti nyata. Ending: nama terbaca utuh, keluar sebagai
    saksi. Tanpa api.
  - Seer (jejak): Seer 9 → Clown 8 → Magician 7. Identitas koin nasib,
    pertunjukan, pengalihan. Ritual timbangan bawah + koin perak di air
    kanal. Digestion menebak yang benar lalu menanggung salahnya.
    Ending: keluar lewat pertunjukan yang tidak dicatat. Tanpa api.
- Prop in-world `prop_jejak_jalur` di lorong Kanal Bawah (32.5, 47.5):
  koin perak berdiri di sisinya + buku basah yang tidak hancur. Interaksi
  sekali catat `choices["jalur_lain"]="jejak"`, pikiran +4, madness +3,
  teks tease tanpa menyebut Beyonder/Sequence/pathway. Tersimpan di
  checkpoint (choices), migrasi save lama aman.
- Reader/Seer BELUM bisa dipilih/diminum di v111: tidak ada menu kosong,
  tidak ada skill tease. Pemain hanya menemukan jejaknya.

## Rencana v112 (Reader playable Seq.9–7)

- Pilihan jalur di ritual: sesudah 6 bukti, altar menawarkan potion
  Hunter (Red Priest) ATAU — bila jejak jalur ditemukan + dokumen arsip
  dibaca — ramuan Reader di meja arsip sitaan. Satu jalur per run.
- Skill Reader memakai menu Skill yang sama (kosong sebelum didapat):
  Baca Jejak (reveal telegraf/kelemahan anggota), Simpulan (damage naik
  bila target yang sama dianalisis berurutan), Bukti Kuat (batalkan
  spesial musuh sekali), Detective: Rekonstruksi (serangan berantai ke
  anggota yang sudah dibaca). Tanpa api.
- Digestion: membaca dokumen/prop baru + simpulan benar di battle;
  acting = membuktikan, bukan membunuh.
- Ending arah: "SAKSI" — keluar gerbang/kanal membawa daftar nama utuh;
  boss bisa dilewati dengan bukti, bukan hanya dibunuh.
- Visual: portrait/sheet hero varian Reader (kacamata rantai, buku rantai),
  ikon skill keluarga buku/mata, bust menu mengikuti jalur.

## Rencana v113 (Seer playable Seq.9–7)

- Ritual timbangan bawah: koin perak + jejak jalur + 6 bukti → potion
  Seer; koin nasib jadi mekanik inti (kepala/ekor terbaca, bukan judi
  buta: pemain memilih taruhan).
- Skill: Ramalan (lihat telegraf berikutnya), Clown: Pengalihan (musuh
  menyerang bayangan), Langkah Licin (hindar), Magician: Tukar Tempat
  dengan Sela/bayangan, Kertas Pengganti (tahan satu pukulan mematikan).
  Tanpa api.
- Digestion: tebakan koin/ramalan benar; salah tebakan menaikkan madness
  tapi tetap digestion kecil (menanggung salahnya).
- Ending arah: "PERTUNJUKAN TERAKHIR" — keluar lewat kanal/gerbang saat
  penjaga menonton bayangan; Sela tetap tidak ditinggal.
- Visual: hero varian Seer (topi tinggi robek, koin rantai), FX koin/
  kertas, bust menu mengikuti jalur.

## Batas jujur v111

Registry + jejak adalah fondasi; Reader/Seer belum playable. Angka skill,
ritual, dan ending di atas adalah rencana v112–v113, belum teruji balance.
