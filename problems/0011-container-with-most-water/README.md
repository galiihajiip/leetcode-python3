# 0011 · Container With Most Water

**Medium** · Two pointers · [Soal di LeetCode](https://leetcode.com/problems/container-with-most-water/) · [Kode Python](solution.py)

Cari luas air terbesar yang bisa ditampung dua garis vertikal.

```text
Input   [1,8,6,2,5,4,8,3,7]
Output  49
```

## Catatan belajar

Di indeks 1 dan 8, lebar 7 dikali tinggi 7 menghasilkan 49. Kalau aku mempertahankan sisi pendek dan menggeser sisi tinggi, lebarnya menyusut sementara batas tinggi tetap atau turun.

**Waktu** `O(n)` · **Ruang tambahan** `O(1)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
