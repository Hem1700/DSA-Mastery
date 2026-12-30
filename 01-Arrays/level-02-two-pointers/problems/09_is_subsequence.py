"""
Problem: Is Subsequence
Difficulty: Easy
Pattern: Two pointers on two arrays/strings
LeetCode: https://leetcode.com/problems/is-subsequence/

Given strings s and t, return True if s is a SUBSEQUENCE of t.
A subsequence is formed by deleting zero or more characters from t without
changing the relative order of the remaining characters.

Example:
    s = "abc", t = "ahbgdc" -> True
    s = "axc", t = "ahbgdc" -> False

Constraints:
    - 0 <= len(s), len(t) <= 10^4

Hints:
    1. Two pointers: i on s, j on t. Both start at 0.
    2. Walk j through t. If t[j] == s[i], we matched one character — advance i.
    3. Always advance j.
    4. If i reaches len(s), we matched them all -> True.

Follow-up: What if you are asked to test MANY s values against the same t?
    Preprocess t: for each character, store sorted list of its indices.
    For each s, walk through it and binary-search for the next matching index in t.
"""


def is_subsequence(s: str, t: str) -> bool:
    i  =0
    s_len = len(s)
    for c in t:
        if i < s_len and c == s[i]:
            i +=1
    if i == s_len:
        return True
    else:
        return False

        
        


if __name__ == "__main__":
    assert is_subsequence("abc", "ahbgdc") is True
    assert is_subsequence("axc", "ahbgdc") is False
    assert is_subsequence("", "anything") is True
    assert is_subsequence("a", "") is False
    assert is_subsequence("abc", "abc") is True
    assert is_subsequence("acb", "ahbgdc") is False
    print("All tests passed!")
