# LeetCode · Python 3

Jurnal belajar [@galiihajiip](https://leetcode.com/galiihajiip/). Aku mencatat cara mengenali pola soal, alasan memilih algoritma, dan kasus yang mudah terlewat saat menulis kode.

[Catatan harian](#catatan-harian) · [Indeks soal](#indeks-soal) · [Uji lokal](#uji-lokal) · [Template](TEMPLATE.md)

## Catatan harian

### 1 Januari 2027 · Soal 01–10

**2 Easy · 6 Medium · 2 Hard**

Dua soal yang paling menarik untuk dibandingkan adalah **#5 dan #9**. Keduanya tentang palindrome, tetapi yang dicari berbeda. Di #5 aku perlu mencari pusat terbaik di sepanjang teks. Di #9 posisi tengah sudah tersirat dari jumlah digit, jadi cukup membalik setengah angka.

- **#1 dan #3** — Sama-sama menyimpan indeks dalam dictionary. Di Two Sum, indeks lama bisa langsung dipakai. Di Sliding Window, indeks itu harus masih berada di dalam jendela.
- **#4 dan #6** — Aku bisa mencari median tanpa menyatukan dua array, dan membaca zigzag tanpa membuat matriks penuh.
- **#2, #7 dan #8** — Satu digit bisa mengubah hasil akhir. Aku perlu memeriksa sisa penjumlahan dan batas integer sebelum melanjutkan.
- **#10** — Saat memakai satu baris DP, urutan pembaruan penting. Nilai diagonal harus disimpan sebelum tertimpa.

**Untuk diulang** — Telusuri pola `c*a*b` pada teks `aab` di kertas dan tandai kapan `*` berarti nol kemunculan.

## Indeks soal

Klik judul untuk melihat konteks, contoh, dan catatan. Kolom terakhir langsung membuka solusi.

| No. | Soal | Level | Teknik | Kode |
| ---: | --- | --- | --- | --- |
| 0001 | [Two Sum](problems/0001-two-sum/) | Easy | Hash map | [Python](problems/0001-two-sum/solution.py) |
| 0002 | [Add Two Numbers](problems/0002-add-two-numbers/) | Medium | Linked list | [Python](problems/0002-add-two-numbers/solution.py) |
| 0003 | [Longest Substring Without Repeating Characters](problems/0003-longest-substring-without-repeating-characters/) | Medium | Sliding window | [Python](problems/0003-longest-substring-without-repeating-characters/solution.py) |
| 0004 | [Median of Two Sorted Arrays](problems/0004-median-of-two-sorted-arrays/) | Hard | Binary search | [Python](problems/0004-median-of-two-sorted-arrays/solution.py) |
| 0005 | [Longest Palindromic Substring](problems/0005-longest-palindromic-substring/) | Medium | Manacher | [Python](problems/0005-longest-palindromic-substring/solution.py) |
| 0006 | [Zigzag Conversion](problems/0006-zigzag-conversion/) | Medium | Simulasi | [Python](problems/0006-zigzag-conversion/solution.py) |
| 0007 | [Reverse Integer](problems/0007-reverse-integer/) | Medium | Aritmetika digit | [Python](problems/0007-reverse-integer/solution.py) |
| 0008 | [String to Integer (atoi)](problems/0008-string-to-integer-atoi/) | Medium | Parsing | [Python](problems/0008-string-to-integer-atoi/solution.py) |
| 0009 | [Palindrome Number](problems/0009-palindrome-number/) | Easy | Aritmetika digit | [Python](problems/0009-palindrome-number/solution.py) |
| 0010 | [Regular Expression Matching](problems/0010-regular-expression-matching/) | Hard | Dynamic programming | [Python](problems/0010-regular-expression-matching/solution.py) |

## Uji lokal

Gunakan Python 3.10 atau lebih baru dari direktori utama repo. Semua pengujian memakai pustaka standar.

```bash
python3 -m unittest discover -s tests -v
```

## Menambah entri

1. Buat folder `problems/NNNN-slug/` dan simpan kode di `solution.py`.
2. Salin [template](TEMPLATE.md) ke `README.md` dalam folder soal. Tambahkan contoh dan satu kasus yang perlu diingat.
3. Perbarui indeks, tulis refleksi terbaru di atas catatan sebelumnya, lalu tambahkan dan jalankan tes.
