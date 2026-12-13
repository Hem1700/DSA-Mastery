"""
Problem: 4Sum
Difficulty: Medium
Pattern: Sort + nested fix + two pointers  (generalization of 3Sum)
LeetCode: https://leetcode.com/problems/4sum/

Given an integer array nums and an integer target, return all UNIQUE
quadruplets [a, b, c, d] such that a + b + c + d == target.

Example:
    nums = [1, 0, -1, 0, -2, 2], target = 0
    -> [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]

Constraints:
    - 1 <= len(nums) <= 200
    - -10^9 <= nums[i], target <= 10^9

Hints:
    1. Sort nums.
    2. Fix two outer indices i < j; for each (i, j), run a two-pointer scan on the rest
       looking for sum == target - nums[i] - nums[j].
    3. Skip duplicate i: `if i > 0 and nums[i] == nums[i-1]: continue`.
    4. Skip duplicate j: `if j > i+1 and nums[j] == nums[j-1]: continue`.
    5. Inside, when you find a quadruplet, advance both pointers past duplicates.
    6. Complexity: O(n^3). The dedup logic is the whole art.
"""
from typing import List


def four_sum(nums: List[int], target: int) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    def canon(xss):
        return sorted(sorted(x) for x in xss)

    assert canon(four_sum([1, 0, -1, 0, -2, 2], 0)) == canon([[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]])
    assert canon(four_sum([2, 2, 2, 2, 2], 8)) == canon([[2, 2, 2, 2]])
    assert four_sum([], 0) == []
    assert canon(four_sum([1, -2, -5, -4, -3, 3, 3, 5], -11)) == canon([[-5, -4, -3, 1]])
    print("All tests passed!")
