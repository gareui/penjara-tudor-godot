# QC v111 — lighting gradien + party battle + bust menu + fondasi pathway (siklus 78)

Audit v110 (screenshot kanal/boss + menu v107):
- Cincin kuantisasi lentera MASIH terlihat jelas di kanal110: 28 draw_arc
  alpha-nya menumpuk bertepi tangga + faset 40 segmen. Ini melanggar
  arahan Klein lentera tidak membuat pusing.
- Party battle hero/Sela kecil (0.34vp) dibanding foe 0.57vp.
- Bust party menu kecil (76px), tanpa bingkai/plat nama terbaca.

Perubahan v111:
- `_radial_grad111`: gradien radial satu triangle-array, warna vertex
  diinterpolasi GPU. Darkness memakai falloff smoothstep yang sama persis
  (inti 0 sampai t=0.4, tepi 0.985), radius stabil 27% penuh / 13% padam,
  tanpa flicker. Kabut tepi, kolam obor, kehangatan inti, kolam kaki
  hero/Sela, bayangan kontak aktor + battle semua bergradasi tanpa tepi
  keras. Gradien kecil 40 segmen/4 cincin agar ringan.
- Party battle hero 0.34→0.40vp, Sela ikut (0.92×), kepala tetap bebas
  banner/telegraf (cek screenshot boss111).
- Bust party menu diperbesar (loadout/rakit 84, skill HP 84, profil 84)
  + bingkai amber, berlian atas, plat nama. Loadout/Skill/Rakit tetap
  terpisah; skill belum didapat tetap kosong polos.
- Fondasi pathway (arahan Klein skala besar): registry PATHWAYS111 —
  Red Priest playable; Reader (Reader→Student of Ratiocination→Detective)
  dan Seer (Seer→Clown→Magician) terdaftar identitas/ritual/digestion/
  arah ending, api_seq 0 (api hanya Pyromaniac Seq.7). Prop jejak jalur
  di Kanal Bawah: koin berdiri + buku basah, sekali catat
  choices jalur_lain=jejak, pikiran +4 madness +3, tease tanpa istilah
  Beyonder. Belum bisa dipilih agar tidak setengah jadi.
  Rencana: research/riset-v111-pathway-fondasi.md (v112 Reader playable,
  v113 Seer playable).

Autotest: 2209 PASS (falloff monoton mulus tanpa lompatan >0.09, radius
27%/13%, registry canon api, jejak sekali catat + migrasi checkpoint
v110, menu terpisah). Frame explore headless ~21 ms.
Screenshot 844x390 audit oob=0 overlap=0: kanal111, loadout111,
skill111, rakit111, boss111 di qc/v111-after/.

Batas jujur: Reader/Seer belum playable (fondasi+jejak saja); sprite
programatik per pose, bukan hand-painted; belum playtest HP fisik Klein
(mata/telinga/HP Klein QC akhir, terutama rasa lentera baru).
