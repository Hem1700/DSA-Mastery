"""
Problem: Permutation in String
Difficulty: Medium
Pattern: Fixed-size sliding window + char count comparison
LeetCode: https://leetcode.com/problems/permutation-in-string/

Given s1 and s2, return True if s2 CONTAINS any permutation of s1.
Equivalently: does s2 contain a substring whose character counts match s1 exactly?

Example:
    s1 = "ab", s2 = "eidbaooo"  -> True   ("ba" is a permutation of "ab")
    s1 = "ab", s2 = "eidboaoo"  -> False

Constraints:
    - 1 <= len(s1), len(s2) <= 10^4
    - Lowercase English letters.

Hints:
    1. Build count vector for s1 (26 letters).
    2. Slide a window of size len(s1) over s2, maintaining its count vector.
    3. On each slide: add s2[right], remove s2[right - len(s1)].
    4. Compare window count vector vs s1 count vector. If equal, return True.
    5. Comparing 26-element arrays is O(1). Total O(len(s2)).
"""


def check_inclusion(s1: str, s2: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    assert check_inclusion("ab", "eidbaooo") is True
    assert check_inclusion("ab", "eidboaoo") is False
    assert check_inclusion("a", "a") is True
    assert check_inclusion("adc", "dcda") is True
    assert check_inclusion("hello", "ooolleoooleh") is False
    print("All tests passed!")
