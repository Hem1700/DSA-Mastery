"""
Problem: Search Insert Position
Difficulty: Easy
Pattern: lower_bound (boundary binary search)
LeetCode: https://leetcode.com/problems/search-insert-position/

Given a sorted array of distinct integers and a target, return the index
where target is (or should be inserted if absent). O(log n).

Example:
    [1, 3, 5, 6], target = 5  -> 2
    [1, 3, 5, 6], target = 2  -> 1
    [1, 3, 5, 6], target = 7  -> 4

Constraints:
    - 1 <= len(nums) <= 10^4

Hints:
    1. This is textbook lower_bound: smallest index i where nums[i] >= target.
    2. Template:
         lo, hi = 0, len(nums)
         while lo < hi:
             mid = (lo + hi) // 2
             if nums[mid] < target: lo = mid + 1
             else:                   hi = mid
         return lo
"""
from typing import List


def search_insert(nums: List[int], target: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert search_insert([1, 3, 5, 6], 5) == 2
    assert search_insert([1, 3, 5, 6], 2) == 1
    assert search_insert([1, 3, 5, 6], 7) == 4
    assert search_insert([1, 3, 5, 6], 0) == 0
    assert search_insert([1], 1) == 0
    print("All tests passed!")
