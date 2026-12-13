"""
Problem: House Robber
Difficulty: Medium
Pattern: 1D DP (take-or-skip)
LeetCode: https://leetcode.com/problems/house-robber/

You're a robber. Each house has money nums[i]. You can't rob two adjacent
houses. Return the maximum total you can rob.

Example:
    [1, 2, 3, 1]   -> 4   (rob 1 + 3)
    [2, 7, 9, 3, 1] -> 12 (rob 2 + 9 + 1)

Constraints:
    - 1 <= len(nums) <= 100
    - 0 <= nums[i] <= 400

Hints:
    1. Let dp[i] = max money robbable from houses 0..i.
    2. At house i, two choices: skip (dp[i-1]) or rob (nums[i] + dp[i-2]).
       dp[i] = max(dp[i-1], nums[i] + dp[i-2]).
    3. You only need two variables (prev1, prev2) — O(1) space.

Follow-up (Rob II): houses in a CIRCLE. Rob either [0..n-2] or [1..n-1] and take max.
"""
from typing import List


def rob(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert rob([1, 2, 3, 1]) == 4
    assert rob([2, 7, 9, 3, 1]) == 12
    assert rob([5]) == 5
    assert rob([2, 1, 1, 2]) == 4
    assert rob([]) == 0
    print("All tests passed!")
