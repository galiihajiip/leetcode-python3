# 0015 · 3Sum

**Medium** · Sorting + two pointers · [Soal di LeetCode](https://leetcode.com/problems/3sum/) · [Kode Python](solution.py)

Temukan semua triplet nilai unik yang jumlahnya nol dari tiga indeks berbeda.

```text
Input   [-1,0,1,2,-1,-4]
Output  [[-1,-1,2],[-1,0,1]]
```

## Catatan belajar

Aku melewati angka yang sama saat memilih angka pertama. Dua angka −1 tetap boleh dipakai dalam satu triplet selama indeksnya berbeda. Python bisa memakai ruang tambahan linear saat mengurutkan array.

**Waktu** `O(n²)` · **Ruang tambahan** `O(n)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
