"""
Problem: Minimum Value to Get Positive Step-by-Step Sum
Difficulty: Easy
Pattern: Running min of prefix sums
LeetCode: https://leetcode.com/problems/minimum-value-to-get-positive-step-by-step-sum/

Given an array nums, find the MINIMUM positive integer `startValue` such that
the step-by-step running total (starting from startValue and adding nums in
order) is >= 1 at EVERY step.

Example:
    nums = [-3, 2, -3, 4, 2] -> 5
    (startValue 5: running totals are 2, 4, 1, 5, 7 — all >= 1)
    nums = [1, 2]            -> 1
    nums = [1, -2, -3]       -> 5

Constraints:
    - 1 <= len(nums) <= 100
    - -100 <= nums[i] <= 100

Hints:
    1. Compute prefix sums. The running total at step i (with startValue S) is
       S + prefix[i].
    2. The MINIMUM running total is S + min(prefix).
    3. We need min(running) >= 1, so S >= 1 - min(prefix).
    4. If min(prefix) >= 0, startValue can be 1.
    5. Return max(1, 1 - min(prefix)).
"""
from typing import List


def min_start_value(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert min_start_value([-3, 2, -3, 4, 2]) == 5
    assert min_start_value([1, 2]) == 1
    assert min_start_value([1, -2, -3]) == 5
    assert min_start_value([1]) == 1
    assert min_start_value([-1, -2, -3]) == 7
    print("All tests passed!")
