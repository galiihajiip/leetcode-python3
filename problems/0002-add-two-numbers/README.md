# 0002 · Add Two Numbers

**Medium** · Linked list · [Soal di LeetCode](https://leetcode.com/problems/add-two-numbers/) · [Kode Python](solution.py)

Jumlahkan dua angka yang disimpan sebagai linked list, mulai dari digit satuan. Kembalikan hasil dalam urutan yang sama.

```text
Input   [9, 9] + [1]
Output  [0, 0, 1]
```

## Catatan belajar

Saat kedua daftar habis, carry masih bisa bernilai 1. Aku memasukkannya ke kondisi loop agar digit terakhir tetap dibuat.

**Waktu** `O(max(m, n))` · **Ruang tambahan** `O(1)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
