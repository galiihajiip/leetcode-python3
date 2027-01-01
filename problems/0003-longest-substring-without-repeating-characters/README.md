# 0003 · Longest Substring Without Repeating Characters

**Medium** · Sliding window · [Soal di LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) · [Kode Python](solution.py)

Cari panjang potongan teks berurutan terpanjang tanpa karakter berulang.

```text
Input   "abba"
Output  2
```

## Catatan belajar

Saat menemukan a terakhir, posisi a pertama sudah di luar jendela. Batas kiri hanya boleh maju. Di sini k adalah jumlah karakter dalam alfabet.

**Waktu** `O(n)` rata-rata · **Ruang tambahan** `O(min(n, k))` di luar hasil.

[← Kembali ke jurnal](../../README.md)
