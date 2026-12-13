"""
Problem: Two Sum II - Sorted Array
Difficulty: Easy-Medium
Pattern: Two pointers (opposite ends)
LeetCode: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

Given a 1-indexed sorted array of integers and a target, return the
1-based indices [i, j] of two numbers that sum to target. i < j.
Exactly one solution exists. Do it in O(1) extra space.

Example:
    Input:  nums = [2, 7, 11, 15], target = 9
    Output: [1, 2]      # nums[0] + nums[1] = 9

Constraints:
    - 2 <= len(nums) <= 3*10^4
    - Array is sorted non-decreasing.

Hints:
    1. The array is SORTED. That is the whole point — use it.
    2. Place pointers at left=0 and right=n-1.
    3. If nums[left] + nums[right] < target, move left up (need bigger sum).
    4. If > target, move right down (need smaller sum).
    5. Return [left+1, right+1] (1-indexed).
"""
from typing import List


def two_sum_sorted(nums: List[int], target: int) -> List[int]:
    n = len(nums)
    left = 0
    right = n-1
    while left < right:
        if nums[left] + nums[right] < target:
            left+=1
        elif nums[left] + nums[right] > target:
            right -=1
        else:
            return [left+1, right+1]
         


if __name__ == "__main__":
    assert two_sum_sorted([2, 7, 11, 15], 9) == [1, 2]
    assert two_sum_sorted([2, 3, 4], 6) == [1, 3]
    assert two_sum_sorted([-1, 0], -1) == [1, 2]
    assert two_sum_sorted([1, 2, 3, 4, 4, 9, 56, 90], 8) == [4, 5]
    print("All tests passed!")
