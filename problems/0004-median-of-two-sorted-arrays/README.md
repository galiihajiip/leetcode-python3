# 0004 · Median of Two Sorted Arrays

**Hard** · Binary search · [Soal di LeetCode](https://leetcode.com/problems/median-of-two-sorted-arrays/) · [Kode Python](solution.py)

Cari median dua array terurut dalam waktu logaritmik. Salah satunya boleh kosong.

```text
Input   [1, 2], [3, 4]
Output  2.5
```

## Catatan belajar

Aku mencari titik potong di array yang lebih pendek. Jika sisi kiri memuat separuh elemen (dibulatkan ke atas) dan nilai terbesarnya tidak melebihi nilai terkecil di kanan, median ada di batas itu.

**Waktu** `O(log(min(m, n) + 2))` · **Ruang tambahan** `O(1)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
