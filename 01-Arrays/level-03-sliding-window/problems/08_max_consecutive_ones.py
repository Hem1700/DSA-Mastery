"""
Problem: Max Consecutive Ones
Difficulty: Easy
Pattern: Running counter (trivial sliding window)
LeetCode: https://leetcode.com/problems/max-consecutive-ones/

Return the maximum number of CONSECUTIVE 1s in a binary array.

Example:
    [1, 1, 0, 1, 1, 1]  -> 3
    [1, 0, 1, 1, 0, 1]  -> 2
    [0, 0, 0]           -> 0

Constraints:
    - 1 <= len(nums) <= 10^5
    - nums[i] in {0, 1}

Hints:
    1. One pass; track `cur` (current run length) and `best`.
    2. On 1: cur += 1; best = max(best, cur).
    3. On 0: cur = 0.
    4. Return best.

This warms you up for Max Consecutive Ones II (one flip) and III (k flips) — Level 3's #03.
"""
from typing import List


def find_max_consecutive_ones(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert find_max_consecutive_ones([1, 1, 0, 1, 1, 1]) == 3
    assert find_max_consecutive_ones([1, 0, 1, 1, 0, 1]) == 2
    assert find_max_consecutive_ones([0, 0, 0]) == 0
    assert find_max_consecutive_ones([1, 1, 1, 1]) == 4
    assert find_max_consecutive_ones([0]) == 0
    print("All tests passed!")
