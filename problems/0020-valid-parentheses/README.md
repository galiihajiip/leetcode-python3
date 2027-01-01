# 0020 · Valid Parentheses

**Easy** · Stack · [Soal di LeetCode](https://leetcode.com/problems/valid-parentheses/) · [Kode Python](solution.py)

Periksa apakah semua kurung memiliki pasangan yang sesuai dalam urutan yang benar.

```text
Input   "([)]"
Output  False
```

## Catatan belajar

Jumlah tiap jenis kurung bisa seimbang meski urutannya salah. Saat menemukan ), aku harus mencocokkannya dengan pembuka terakhir, yaitu [ pada contoh ini.

**Waktu** `O(n)` · **Ruang tambahan** `O(n)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
