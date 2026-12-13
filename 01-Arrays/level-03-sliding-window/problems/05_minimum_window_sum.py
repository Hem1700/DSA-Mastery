"""
Problem: Minimum Size Subarray Sum
Difficulty: Medium
Pattern: Variable sliding window (shrinking after valid)
LeetCode: https://leetcode.com/problems/minimum-size-subarray-sum/

Given an array of positive integers and a positive integer target, return
the MINIMUM length of a contiguous subarray whose sum is >= target.
Return 0 if no such subarray exists.

Example:
    Input:  target = 7, nums = [2, 3, 1, 2, 4, 3]
    Output: 2      # [4, 3]

Constraints:
    - 1 <= len(nums) <= 10^5
    - nums[i] > 0

Hints:
    1. Expand right, accumulating window_sum.
    2. While window_sum >= target, record length and shrink from left.
    3. Final answer is min of all recorded lengths; 0 if never recorded.

Why does this need positive values? Because the window-shrink logic relies on
    "shrinking reduces the sum," which requires all elements >= 0. Mixed-sign
    needs a different approach (deque + prefix sums).
"""
from typing import List


def min_subarray_len(target: int, nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert min_subarray_len(4, [1, 4, 4]) == 1
    assert min_subarray_len(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
    assert min_subarray_len(15, [1, 2, 3, 4, 5]) == 5
    assert min_subarray_len(5, [5]) == 1
    print("All tests passed!")
