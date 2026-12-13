"""
Problem: Longest Increasing Subsequence (LIS)
Difficulty: Medium
Pattern: O(n^2) DP, OR O(n log n) patience sorting
LeetCode: https://leetcode.com/problems/longest-increasing-subsequence/

Given an integer array nums, return the length of the longest STRICTLY
INCREASING SUBSEQUENCE. A subsequence is NOT necessarily contiguous.

Example:
    [10, 9, 2, 5, 3, 7, 101, 18] -> 4    ([2,3,7,101] is one)
    [0, 1, 0, 3, 2, 3]             -> 4
    [7, 7, 7, 7]                   -> 1

Constraints:
    - 1 <= len(nums) <= 2500 (for O(n^2))

Hints (O(n log n) patience sort):
    1. Maintain a "tails" array: tails[i] = the smallest possible tail of
       an increasing subsequence of length i+1.
    2. tails is strictly increasing.
    3. For each x in nums: binary search for the leftmost index in tails
       with value >= x. Replace it with x (or append if x > all).
    4. Answer = len(tails).

Note: the array `tails` is NOT an actual LIS. It's a clever bookkeeping trick.
"""
import bisect
from typing import List


def length_of_LIS(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert length_of_LIS([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert length_of_LIS([0, 1, 0, 3, 2, 3]) == 4
    assert length_of_LIS([7, 7, 7, 7]) == 1
    assert length_of_LIS([1]) == 1
    assert length_of_LIS([4, 10, 4, 3, 8, 9]) == 3
    print("All tests passed!")
