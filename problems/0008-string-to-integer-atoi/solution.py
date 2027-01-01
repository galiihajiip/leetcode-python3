class Solution:
    def myAtoi(self, s: str) -> int:
        i, n = 0, len(s)
        sign = 1
        result = 0
        while i < n and s[i] == " ":
            i += 1

        if i < n and s[i] in "+-":
            if s[i] == "-":
                sign = -1
            i += 1

        while i < n and "0" <= s[i] <= "9":
            digit = ord(s[i]) - ord("0")
            if result > 214748364 or (result == 214748364 and digit > 7):
                return 2147483647 if sign == 1 else -2147483648
            result = result * 10 + digit
            i += 1

        return sign * result
