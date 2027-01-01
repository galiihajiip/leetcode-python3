class Solution:
    def longestPalindrome(self, s: str) -> str:
        t = "^#" + "#".join(s) + "#$"
        n = len(t)
        radius = [0] * n
        center = right = 0
        max_len = start = 0

        for i in range(1, n - 1):
            if i < right:
                mirror = 2 * center - i
                radius[i] = min(right - i, radius[mirror])

            while t[i + radius[i] + 1] == t[i - radius[i] - 1]:
                radius[i] += 1

            if i + radius[i] > right:
                center = i
                right = i + radius[i]

            if radius[i] > max_len:
                max_len = radius[i]
                start = (i - max_len) // 2

        return s[start:start + max_len]
