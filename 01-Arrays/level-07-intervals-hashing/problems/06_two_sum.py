"""
Problem: Two Sum
Difficulty: Easy (but the canonical hashmap problem — know it cold)
Pattern: Hashmap complement lookup
LeetCode: https://leetcode.com/problems/two-sum/

Given an unsorted integer array nums and a target, return the INDICES of
the two numbers that add up to target. Exactly one solution exists; you may
not use the same element twice.

Example:
    nums = [2, 7, 11, 15], target = 9  -> [0, 1]
    nums = [3, 2, 4], target = 6       -> [1, 2]
    nums = [3, 3], target = 6          -> [0, 1]

Constraints:
    - 2 <= len(nums) <= 10^4
    - -10^9 <= nums[i] <= 10^9
    - -10^9 <= target <= 10^9

Hints:
    1. Brute O(n^2) is trivial. We want O(n).
    2. Walk the array once. Maintain a dict: value -> index of previous occurrence.
    3. For each nums[i], check if (target - nums[i]) is already in the dict.
       If yes, return [dict[complement], i]. Else insert nums[i] -> i.

This is the one problem you should be able to code in under 60 seconds blindfolded.
"""
from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    def check(a, t):
        out = two_sum(a, t)
        return len(out) == 2 and a[out[0]] + a[out[1]] == t and out[0] != out[1]

    assert check([2, 7, 11, 15], 9)
    assert check([3, 2, 4], 6)
    assert check([3, 3], 6)
    assert check([-1, -2, -3, -4, -5], -8)
    print("All tests passed!")
