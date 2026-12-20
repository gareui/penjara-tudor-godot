# QC Penjara Tudor v22 (siklus 7)

## Miniboss sheet baru (`tools/draw_v22.py`)
- Sipir Sumur: kind sendiri `sipir_sumur` — kolom basah (bahu 1.34,
  pinggang 0.76, kaki 40/torso 32, tumpuan rapat 0.70, leher tenggelam),
  helm ember sumur berlumut + celah mata + tetesan, ember air lumut di
  tangan, gulungan rantai basah di bahu (armor: damage masuk -12% selama
  utuh), segel amber. Telegraf = ember sumur.
- Penakar Rantai: kind sendiri `penakar` — bahu segitiga 1.55 meruncing
  ke pinggang 0.82, kaki pendek tumpuan lebar, lengan 1.65, bungkuk,
  celemek kulit berbelah + segel merah kusam, pita ukur dahi, kaca
  pembesar, rahang alat ukur bercabang, gulungan rantai bahu (serangan
  +12% selama utuh). Telegraf = rahang ukur.
- Sheet explore 864x1344 (37 frame) + battle 1440x1600 (25 frame) +
  portrait tinta 288x360 + mask ID limb per frame + proyek Piskel,
  dimensi/pivot sama roster lain. Siluet hitam vs sipir/guard/boss +
  3 alternatif (tengah dipilih) + contact sheet: `qc/siluet-miniboss-v22*.png`,
  `qc/siluet-alternatif-v22.png`, `qc/contact-miniboss-v22-2x.png`,
  manifest `qc/manifest-v22.json`. Overlay garis/lingkaran palsu v21 di
  eksplorasi+battle dihapus. Nameplate boss/miniboss (nama + bar torso).
- Mask idle px: semua anggota >1000 px, tangan/kaki kanan di kiri layar,
  anchor ember/rahang terbaca ID benar (autotest).

## Audio adaptif (`tools/make_audio_v22.py`, audit `tools/audit_audio_v22.py`)
- Audit 23 file: tanpa static (flatness jendela aktif <0.30, HF>6kHz
  <5%), peak <0.85, DC ~0, seam loop ogg <0.02. Aset lama bersih;
  celahnya bukan static tapi tidak ada musik boss/adaptif/volume.
- Baru orisinal prosedural: `boss_loop.ogg` 16dtk (drone D minor +
  denyut drum terfilter + lonceng sumur; boss/miniboss/gema),
  `tension_loop.ogg` 8dtk lapisan detak (naik saat telegraf/HP<26/Sela
  kritis, turun di luar battle), `chain_rattle.wav`, `well_drip.wav`,
  `limb_break.wav` (anggota hancur). Noise selalu terfilter+beramplop.
- Pengaturan: MUSIK + SUARA 4 tingkat (BISU/PELAN/SEDANG/KERAS),
  tersimpan di meta, pratinjau suara saat diganti.

## Keseimbangan (`tools/sim_balance_v22.py`, 4000 battle/kasus)
Sim v21: sasar kepala (HP18/eva0.55) + tusukan Sela 7-11 membuat
boss/miniboss mati 2-3 giliran. Tuning v22: kepala HP24/eva0.45,
Sela 6-9, Penakar 1.25->1.45, Sipir Sumur 1.7->1.95, Boss 1.9->2.2.
Hasil: manusia vs penjaga 99% (7 giliran), Seq9+Sela vs Penakar ~100%
(3), Seq7+Sela vs Sipir Sumur 97% (4), Seq9 sendirian vs Sipir Sumur
64% (9), Seq6+Sela vs Boss 93% (4), manusia sendirian vs Sipir Sumur
32% (salah jalur memang mematikan). Ekonomi: lapar total cukup ~60 mnt,
lentera minyak +25->+40 (total ~21 mnt menyala dari 5 minyak).

## Bug hunt seed/koin/save (autotest)
- Koin: distribusi 20 seed x 200 lemparan dalam 68-132 menang;
  40x resolve loot acak kembali explore, item tidak negatif.
- Save fuzz 60x checkpoint rusak (tipe string/null/dict, nilai 999/-50,
  sequence 99, taken bukan array, kind asing): load tanpa crash, semua
  nilai ter-clamp, kind miniboss save lama (guard/sipir) termigrasi ke
  penakar/sipir_sumur, kind asing jadi guard. Checkpoint v22.

## Batas jujur
- Sim battle aproksimasi strategi kepala+JAGA telegraf; bukan playtest
  manusia/HP fisik. Frame miniboss prosedural per pose (bukan hand-drawn
  editor), sama seperti roster. Musik adaptif 2 lapisan (bukan stem
  per instrumen). Verdict rasa miniboss/boss + volume di HP = Klein.

## Bukti run
- `AUTOTEST PASS 681 cek`, frame explore rata-rata ~7,5 ms headless.
- Screenshot 1280x720 `qc/shot-v22-{miniboss,penakar,minibossexplore,settings}.png`
  audit tombol oob=0 overlap=0; settings juga diaudit 844x390 (oob/overlap 0,
  label MUSIK/SUARA terbaca). Dari screenshot: ikon volume menimpa teks ->
  diperbaiki label polos; ikon gear judul digeser.
- Export Web PCK 2.119.832 byte (v21 1.878.096; +sheet/portrait/mask/audio
  miniboss), strings PCK memuat sipir_sumur/penakar/boss_loop/tension_loop.
