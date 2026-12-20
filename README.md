# PENJARA TUDOR

RPG dungeon gelap fan non-komersial (Godot 4.7.2). Fear and Hunger-inspired + LOTM Red Priest.
Hunter Seq.9 terlempar ke penjara bawah Reruntuhan Tudor. Api hanya terbuka di Pyromaniac Seq.7.

**Main di browser: https://gareui.github.io/penjara-tudor-godot/**

## Cara main
- Landscape (kunci landscape + fullscreen ada di menu **Pengaturan**, dari title atau tas). Analog kiri floating untuk gerak (tap lantai tidak menggerakkan), tombol kanan untuk interaksi/tas.
- Sentuh musuh = combat turn-based: pilih anggota tubuh (kepala/tangan/kaki/torso), lalu Serang/Trap/Senses/Guard/Item/Kabur.
- Cedera per anggota: tangan = damage turun, kaki = gerak lambat, kepala = sanity turun.
- Tas membuka tab **Karakter**: potret Hunter + profil (Sequence, tubuh/lapar/pikiran, madness, digestion, cedera anggota, equipment, status).
- Hunger, sanity, madness, Spirituality, digestion berjalan. Makanan langka.
- Ambil kunci di ruang siksa, kalahkan Kepala Penjara Tudor, keluar gerbang timur.
- Mati = run berakhir permanen; pengetahuan/resep tersimpan.

## Build
```
G=~/workspace/tools/godot/Godot_v4.7.2-stable_linux.x86_64
$G --headless --path . -- --autotest
$G --headless --path . --export-release "Web" build/web/index.html
```
