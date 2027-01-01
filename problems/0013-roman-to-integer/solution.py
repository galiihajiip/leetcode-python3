class Solution:
    def romanToInt(self, s: str) -> int:
        roman = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        result = 0
        for i, char in enumerate(s):
            if i + 1 < len(s) and roman[char] < roman[s[i + 1]]:
                result -= roman[char]
            else:
                result += roman[char]
        return result
