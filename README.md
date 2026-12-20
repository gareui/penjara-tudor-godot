# PENJARA TUDOR

RPG dungeon gelap fan non-komersial (Godot 4.7.2). Fear and Hunger-inspired + LOTM Red Priest.
Manusia biasa mengikuti 6 bukti menjadi Beyonder Red Priest di penjara bawah Reruntuhan Tudor.
Api hanya terbuka di Pyromaniac Seq.7; Provoke di Seq.8; Hasutan/Konspirasi/Transformasi Api di Conspirer Seq.6.

**Main di browser: https://gareui.github.io/penjara-tudor-godot/**

## Cara main
- Landscape (kunci landscape + fullscreen ada di menu **Pengaturan**, dari title atau tas). Analog kiri floating untuk gerak (tap lantai tidak menggerakkan), tombol kanan untuk interaksi/tas.
- Sentuh musuh = combat turn-based: pilih anggota tubuh (kepala/tangan/kaki/torso), lalu Serang/Trap/Senses/Guard/Item/Kabur.
- Cedera per anggota: tangan = damage turun, kaki = gerak lambat, kepala = sanity turun.
- Loading berlogo Penjara Tudor dengan progres unduhan + preload aset jujur (shell HTML kustom `web/shell.html`).
- Ikon petunjuk semua sistem (bukti/lapar/pikiran/madness/anggota tubuh/item/skill terkunci/tujuan/boss/save) + border popup satu bahasa Tudor.
- Tas membuka tab **Karakter**: potret Hunter + profil (Sequence, tubuh/lapar/pikiran, madness, digestion, cedera anggota, equipment, status). Tab **Bukti** = jurnal evidence.
- Hunger, sanity, madness, Spirituality, digestion berjalan. Makanan langka.
- Ambil kunci di ruang siksa, kalahkan Kepala Penjara Tudor, keluar gerbang timur.
- Mati = run berakhir permanen; pengetahuan/resep tersimpan.
- v8: prolog cerita, 4 dokumen Tudor, NPC Bram (suap perak/roti/provoke) dan pemuja sekarat.
- Sela: beri roti = ia jadi party (mengikuti + membantu battle, bisa tumbang); renggut characteristic-nya = ia menunggumu di gerbang sebagai wraith.
- Digestion lewat acting, bukan membunuh: Hunter berburu/bertahan, Provoker memancing, Pyromaniac membakar. Penuh -> ritual di altar (1 characteristic) untuk naik Sequence.
- Musuh baru: Anjing Penjara (cepat, daging), Sipir Besi (perak). Limb musuh berpengaruh: lengan hancur = damage turun, kaki hancur = tak bisa serangan nasib, torso berdarah tiap giliran. Boss punya fase 2.
- Tidur di kasur = checkpoint, terbatas 3x per run, tetap lempar Segel Nasib. LANJUT memuat checkpoint.
- 9 akhir: manusia biasa, kabur, berdua, Pyromaniac, Conspirer, gila, dan tiga soal panji hangus (angkat utuh/angkat retak/bakar sebagai Conspirer). Madness tinggi = bisikan + halusinasi.
- Ada ruangan yang tidak ada di denah. Dinding retak di belakang altar. Jangan angkat panjinya kalau pikiranmu retak.
- v9: art khusus Anjing Penjara/Sipir Besi/Gema Alista/Sela (party+wraith), skill Rantai Sela (mengikat musuh 1 giliran tiap 3 giliran), checkpoint menyimpan HP/posisi musuh (save v8 tetap termigrasi), balance acting/lapar/lentera, audio loop mulus + fade, performa darkness diringankan.
- v10: tangga playable satu langkah lagi — acting Pyromaniac (membakar) penuh, lalu altar + 1 characteristic naik **Conspirer Seq.6**: Hasutan (musuh melukai diri), Konspirasi (musuh menyerang bayangan), Transformasi Api (hindari serangan/kabur pasti). Seq.5 Reaper jujur berhenti: ritual formalnya (konspirasi menangkap target lebih tinggi hidup-hidup) bukan di penjara ini. Dokumen ke-5 arsip konspirasi Alista di ruang panji, Hasut Bram, pilihan Conspirer membakar Panji Hangus, ending Conspirer. Checkpoint v10, save v9 termigrasi. Riset kanon: `research/riset-conspirer-seq6.md`.

## Build
```
G=~/workspace/tools/godot/Godot_v4.7.2-stable_linux.x86_64
$G --headless --path . -- --autotest
$G --headless --path . --export-release "Web" build/web/index.html
```
