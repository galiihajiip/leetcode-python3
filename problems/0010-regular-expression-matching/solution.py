class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        n = len(p)
        dp = [False] * (n + 1)
        dp[0] = True

        # Pola seperti a*b* juga cocok dengan teks kosong.
        for j in range(2, n + 1):
            if p[j - 1] == "*":
                dp[j] = dp[j - 2]

        for char in s:
            diagonal = dp[0]
            dp[0] = False
            for j in range(1, n + 1):
                above = dp[j]
                if p[j - 1] == "*":
                    dp[j] = dp[j - 2] or (above and p[j - 2] in (char, "."))
                else:
                    dp[j] = diagonal and p[j - 1] in (char, ".")
                diagonal = above

        return dp[n]
