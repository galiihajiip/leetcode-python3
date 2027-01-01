# 0001 · Two Sum

**Easy** · Hash map · [Soal di LeetCode](https://leetcode.com/problems/two-sum/) · [Kode Python](solution.py)

Cari dua indeks berbeda yang nilainya berjumlah target. Tepat satu pasangan memenuhi syarat.

```text
Input   [3, 3], target = 6
Output  [0, 1]
```

## Catatan belajar

Aku mencari komplemen sebelum menyimpan indeks saat ini. Dengan begitu, angka 3 kedua bisa berpasangan dengan angka 3 pertama tanpa memakai satu indeks dua kali.

**Waktu** `O(n)` rata-rata · **Ruang tambahan** `O(n)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
