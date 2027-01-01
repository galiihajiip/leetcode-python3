# 0008 · String to Integer (atoi)

**Medium** · Parsing · [Soal di LeetCode](https://leetcode.com/problems/string-to-integer-atoi/) · [Kode Python](solution.py)

Lewati spasi awal, baca satu tanda opsional dan deretan digit pertama. Batasi hasil ke rentang signed 32-bit tanpa fungsi konversi angka.

```text
Input   "  -042xyz"
Output  -42
```

## Catatan belajar

Aku berhenti tepat di karakter non-digit pertama. Batas negatif punya satu nilai ekstra, jadi saat mencapai ambang aku mengembalikan batas sesuai tanda.

**Waktu** `O(n)` · **Ruang tambahan** `O(1)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
