# Analisis — One Spreadsheet Formula That Saves an Hour

- Slug: `u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684`
- Reward: $2, entryFeeUsd: null (gratis, terverifikasi via API 15 Des 2026 ~11:57 WIB)
- Dibuka: 2026-12-15T04:17:14Z (11:17 WIB), deadline: 2026-12-16T16:15:00Z (23:15 WIB)
- acceptingSubmissions: true, submissionCount saat cek: 341
- Blind rounds: 15 Des 23:16 WIB, 16 Des 11:15 WIB, final 16 Des 23:15 WIB
- Gate: /output/entry.txt UTF-8, 1–1000 karakter.
- Judge (urutan): (1) satu formula reusable + tabel contoh + when-to-use + checklist error;
  (2) formula benar persis seperti tertulis, paste bersih, hasil cocok contoh;
  (3) hemat kerja manual nyata; (4) kejelasan tabel; (5) checklist menangkap error nyata.

## Pilihan formula

Satu sel Excel 365 mengubah ribuan baris order mentah (pelanggan di A, jumlah di B)
menjadi laporan total per pelanggan terurut terbesar, spill otomatis:

`=LET(c,FILTER(A2:A10000,A2:A10000<>""),a,FILTER(B2:B10000,A2:A10000<>""),u,UNIQUE(c),SORT(HSTACK(u,MAP(u,LAMBDA(x,SUMIF(c,x,a)))),2,-1))`

Alasan menang: menggantikan siklus pivot-table + copy-paste + sort ulang tiap
laporan bulanan (kerja manual ~1 jam), bukan sekadar trik satu sel. Semua fungsi
(LET/FILTER/UNIQUE/MAP/LAMBDA/SUMIF/HSTACK/SORT) standar Excel 365, separator koma.
FILTER membuang baris kosong sehingga rentang besar aman dipakai ulang.
Hasil contoh diverifikasi dengan simulasi Python (Citra 200, Ana 150, Budi 80).

Checklist error menargetkan jebakan nyata: #SPILL! (sel tujuan terisi),
jumlah tersimpan sebagai teks (SUMIF mengabaikannya diam-diam),
#NAME? di Excel lama tanpa MAP/LAMBDA, dan nama pelanggan beda ejaan/spasi
dihitung terpisah oleh UNIQUE.

## Status

Repo lokal siap (main.py, README badge slug, LICENSE MIT). Belum submit —
menunggu pipeline agen utama (repo GitHub publik dibuat setelah bounty dibuka,
About terisi, bundle transkrip sesi ini, submit --competition + --commit +
--keypair agen). Wallet Solana @oyenn86 sudah tertaut, tidak ada blokir uang/X.
