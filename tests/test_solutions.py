from pathlib import Path
from runpy import run_path
from unittest import TestCase

PROBLEMS = Path(__file__).resolve().parents[1] / "problems"


def load(number):
    path, = PROBLEMS.glob(f"{number:04d}-*/solution.py")
    return run_path(str(path))


def solution(number):
    return load(number)["Solution"]()


class TestSolutions(TestCase):
    def test_two_sum(self):
        solve = solution(1).twoSum
        self.assertCountEqual(solve([2, 7, 11, 15], 9), [0, 1])
        self.assertCountEqual(solve([3, 3], 6), [0, 1])
        self.assertCountEqual(solve([3, 2, 4], 6), [1, 2])

    def test_add_two_numbers(self):
        module = load(2)
        solve = module["Solution"]().addTwoNumbers

        def linked(digits):
            head = None
            for digit in reversed(digits):
                head = module["ListNode"](digit, head)
            return head

        for a, b, expected in [
            ([2, 4, 3], [5, 6, 4], [7, 0, 8]),
            ([0], [0], [0]),
            ([9, 9], [1], [0, 0, 1]),
            ([9] * 7, [9] * 4, [8, 9, 9, 9, 0, 0, 0, 1]),
        ]:
            node = solve(linked(a), linked(b))
            for digit in expected:
                self.assertEqual(node.val, digit)
                node = node.next
            self.assertIsNone(node)

    def test_window(self):
        solve = solution(3).lengthOfLongestSubstring
        for s, length in [("", 0), ("abba", 2), ("abcabcbb", 3), ("bbbbb", 1), ("pwwkew", 3)]:
            self.assertEqual(solve(s), length)

    def test_median(self):
        solve = solution(4).findMedianSortedArrays
        self.assertEqual(solve([1, 3], [2]), 2)
        self.assertEqual(solve([1, 2], [3, 4]), 2.5)
        self.assertEqual(solve([], [-2, -2]), -2)

    def test_longest_palindrome(self):
        solve = solution(5).longestPalindrome
        self.assertIn(solve("babad"), ("bab", "aba"))
        self.assertEqual(solve("cbbd"), "bb")
        self.assertEqual(solve("a" * 1000), "a" * 1000)

    def test_zigzag(self):
        solve = solution(6).convert
        self.assertEqual(solve("PAYPALISHIRING", 3), "PAHNAPLSIIGYIR")
        self.assertEqual(solve("PAYPALISHIRING", 4), "PINALSIGYAHRPI")
        self.assertEqual(solve("A", 1), "A")

    def test_reverse(self):
        solve = solution(7).reverse
        for x, expected in [(123, 321), (-123, -321), (120, 21), (-120, -21),
                            (-2147483648, 0), (1534236469, 0), (0, 0)]:
            self.assertEqual(solve(x), expected)

    def test_atoi(self):
        solve = solution(8).myAtoi
        for s, expected in [("42", 42), ("   -042", -42), ("1337c0d3", 1337),
                            ("0-1", 0), ("words and 987", 0), ("", 0), ("+", 0),
                            ("-2147483649", -2147483648), ("9" * 200, 2147483647)]:
            self.assertEqual(solve(s), expected)

    def test_palindrome_number(self):
        solve = solution(9).isPalindrome
        for x in [121, -121, 10, 0, 1221, 12321]:
            self.assertEqual(solve(x), str(x) == str(x)[::-1])

    def test_regex(self):
        solve = solution(10).isMatch
        self.assertFalse(solve("aa", "a"))
        self.assertTrue(solve("aa", "a*"))
        self.assertTrue(solve("ab", ".*"))
        self.assertTrue(solve("aab", "c*a*b"))
        self.assertFalse(solve("mississippi", "mis*is*p*."))

    def test_container(self):
        solve = solution(11).maxArea
        self.assertEqual(solve([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)
        self.assertEqual(solve([1, 1]), 1)
        self.assertEqual(solve([0, 9, 0]), 0)

    def test_integer_to_roman(self):
        solve = solution(12).intToRoman
        self.assertEqual(solve(1994), "MCMXCIV")
        self.assertEqual(solve(3999), "MMMCMXCIX")
        self.assertEqual(solve(1), "I")

    def test_roman_to_integer(self):
        read = solution(13).romanToInt
        write = solution(12).intToRoman
        self.assertEqual(read("XLIX"), 49)
        for value in range(1, 4000):
            self.assertEqual(read(write(value)), value)

    def test_prefix(self):
        solve = solution(14).longestCommonPrefix
        self.assertEqual(solve(["flower", "flow", "flight"]), "fl")
        self.assertEqual(solve(["dog", "racecar", "car"]), "")
        self.assertEqual(solve(["abc", ""]), "")
        self.assertEqual(solve(["abc"]), "abc")

    def test_three_sum(self):
        solve = solution(15).threeSum
        self.assertCountEqual(solve([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]])
        self.assertEqual(solve([0] * 5), [[0, 0, 0]])
        self.assertEqual(solve([1, 2, 3]), [])

    def test_closest(self):
        solve = solution(16).threeSumClosest
        self.assertEqual(solve([-1, 2, 1, -4], 1), 2)
        self.assertEqual(solve([0, 0, 0], 1), 0)
        self.assertEqual(solve([-4, 1, 2, 3], 0), 0)

    def test_keypad(self):
        solve = solution(17).letterCombinations
        self.assertEqual(solve(""), [])
        self.assertCountEqual(solve("23"), "ad ae af bd be bf cd ce cf".split())
        self.assertEqual(len(set(solve("79"))), 16)

    def test_four_sum(self):
        solve = solution(18).fourSum
        expected = [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
        self.assertCountEqual(solve([1, 0, -1, 0, -2, 2], 0), expected)
        self.assertEqual(solve([2] * 5, 8), [[2] * 4])
        self.assertEqual(solve([1, 2, 3], 6), [])

    def test_remove_node(self):
        module = load(19)
        solve = module["Solution"]().removeNthFromEnd
        for size in range(1, 6):
            for n in range(1, size + 1):
                values = list(range(1, size + 1))
                head = None
                for value in reversed(values):
                    head = module["ListNode"](value, head)
                head = solve(head, n)
                del values[-n]
                for value in values:
                    self.assertEqual(head.val, value)
                    head = head.next
                self.assertIsNone(head)

    def test_parentheses(self):
        solve = solution(20).isValid
        for valid in ("()", "()[]{}", "([])"):
            self.assertTrue(solve(valid))
        for invalid in ("(]", "([)]", "]", "(("):
            self.assertFalse(solve(invalid))
