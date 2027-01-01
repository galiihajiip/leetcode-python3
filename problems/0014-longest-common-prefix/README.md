# 0014 · Longest Common Prefix

**Easy** · Vertical scanning · [Soal di LeetCode](https://leetcode.com/problems/longest-common-prefix/) · [Kode Python](solution.py)

Cari awalan terpanjang yang sama di semua kata.

```text
Input   ["flower", "flow", "flight"]
Output  "fl"
```

## Catatan belajar

Aku memakai kata terpendek sebagai batas. Ketika satu kata kosong, tidak ada kolom yang perlu dicek. Di sini n adalah jumlah kata dan m panjang kata terpendek.

**Waktu** `O(n × (m + 1))` · **Ruang tambahan** `O(1)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
