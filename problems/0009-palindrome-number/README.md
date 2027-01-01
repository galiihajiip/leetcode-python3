# 0009 · Palindrome Number

**Easy** · Aritmetika digit · [Soal di LeetCode](https://leetcode.com/problems/palindrome-number/) · [Kode Python](solution.py)

Tentukan apakah bilangan sama jika dibaca dari kedua arah tanpa mengubahnya menjadi string.

```text
Input   12321
Output  True
```

## Catatan belajar

Aku membalik separuh digit. Pada 12321, dua bagian akhirnya 12 dan 123. Membuang digit tengah dari 123 membuat keduanya bisa dibandingkan. Huruf d menyatakan jumlah digit.

**Waktu** `O(d)` · **Ruang tambahan** `O(1)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
