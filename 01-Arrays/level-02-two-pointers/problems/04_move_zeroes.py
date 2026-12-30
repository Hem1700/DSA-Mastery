"""
Problem: Move Zeroes
Difficulty: Easy
Pattern: Two pointers (slow/fast)
LeetCode: https://leetcode.com/problems/move-zeroes/

Move all 0s to the end of the array while maintaining the relative order
of the non-zero elements. In-place, no second array.

Example:
    Input:  [0, 1, 0, 3, 12]
    After:  [1, 3, 12, 0, 0]

Constraints:
    - 1 <= len(nums) <= 10^4

Hints:
    1. Have a "write pointer" (slow) tracking where the next non-zero goes.
    2. Iterate "read pointer" (fast) across the array.
    3. When nums[fast] != 0, write it to nums[slow] and advance slow.
    4. After the pass, fill nums[slow:] with zeros.

Variant: In the "swap" version you swap nums[slow] and nums[fast] instead of
    overwriting. Both are valid — the swap version writes each element at most twice.
"""
from typing import List


def move_zeroes(nums: List[int]) -> None:
    writer = 0
    for reader in range(len(nums)):
        if nums[reader] != 0:
            nums[writer], nums[reader] = nums[reader], nums[writer]
            writer += 1


if __name__ == "__main__":
    a = [0, 1, 0, 3, 12]
    move_zeroes(a)
    assert a == [1, 3, 12, 0, 0], a

    b = [0]
    move_zeroes(b)
    assert b == [0], b

    c = [1, 2, 3]
    move_zeroes(c)
    assert c == [1, 2, 3], c

    d = [0, 0, 1]
    move_zeroes(d)
    assert d == [1, 0, 0], d

    print("All tests passed!")
