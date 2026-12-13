"""
Problem: Valid Perfect Square
Difficulty: Easy
Pattern: Binary search on the answer
LeetCode: https://leetcode.com/problems/valid-perfect-square/

Given a positive integer num, return True if num is a PERFECT SQUARE
(i.e., sqrt(num) is an integer). Don't use any built-in sqrt.

Example:
    16 -> True   (4*4)
    14 -> False

Constraints:
    - 1 <= num <= 2^31 - 1

Hints:
    1. Binary search for the integer k in [1, num] with k*k == num.
    2. Cap hi at num // 2 + 1 (since for num >= 2, sqrt <= num/2).
    3. If loop ends without an exact hit, return False.

Alternative: Newton's method. But the interviewer usually wants binary search here.
"""


def is_perfect_square(num: int) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    assert is_perfect_square(16) is True
    assert is_perfect_square(14) is False
    assert is_perfect_square(1) is True
    assert is_perfect_square(808201) is True
    assert is_perfect_square(2147483647) is False
    print("All tests passed!")
