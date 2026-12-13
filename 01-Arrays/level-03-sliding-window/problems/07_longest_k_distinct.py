"""
Problem: Longest Substring with At Most K Distinct Characters
Difficulty: Medium
Pattern: Variable sliding window + hashmap
LeetCode: https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/

Given a string s and integer k, return the length of the longest substring
that contains AT MOST K distinct characters.

Example:
    s = "eceba", k = 2  -> 3    ("ece")
    s = "aa", k = 1     -> 2

Constraints:
    - 0 <= k <= 50
    - 0 <= len(s) <= 5 * 10^4

Hints:
    1. Variable window with a dict of char counts.
    2. Expand right; while len(counts) > k, shrink from left.
    3. Standard template:
         for right in range(n):
             counts[s[right]] += 1
             while len(counts) > k:
                 counts[s[left]] -= 1
                 if counts[s[left]] == 0: del counts[s[left]]
                 left += 1
             best = max(best, right - left + 1)
    4. This is the GENERALIZATION of "fruit into baskets" (where k=2). Internalize both.
"""


def length_of_longest_substring_k_distinct(s: str, k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert length_of_longest_substring_k_distinct("eceba", 2) == 3
    assert length_of_longest_substring_k_distinct("aa", 1) == 2
    assert length_of_longest_substring_k_distinct("", 2) == 0
    assert length_of_longest_substring_k_distinct("abc", 0) == 0
    assert length_of_longest_substring_k_distinct("abcabcbb", 3) == 8
    assert length_of_longest_substring_k_distinct("abaccc", 2) == 4
    print("All tests passed!")
