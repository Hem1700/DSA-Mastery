"""
Problem: Find Peak Element
Difficulty: Medium
Pattern: Binary search on unsorted input
LeetCode: https://leetcode.com/problems/find-peak-element/

A peak is an index i where nums[i] > nums[i-1] AND nums[i] > nums[i+1]
(treat out-of-bounds as -inf). Return the index of ANY peak. O(log n).

Example:
    [1, 2, 3, 1]         -> 2
    [1, 2, 1, 3, 5, 6, 4] -> 1 or 5 (either is valid)

Constraints:
    - 1 <= len(nums) <= 1000
    - Adjacent values differ (nums[i] != nums[i+1]).

Hints:
    1. The trick: binary search isn't only for sorted arrays. Any invariant works.
    2. If nums[mid] > nums[mid+1], a peak exists in [lo..mid] (walking left can only go up or find a peak).
    3. Else a peak exists in [mid+1..hi].
"""
from typing import List


def find_peak_element(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    def is_peak(a, i):
        left = a[i - 1] if i > 0 else float("-inf")
        right = a[i + 1] if i < len(a) - 1 else float("-inf")
        return a[i] > left and a[i] > right

    for arr in [[1, 2, 3, 1], [1, 2, 1, 3, 5, 6, 4], [1], [1, 2], [2, 1]]:
        idx = find_peak_element(arr)
        assert is_peak(arr, idx), (arr, idx)
    print("All tests passed!")
