"""
Problem: Partition Equal Subset Sum
Difficulty: Medium (deceptively; it's a subset-sum reduction)
Pattern: 0/1 knapsack DP on a boolean array
LeetCode: https://leetcode.com/problems/partition-equal-subset-sum/

Given a non-empty array of positive integers, return True iff you can partition
the array into TWO subsets with EQUAL sum.

Example:
    [1, 5, 11, 5]  -> True   ({1, 5, 5} and {11})
    [1, 2, 3, 5]   -> False

Constraints:
    - 1 <= len(nums) <= 200
    - 1 <= nums[i] <= 100

Hints:
    1. total = sum(nums). If total is odd, return False.
    2. Target = total // 2. Can we pick a subset summing to target?
    3. 0/1 knapsack: dp[j] = True iff we can make sum j using some subset.
       Initialize dp[0] = True.
    4. For each num x: iterate j from target DOWN to x; dp[j] |= dp[j - x].
       (Backward iteration prevents reusing the same item.)
    5. Return dp[target].
    6. O(n * target) time, O(target) space.
"""
from typing import List


def can_partition(nums: List[int]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    assert can_partition([1, 5, 11, 5]) is True
    assert can_partition([1, 2, 3, 5]) is False
    assert can_partition([1, 2, 5]) is False
    assert can_partition([2, 2, 1, 1]) is True
    assert can_partition([1, 1]) is True
    print("All tests passed!")
