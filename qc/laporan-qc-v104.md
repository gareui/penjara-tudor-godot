# QC v104 — penutup siklus 63-71 (balance+bug+performa+HP)

## Perubahan
- Fuzz final choices jangkar/papan/bisik/timbang/cuci tipe salah gugur, dokumen diklamp 20.
- Jangkar Nama + Nama Berdua tidak terbuka dari fuzz; audit Buku 26 pencapaian; memo terbatas.
- Save/api/Seq.7/party/potion/eksplorasi/audio tidak diubah kontraknya; checkpoint v104, save lama termigrasi.

## Tes
- Autotest PASS 1986 cek, frame explore headless ~18ms.
- Screenshot HP 844x390 qc/v104-after/ (explore104 jangkar berdua, menu104 Buku, title v104), oob/overlap 0.
- Export Web, docs diperbarui, push + tag v104.

## Batas jujur
- Sembilan versi siklus 63-71 belum playtest HP fisik Klein; verdict mata/tangan Klein tetap penentu rasa Jangkar Nama.
