# 0010 · Regular Expression Matching

**Hard** · Dynamic programming · [Soal di LeetCode](https://leetcode.com/problems/regular-expression-matching/) · [Kode Python](solution.py)

Cocokkan seluruh teks dengan pola. Titik mewakili satu karakter dan bintang mengulang elemen sebelumnya nol kali atau lebih.

```text
Input   s = "aab", p = "c*a*b"
Output  True
```

## Catatan belajar

Untuk c* aku bisa melewati dua simbol pola. Untuk a* aku bisa memakai satu a lagi tanpa memajukan pola. Saat memperbarui satu baris DP, aku menyimpan nilai diagonal sebelum tertimpa. Di sini m panjang teks dan n panjang pola.

**Waktu** `O(m × n)` · **Ruang tambahan** `O(n)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
