# 0007 · Reverse Integer

**Medium** · Aritmetika digit · [Soal di LeetCode](https://leetcode.com/problems/reverse-integer/) · [Kode Python](solution.py)

Balik urutan digit sambil menjaga tanda. Kembalikan 0 bila hasil keluar dari rentang signed 32-bit, tanpa memakai integer 64-bit.

```text
Input   -120
Output  -21
```

## Catatan belajar

Aku mengecek batas sebelum mengalikan hasil dengan 10. Input minimum langsung menghasilkan 0 karena hasil pembalikannya terlalu besar. Huruf d menyatakan jumlah digit.

**Waktu** `O(d)` · **Ruang tambahan** `O(1)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
