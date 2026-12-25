# Penjara Tudor v158 — QA independen final

Tanggal: 25 Des 2026. Verifikasi mandiri (laporan Mechanics tidak dipercaya
begitu saja). QA TIDAK commit/tag/push/deploy.

## Verdict: SIAP commit/tag/push/deploy v158

Sesudah perbaikan kecil QA di bawah. Verdict HP Klein tetap QC final.

## Bukti angka (dijalankan sendiri)

- Gate bahasa: `python3 tools/audit_english_v158.py --fail-over 0`
  → exit 0; visible ID **0**, ambiguous ID **0** (31.171 literal,
  visible 3.032, internal ID 9.616 = key/save/autotest/komentar).
  `web/shell.html` 0 ID, `project.godot` 0 ID, LDtk 0 visible.
- Autotest penuh (sebelum & sesudah fix QA, dua kali):
  `~/workspace/tools/godot/Godot_v4.7.2-stable_linux.x86_64 --headless --path . -- --autotest`
  → `AUTOTEST PASS 5638 cek`, exit 0, FRAME explore 10,44 ms lalu 10,99 ms.
- Screenshot: 19 file `qc/v158-after/` dibaca visual semua
  (title/explore/dialog/journal/loadout/skill/crafting/battle/boss/
  settings/ending/coin 844x390 + title/battle/boss/dialog/loadout/
  settings/coin 740x360). Shot ulang QA ending/skill/loadout via
  `xvfb-run -a Godot --path . --resolution 844x390 -- --shot=f158_*`:
  AUDIT oob=0 overlap=0 ketiganya; hasil disalin menimpa file qc terkait.

## Cacat ditemukan QA + diperbaiki sendiri

1. **Sisa Indonesia lolos gate** (fragmen konkatenasi): 5 pesan battle
   "...right handnya.", "Read Tracks: Right handnya pemicu X. Patahkan
   di sana.", idem Divination, Sela miss/stab, party strike. Audit
   melewatkannya karena "nya" ≤5 huruf dan "pemicu/patahkan" di luar
   kamus. Diperbaiki jadi kalimat EN utuh ("its right hand",
   "triggers … Break it there.") + gate diperkeras
   (`nya/pemicu/patahkan` kini terdeteksi) agar regresi tertangkap.
2. Loadout: subteks formasi "tight (guard)/…/guard (recover)" dobel
   membingungkan → "tight (guarded line) / wide (skill dmg) / guard
   (recover)".
3. Ending: badan teks kekecilan, glyph menyatu di 844 ("and" terbaca
   "ard", "Two"→"Iwo"); ikon menimpa judul. Font badan naik
   (step ≤38, font ≤28), ikon naik + mengecil. Shot ulang terbaca bersih.
4. Skill: label "Active battle slots" tertutup tombol slot di layar
   kecil → slot turun 6px, label bebas.

Spot-check manual di luar gate: grep kata fungsi Indonesia
(yang/tidak/dengan/kau/…) di scope gameplay hanya menemukan key
internal (`mati/dengar/pergi/tanpa` = id) + 5 fragmen di atas;
40 string visible acak (dialog/battle/menu/ending/notif dinamis)
Inggris wajar, sesekali ringkas-janggal tapi terbaca. Whitelist audit
dicek: isinya proper name/LOTM/homograf EN (area, final, liar=EN,
over, main…) — tidak menyembunyikan teks Indonesia asli; prefix ikon
`garam|TEKS` memang id internal. Display-map lengkap: armor 8/8 id,
order/formation/limb terpetakan, `OLD_NAME158` migrasi nama
zona/musuh lama (miniboss_kills, visited116, foe name) ke EN.

## Visual per layar (844 + 740)

- Title: TUDOR PRISON, satu primary amber (CONTINUE bila ada save),
  NG+ merah redup, marker **v158** kanan bawah, teks muat dua ukuran.
- Explore: analog kiri, ACT/BAG kanan, pill Journal atas-tengah,
  chip zona EN, tengah bersih. Panel Sela kanan-atas masih padat
  (bar bertumpuk ikon) — terbaca, bukan regresi v158.
- Dialog: nameplate di dalam panel, pilihan seragam EN, bust tak
  tertutup; "EVIDENCE 1/6" di dunia.
- Journal/Loadout/Crafting/Skill: tab EN, **X jelas** kanan-atas,
  list tidak menembus SETTINGS, aksi kanan (CHANGE/DRAW/SELL) jelas,
  skill belum dipelajari kosong samar, slot kosong tetap kosong.
- Battle/Boss: chip zona di kanan analog **tidak terpotong lagi**
  ("LOWER WELL"/"LOWER PRAYER ROOM"), label limb satu pill di atas
  musuh ("Right hand 15/15", "Warden's mask 42/42"), highlight bentuk
  persis tanpa lingkaran/ikon di badan, ATTACK primary amber/BACK
  plain, slab bawah seamless, analog kiri tak menimpa pill.
  Sisa: kluster boss kanan-atas masih ramai (nameplate+PHASE+Seq+
  tarot bertumpuk tepi) dan ikon pill pesan menyentuh awal teks —
  kosmetik, tidak menghalangi baca/main.
- Settings: tier-3 bersih, X, "EVIDENCE MARKERS: OFF", marker v158.
- Coin: FATE SEAL, HEADS (lentera)/TAILS (gerhana) terbaca,
  CHOOSE HEADS amber vs CHOOSE TAILS merah redup.
- Ending: sesudah fix terbaca, tombol Back di dalam panel.
- Border: 4 tier konsisten, teal pensiun, tidak ada double-border
  berlian di semua tombol lagi; tengah layar bersih di explore/battle.

## Locks terverifikasi

- Mulai manusia biasa: `beyonder=false, sequence=0, evidence_stage=0`;
  journal "Prisoner · Human · Evidence 2/6"; marker bukti default OFF
  (`guide_on` default false).
- Api hanya Pyromaniac Seq.7 di teks ("Fire only at Pyromaniac Seq.7",
  ritual "Fire only answers at Pyromaniac Seq.7"); Reader/Seer tanpa
  api eksplisit di ritual/ending; autotest 5638 menjaga mekaniknya.
- Limb highlight tanpa lingkaran (visual battle/boss).
- Analog kiri + tombol kanan (explore/battle); landscape settings.
- Save: checkpoint tetap **v157** (`"v": 157`), migrasi nama
  `OLD_NAME158` untuk save lama; autotest fuzz/migrasi hijau.
- Marker v158: title + settings + shell/project "Tudor Prison".

## Sisa risiko jujur

- Gate kamus = batas bawah; string ID satu kata di luar kamus bisa
  lolos (terbukti fragmen "nya" — sudah diperkeras, tapi kelas
  fragmen lain mungkin ada). Spot-check manual menutup sebagian.
- Save asli Klein v157 tidak diuji langsung (hanya autotest migrasi +
  baca kode `OLD_NAME158`); nama musuh/zona lama di luar peta akan
  tampil apa adanya.
- Shell loading EN diverifikasi teks/diff, tidak dirender visual.
- Teks terpanggang di sheet Gemini tidak dicek satu-satu (title/
  tarot di shot bersih).
- Panel Sela explore padat + kluster boss ramai (kosmetik, di atas).
- Frame/FPS HP asli + rasa sentuh: verdict Klein.
