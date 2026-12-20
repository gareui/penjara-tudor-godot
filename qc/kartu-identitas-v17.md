# Kartu identitas roster sisa v17 (tools/draw_v17.py)

Angka = faktor rangka di `v16.BODY` yang diperluas `draw_v17.py`. Tiap tokoh
beda minimal tiga unsur tubuh (bahu, pinggang/kelim, kepala, bungkuk, tumpuan,
lengan) dari tetangganya — bukan aksesori/warna saja.

## sela — mungil waspada
- massa: bahu 0.68, pinggang 0.62, kelim 1.02, kaki 38, torso 30, lengan 0.68
- postur: tumpuan rapat 0.62, bahu kanan turun 2.2 (rantai), hunch 1.2
- penanda: tudung + rambut panjang, bros bulan sabit, rantai

## prisoner — tahanan bungkuk lapar
- massa: bahu 1.04, pinggang 0.82, kelim 0.78, kaki pendek 33, torso 29
- postur: hunch 4.2 (kepala jauh maju), leher tenggelam 2.0, tumpuan lebar 1.18
- penanda: rambut liar, janggut panjang, tambalan, borgol

## cultist — pemuja kurus jangkung
- massa: bahu 0.76, pinggang 0.58, kelim jubah 1.12, kaki 41, torso 38
- postur: kepala sempit-tinggi 0.82/1.14 menunduk hunch 2.6, tumpuan 0.70
- penanda: tudung merah, lambang matahari, lentera lilin (bukan api jurus)

## boss — Kepala Penjara, massa terbesar
- massa: bahu 1.46, pinggang 1.02, kelim 1.24, kaki 35, torso 37, lengan 1.48
- postur: leher tenggelam 1.6 di topeng tulang, perut 2.4, tumpuan 1.30
- penanda: topeng tulang retak darah, mahkota duri, medali, jubah

## wraith — Gema Alista, sayap kabut
- massa: bahu sayap 1.22, pinggang hilang 0.55, kelim melayang 1.34, torso 40
- postur: kepala kecil-tinggi 0.80/1.18, hunch 3.0, lengan 1.22
- penanda: tudung hampa mata amber, sayap, panji punggung

## sela_wraith — Sela yang runtuh
- massa: bahu 0.60, pinggang 0.50, kelim melayang 1.18, kaki 32, torso 36
- postur: hunch 3.2, bahu kanan jatuh 2.8, lengan kurus 0.60
- penanda: kerudung wajah, rantai menyeret

## dog — anjing penjara kurus kering
- massa horizontal rendah: dada dalam, perut cekung, rusuk menonjol
- kaki panjang kurus bersendi, kepala rendah menjulur, rahang bergigi
- penanda: ekor sengat tulang beracun, kalung rantai, telinga robek tegak

Tes hitam: `qc/siluet-roster-v17.png` (1x 48px, depan/samping/belakang tanpa
senjata, 10 tokoh) + `siluet-roster-v17-besar.png`. Tiga alternatif per tokoh
sisa: `qc/siluet-alternatif-v17.png` (kotak merah = dipilih). Contact sheet:
`qc/contact-roster-v17.png` (+2x). Portrait tinta 192x224 semua tokoh:
`qc/portrait-tinta-roster.png`. Tinjauan mandiri, bukan uji buta manusia —
verdict Klein di HP adalah QC akhir.
