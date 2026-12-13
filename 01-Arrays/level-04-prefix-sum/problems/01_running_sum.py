"""
Problem: Running Sum of 1D Array
Difficulty: Easy
Pattern: Prefix sum (direct)
LeetCode: https://leetcode.com/problems/running-sum-of-1d-array/

Given an array nums, return an array where result[i] = sum(nums[0..i]).

Example:
    Input:  [1, 2, 3, 4]
    Output: [1, 3, 6, 10]

Constraints:
    - 1 <= len(nums) <= 1000

Hints:
    1. result[0] = nums[0].
    2. For i > 0, result[i] = result[i-1] + nums[i].
    3. Can also do it in-place: nums[i] += nums[i-1].
"""
from typing import List


def running_sum(nums: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    assert running_sum([1, 2, 3, 4]) == [1, 3, 6, 10]
    assert running_sum([1, 1, 1, 1, 1]) == [1, 2, 3, 4, 5]
    assert running_sum([3, 1, 2, 10, 1]) == [3, 4, 6, 16, 17]
    assert running_sum([5]) == [5]
    print("All tests passed!")
