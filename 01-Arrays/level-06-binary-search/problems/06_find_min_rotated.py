"""
Problem: Find Minimum in Rotated Sorted Array
Difficulty: Medium
Pattern: Binary search on a pivot
LeetCode: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

A sorted-ascending array of UNIQUE values is rotated at an unknown pivot.
Return the minimum element. O(log n).

Example:
    [3, 4, 5, 1, 2]   -> 1
    [4, 5, 6, 7, 0, 1, 2] -> 0
    [11, 13, 15, 17]  -> 11   (no rotation)

Constraints:
    - 1 <= len(nums) <= 5000
    - All unique.

Hints:
    1. Compare nums[mid] with nums[hi] to decide which half holds the min.
    2. If nums[mid] > nums[hi]: the rotation point is in (mid, hi]. lo = mid + 1.
    3. Else: the min is in [lo, mid]. hi = mid.
    4. Loop while lo < hi. Return nums[lo].
"""
from typing import List


def find_min(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert find_min([3, 4, 5, 1, 2]) == 1
    assert find_min([4, 5, 6, 7, 0, 1, 2]) == 0
    assert find_min([11, 13, 15, 17]) == 11
    assert find_min([2, 1]) == 1
    assert find_min([1]) == 1
    print("All tests passed!")
