# PENJARA TUDOR

RPG dungeon gelap fan non-komersial (Godot 4.7.2). Fear and Hunger-inspired + LOTM Red Priest.
Manusia biasa mengikuti 6 bukti menjadi Beyonder Red Priest di penjara bawah Reruntuhan Tudor.
Api hanya terbuka di Pyromaniac Seq.7; Provoke di Seq.8; Hasutan/Konspirasi/Transformasi Api di Conspirer Seq.6.

**Main di browser: https://gareui.github.io/penjara-tudor-godot/**

## Cara main
- Landscape terkunci walau layar portrait (permainan diputar landscape; kunci asli + fullscreen tetap ada di menu **Pengaturan**). Analog kiri floating untuk gerak (tap lantai tidak menggerakkan), tombol kanan untuk interaksi/tas.
- Sentuh musuh = combat turn-based: sasar anggota tubuh langsung di badan musuh (highlight amber) — geser analog, tombol arah, atau ketuk badannya, lalu SERANG. Anggota: kepala, torso, tangan kanan/kiri, kaki kanan/kiri, plus bagian khusus (gelang kunci penjaga, lentera lilin pemuja, topeng boss, perisai+rantai sipir, sayap kabut+panji gema, rahang+ekor sengat anjing).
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
- v15: pixel identitas ramping (`tools/draw_identity_v15.py`): figur tinggi ramping ~7 kepala, mantel panjang berlapis (kerah/lapel/rompi dalam/kancing kuningan/saku/belt/trim hem), celana ramping + sepatu runcing, depan/samping/belakang terbaca — bukan model kartun v14. Identitas orisinal per tokoh: hero topi+syal merah+bros lentera+senapan+lentera tangan; Sela hood ungu+bros bulan sabit+rantai pinggang; penjaga helm visor+epaulet+lencana+gelang kunci; tahanan compang-camping+janggut+belenggu; pemuja jubah merah+emblem matahari+lentera lilin; boss topeng tulang+mahkota+medali darah+jubah; sipir helm penuh+pelat dada+perisai+rantai; gema hood hampa+sayap kabut+panji; Sela wraith kerudung+rantai; anjing ramping rusuk+rahang+ekor sengat. Portrait bust besar, item ber-tag berlian amber Tudor. Animasi frame by frame 620 frame tetap, anchor target limb disesuaikan badan ramping, perisai sipir di tangan kanan musuh (kiri layar). Referensi Klein hanya arah gaya, tidak disalin. Save tetap format lama.
- v14: pixel dibuat ulang DARI NOL (`tools/draw_from_zero_v14.py`, tidak membaca/grading sprite lama) + animasi frame by frame nyata. 10 aktor (hero, Sela, penjaga, tahanan, pemuja, boss, sipir, gema, Sela wraith, anjing): sheet eksplorasi 37 frame (idle 4, jalan bawah/atas/samping 6+6+6, serangan 6, kena 3, mati 6) + sheet battle 25 frame (idle 4, serangan 6, jurus 6, kena 3, mati 6) = 62 frame/aktor, 620 frame total. Portrait 10, model item 13, props 7 juga digambar ulang dari nol. Lunge/tilt/bob prosedural aktor dihapus; target limb highlight disesuaikan ke badan art baru. Proyek Piskel berisi semua frame. Save tetap format lama.
- v13: landscape terkunci walau portrait, party mengikuti jejak langkah tanpa nabrak, remodel portrait (9 portrait baru) + model karakter/musuh + 13 model item (`tools/remodel_art_v13.py`, proyek Piskel diperbarui), target limb langsung di badan musuh dengan highlight + analog/arah/ketuk, animasi jalan/serangan/kena/jurus/mati, efek jurus per skill. Save lama termigrasi (lengan/kaki dipecah kanan-kiri).
- v12: pixel dibuat ulang lebih jelas (`tools/redraw_pixels_v12.py`, proyek `assets/piskel/*.piskel` diperbarui): lantai lempeng besar + tembok bata digambar baru, props (altar+lilin, tong, peti, kasur, tulang, rantai, obor) digambar ulang terbaca bentuknya, karakter dibersihkan dari speckle, outline+rim light amber, detail wajah/pakaian/senjata ditegaskan, api di tangan cultist battle diganti lilin (api hanya Seq.7), skala aktor/props diperbesar. Ciri Tudor dipertahankan: palet hitam/abu/sepia/lumut/krem/merah kusam, lentera amber.
- v11: patch visual LDtk+Piskel. Level `assets/level/penjara_tudor.ldtk` (LDtk 1.5.3, dibangun `tools/build_ldtk_level.py`) dibaca runtime: layer Collisions diverifikasi cocok denah, layer Decor mengecat 212 tile autotile (retak/lumut/puing/noda/genangan/goresan lantai; lumut/retak/rantai/panji tembok), Entities penanda spawn. Sprite terlemah dirapikan (`tools/refine_sprites_piskel.py`, proyek `assets/piskel/*.piskel` bisa dibuka di Piskel): rim light hero/penjaga/sipir/boss, api di tangan pemuja diganti lilin (api hanya Seq.7), rantai dicerahkan, tulang diturunkan nadanya, kasur diperbesar, obor ber-bara. Efek pixel prosedural orisinal: bara obor, debu lentera, percik bukti/kena, bara api battle Seq.7/6. Battle berlengkung+rantai+panji+puing. Save tetap format v10.
- v12 pixelfx (patch-gg/pixelfx): 9 efek terpilih dirender jadi strip PNG `assets/fx/` (torch, candle, flame-pillar Seq.7+, hit-spark, bleeding, collect-burst bukti, magic-circle ritual, curse madness, dark-explosion boss) dengan palet Tudor, frame dipangkas untuk HP. Lisensi MIT © Patch & Hugo Duprez disertakan di `assets/fx/LICENSE-pixelfx.txt` + `NOTICE-pixelfx.md`, kredit di menu Pengaturan. Font "Patch Pixel" TIDAK dipakai (bukan MIT).
- v10: tangga playable satu langkah lagi — acting Pyromaniac (membakar) penuh, lalu altar + 1 characteristic naik **Conspirer Seq.6**: Hasutan (musuh melukai diri), Konspirasi (musuh menyerang bayangan), Transformasi Api (hindari serangan/kabur pasti). Seq.5 Reaper jujur berhenti: ritual formalnya (konspirasi menangkap target lebih tinggi hidup-hidup) bukan di penjara ini. Dokumen ke-5 arsip konspirasi Alista di ruang panji, Hasut Bram, pilihan Conspirer membakar Panji Hangus, ending Conspirer. Checkpoint v10, save v9 termigrasi. Riset kanon: `research/riset-conspirer-seq6.md`.

## Build
```
G=~/workspace/tools/godot/Godot_v4.7.2-stable_linux.x86_64
$G --headless --path . -- --autotest
$G --headless --path . --export-release "Web" build/web/index.html
```
