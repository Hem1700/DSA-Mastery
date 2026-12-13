"""
Problem: Longest Substring Without Repeating Characters
Difficulty: Medium
Pattern: Variable sliding window + hashmap
LeetCode: https://leetcode.com/problems/longest-substring-without-repeating-characters/

Given a string s, return the length of the longest substring without
repeating characters.

Example:
    Input:  "abcabcbb"
    Output: 3     # "abc"

    Input:  "bbbbb"
    Output: 1

    Input:  "pwwkew"
    Output: 3     # "wke"

Constraints:
    - 0 <= len(s) <= 5 * 10^4

Hints:
    1. Window [left, right]; expand right, shrink left on violation.
    2. Track the last seen index of each character in a dict.
    3. If s[right] was seen at index >= left, jump left to last_seen[s[right]] + 1.
    4. Update best = max(best, right - left + 1).
"""


def length_of_longest_substring(s: str) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    assert length_of_longest_substring("") == 0
    assert length_of_longest_substring("dvdf") == 3
    assert length_of_longest_substring("abba") == 2
    print("All tests passed!")
