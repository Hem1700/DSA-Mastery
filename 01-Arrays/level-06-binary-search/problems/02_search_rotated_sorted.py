"""
Problem: Search in Rotated Sorted Array
Difficulty: Medium
Pattern: Modified binary search (find the sorted half)
LeetCode: https://leetcode.com/problems/search-in-rotated-sorted-array/

A sorted-ascending array of distinct integers is rotated at some unknown pivot
(e.g. [0,1,2,4,5,6,7] -> [4,5,6,7,0,1,2]). Given the rotated array and a target,
return its index or -1. Must run in O(log n).

Example:
    [4,5,6,7,0,1,2], target=0 -> 4
    [4,5,6,7,0,1,2], target=3 -> -1

Constraints:
    - 1 <= len(nums) <= 5000
    - all values unique.

Hints:
    1. On each step, exactly ONE side of mid is sorted. Identify which.
    2. If nums[lo] <= nums[mid], the LEFT half is sorted.
       Check if target is in [nums[lo], nums[mid]); if yes go left, else go right.
    3. Otherwise the RIGHT half is sorted.
       Check if target is in (nums[mid], nums[hi]]; if yes go right, else go left.
"""
from typing import List


def search_rotated(nums: List[int], target: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search_rotated([1], 0) == -1
    assert search_rotated([1], 1) == 0
    assert search_rotated([3, 1], 1) == 1
    assert search_rotated([5, 1, 3], 5) == 0
    print("All tests passed!")
