"""
Problem: Valid Palindrome
Difficulty: Easy
Pattern: Two pointers (opposite ends) + character filtering
LeetCode: https://leetcode.com/problems/valid-palindrome/

A phrase is a palindrome if, after converting uppercase to lowercase and
REMOVING all non-alphanumeric characters, it reads the same forwards and
backwards.

Example:
    "A man, a plan, a canal: Panama" -> True
    "race a car"                      -> False
    " "                               -> True   (empty after filtering)

Constraints:
    - 1 <= len(s) <= 2 * 10^5

Hints:
    1. Two pointers left=0, right=n-1.
    2. Skip non-alphanumeric characters from either side.
    3. Compare lowercase; if they differ, return False.
    4. Advance both and repeat until they meet.
"""


def is_palindrome(s: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False
    assert is_palindrome(" ") is True
    assert is_palindrome(".,") is True
    assert is_palindrome("0P") is False       # '0' != 'p'
    assert is_palindrome("ab_a") is True
    print("All tests passed!")
