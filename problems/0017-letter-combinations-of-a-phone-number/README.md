# 0017 · Letter Combinations of a Phone Number

**Medium** · Backtracking · [Soal di LeetCode](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) · [Kode Python](solution.py)

Bentuk semua kombinasi dengan memilih satu huruf per digit pada keypad 2–9.

```text
Input   "23"
Output  ["ad","ae","af","bd","be","bf","cd","ce","cf"]
```

## Catatan belajar

Aku menyimpan hasil hanya saat semua digit terpakai. Digit 7 dan 9 punya empat pilihan. String di sepanjang satu jalur rekursi panjangnya 1 sampai n sehingga total ruang sementara bisa kuadratik.

**Waktu** `O(n × 4ⁿ)` · **Ruang tambahan** `O(n²)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
