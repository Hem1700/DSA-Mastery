"""
Problem: Find All Anagrams in a String
Difficulty: Medium
Pattern: Fixed-size sliding window + char count comparison
LeetCode: https://leetcode.com/problems/find-all-anagrams-in-a-string/

Given strings s and p, return the START INDICES of every substring of s
that is an anagram of p.

Example:
    s = "cbaebabacd", p = "abc"  -> [0, 6]   ("cba" at 0, "bac" at 6)
    s = "abab", p = "ab"          -> [0, 1, 2]

Constraints:
    - 1 <= len(s), len(p) <= 3 * 10^4
    - Lowercase English letters.

Hints:
    1. Sibling of "Permutation in String" — same mechanic, but collect indices.
    2. Fixed window of size len(p). Maintain count vectors for p and for the window.
    3. Slide: add s[right], and when right >= len(p), remove s[right - len(p)].
    4. When counts match, append `right - len(p) + 1`.
    5. Trick to avoid comparing arrays each step: maintain `matches` (number of
       letters whose count matches). Update it incrementally on each add/remove.
"""
from typing import List


def find_anagrams(s: str, p: str) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    assert find_anagrams("cbaebabacd", "abc") == [0, 6]
    assert find_anagrams("abab", "ab") == [0, 1, 2]
    assert find_anagrams("", "a") == []
    assert find_anagrams("a", "ab") == []
    assert find_anagrams("aaaa", "aa") == [0, 1, 2]
    print("All tests passed!")
