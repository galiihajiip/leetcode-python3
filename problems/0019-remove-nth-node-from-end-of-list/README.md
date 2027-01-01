# 0019 · Remove Nth Node From End of List

**Medium** · Two pointers + dummy node · [Soal di LeetCode](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) · [Kode Python](solution.py)

Hapus simpul ke-n dari belakang dan kembalikan kepala linked list.

```text
Input   [1,2,3,4,5], n = 2
Output  [1,2,3,5]
```

## Catatan belajar

Aku memajukan fast sebanyak n + 1 langkah dari dummy. Saat fast mencapai None, slow berada tepat sebelum simpul yang dihapus. Jika kepala dihapus, slow masih di dummy. L adalah panjang list.

**Waktu** `O(L)` · **Ruang tambahan** `O(1)` di luar hasil.

[← Kembali ke jurnal](../../README.md)
