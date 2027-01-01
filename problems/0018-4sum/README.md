# 0018 · 4Sum

**Medium** · Sorting + two pointers · [Soal di LeetCode](https://leetcode.com/problems/4sum/) · [Kode Python](solution.py)

Cari semua kuartet nilai unik dari empat indeks berbeda yang jumlahnya sama dengan target.

```text
Input   [1,0,-1,0,-2,2], target = 0
Output  [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
```

## Catatan belajar

Setelah menetapkan dua angka, aku mencari pasangan sisanya seperti di 3Sum. Syarat j > i + 1 membuat nilai kedua boleh sama dengan nilai pertama. Python bisa memakai ruang tambahan linear saat mengurutkan array.

**Waktu** `O(n³)` · **Ruang tambahan** `O(n)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
