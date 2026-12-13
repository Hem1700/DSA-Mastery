"""
Problem: Find First and Last Position of Element in Sorted Array
Difficulty: Medium
Pattern: Boundary binary search (lower_bound / upper_bound)
LeetCode: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

Given a sorted array of integers and a target, return [first, last] indices
of target. Return [-1, -1] if not found. O(log n).

Example:
    [5, 7, 7, 8, 8, 10], target=8 -> [3, 4]
    [5, 7, 7, 8, 8, 10], target=6 -> [-1, -1]

Constraints:
    - 0 <= len(nums) <= 10^5

Hints:
    1. Two binary searches: one for leftmost occurrence, one for rightmost.
    2. Leftmost (lower_bound): find smallest i with nums[i] >= target.
       If nums[i] != target, no occurrence.
    3. Rightmost: find smallest i with nums[i] > target, then right = i - 1.
    4. Memorize the boundary template — it shows up everywhere.
"""
from typing import List


def search_range(nums: List[int], target: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    assert search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
    assert search_range([], 0) == [-1, -1]
    assert search_range([1], 1) == [0, 0]
    assert search_range([2, 2], 2) == [0, 1]
    print("All tests passed!")
