# 0005 · Longest Palindromic Substring

**Medium** · Manacher · [Soal di LeetCode](https://leetcode.com/problems/longest-palindromic-substring/) · [Kode Python](solution.py)

Kembalikan satu substring terpanjang yang sama jika dibaca dari kedua arah.

```text
Input   "cbbd"
Output  "bb"
```

## Catatan belajar

Pemisah # memberi pusat pada palindrome genap. Untuk posisi di dalam batas kanan, aku memakai radius titik cermin hanya sampai batas itu, lalu memeriksa karakter berikutnya.

**Waktu** `O(n)` · **Ruang tambahan** `O(n)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
