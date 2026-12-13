"""
Problem: Binary Search
Difficulty: Easy
Pattern: Classic binary search
LeetCode: https://leetcode.com/problems/binary-search/

Given a sorted (ascending) array nums and a target, return its index.
Return -1 if not found. O(log n) required.

Example:
    nums = [-1, 0, 3, 5, 9, 12], target = 9  -> 4
    nums = [-1, 0, 3, 5, 9, 12], target = 2  -> -1

Constraints:
    - 1 <= len(nums) <= 10^4
    - All values unique.

Hints:
    1. Pointers lo=0, hi=n-1 (inclusive) or hi=n (exclusive); be consistent.
    2. mid = (lo + hi) // 2.
    3. Compare nums[mid] with target; shrink appropriately.
    4. Common bug: using `while lo <= hi` with `hi = mid - 1` OR
       `while lo < hi` with `hi = mid`. Pick one lane.
"""
from typing import List


def search(nums: List[int], target: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert search([5], 5) == 0
    assert search([5], -5) == -1
    assert search([1, 2, 3, 4, 5, 6, 7, 8, 9], 1) == 0
    assert search([1, 2, 3, 4, 5, 6, 7, 8, 9], 9) == 8
    print("All tests passed!")
