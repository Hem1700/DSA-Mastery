"""
Problem: Reverse Array In-Place
Difficulty: Easy
Pattern: Two pointers (opposite ends)
LeetCode: https://leetcode.com/problems/reverse-string/

Reverse an array in-place. Do NOT allocate a second array.
Modify the input array directly; return nothing (or return the same array).

Example:
    Input:  [1, 2, 3, 4, 5]
    After:  [5, 4, 3, 2, 1]

Constraints:
    - 0 <= len(nums) <= 10^5
    - O(1) extra space.

Hints:
    1. Think about what swap(i, j) does. Which i and j do you want to swap?
    2. Use two pointers, one at each end, moving toward each other.
    3. Stop when they meet (odd length) or cross (even length).
"""
from typing import List


def reverse_in_place(nums: List[int]) -> None:
    left = 0
    right = len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
    # Your code here (modify nums in place)
if __name__ == "__main__":
    a = [1, 2, 3, 4, 5]
    reverse_in_place(a)
    assert a == [5, 4, 3, 2, 1], a

    b = [1, 2, 3, 4]
    reverse_in_place(b)
    assert b == [4, 3, 2, 1], b

    c = []
    reverse_in_place(c)
    assert c == [], c

    d = [42]
    reverse_in_place(d)
    assert d == [42], d

    print("All tests passed!")
