# 0006 · Zigzag Conversion

**Medium** · Simulasi · [Soal di LeetCode](https://leetcode.com/problems/zigzag-conversion/) · [Kode Python](solution.py)

Tulis karakter turun dan naik secara zigzag, lalu baca tiap baris dari atas ke bawah.

```text
Input   "PAYPALISHIRING", numRows = 3
Output  "PAHNAPLSIIGYIR"
```

## Catatan belajar

Aku cukup menyimpan karakter per baris dan membalik arah di kedua ujung. Untuk satu baris, perubahan arah justru akan membuat indeks keluar batas.

**Waktu** `O(n)` · **Ruang tambahan** `O(n)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
