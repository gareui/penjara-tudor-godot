# Riset v27 — FnH/LOTM untuk bug hunt acak (siklus 13)

Sumber dicek 21 Des 2026: GameFAQs Fear & Hunger Absolute Basics,
Wikipedia Fear & Hunger, LOTM wiki Red Priest Pathway/Advancement+Abilities,
Acting Method. Hanya prinsip mekanik, semua aset/nama tetap orisinal Tudor.

## Fear & Hunger — yang relevan diuji acak
- Guard mencegah serangan koin memotong anggota dan mengurangi damage:
  di Tudor = JAGA saat telegraf; matriks acak mencampur JAGA vs memotong
  anggota pemicu, dua-duanya harus membatalkan serangan nasib.
- Menghancurkan anggota penyerang menghilangkan serangannya; musuh tidak
  wajib dibunuh (tidak ada EXP) — Tudor sudah: telegraf batal bila anggota
  pemicu hancur, kabur selalu opsi.
- Hunger melemahkan party dan mind terkuras; tiap anggota party punya
  hunger/mind sendiri — Tudor sudah: Sela lapar/pikiran sendiri.
- Loot acak antar-save, sebagian drop terjamin; mati = kehilangan progres,
  pengetahuan pemain yang bertahan — Tudor: permadeath + meta pengetahuan.
  Konsekuensi uji: seed berbeda tidak boleh softlock/crash, dan kalah itu
  sah di HANGUS/NG tinggi — invarian yang diuji adalah terminasi + state
  waras, bukan wajib menang.

## LOTM Red Priest — koreksi yang dijaga
- Hunter Seq.9: amati/kenali/pakai lingkungan, bedakan yang bisa dimakan,
  jebakan+pelacakan; TANPA api. Acting: semua orang punya dua identitas,
  mangsa dan pemburu.
- Provoker Seq.8: provokasi sederhana hampir tidak mencerna potion;
  harus tepat sasaran (kenal target/rumor) dan berani memprovokasi yang
  lebih kuat. Tudor: acting anti-grind pengulangan sudah sejalan.
- Pyromaniac Seq.7: api bukan sekadar membakar — deterensi, intimidasi,
  sinyal, dikombinasikan dengan jebakan. Api tetap terkunci sebelum Seq.7.
- Conspirer Seq.6: acting method tidak ada data resmi; Tudor tidak
  mengarang ritual Seq.5 (berhenti jujur di Seq.6).

## Keputusan v27 (tanpa sistem baru)
Tidak menambah sistem. Siklus ini: matriks playthrough acak
seed x kesulitan (SANTAI/TUDOR/HANGUS) x Run Baru+ (0/1/3/5) dengan koin
jujur (tidak dimenangkan deterministik), pilihan anggota acak, perintah
Sela acak, checkpoint round-trip tiap run yang hidup; perbaiki bug yang
ketemu; poles teks paling lemah dari screenshot final v26.
