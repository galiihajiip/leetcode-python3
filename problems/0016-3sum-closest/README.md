# 0016 · 3Sum Closest

**Medium** · Sorting + two pointers · [Soal di LeetCode](https://leetcode.com/problems/3sum-closest/) · [Kode Python](solution.py)

Cari jumlah tiga angka dari indeks berbeda yang paling dekat dengan target.

```text
Input   [-1,2,1,-4], target = 1
Output  2
```

## Catatan belajar

Aku menyimpan jumlah terbaik dan membandingkan selisih absolutnya. Jika jumlah sudah tepat, selisih nol tidak bisa diperbaiki lagi. Python bisa memakai ruang tambahan linear saat mengurutkan array.

**Waktu** `O(n²)` · **Ruang tambahan** `O(n)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
