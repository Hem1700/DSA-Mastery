"""
Problem: Range Sum Query - Immutable
Difficulty: Easy (but important class-design practice)
Pattern: Prefix sum, precomputed
LeetCode: https://leetcode.com/problems/range-sum-query-immutable/

Implement a class NumArray that:
    - Is initialized with an integer array nums.
    - Supports query sum_range(left, right) returning sum(nums[left..right]).

You will be called many times, so preprocess once in __init__ for O(1) queries.

Example:
    NumArray([-2, 0, 3, -5, 2, -1])
    sum_range(0, 2) -> 1
    sum_range(2, 5) -> -1
    sum_range(0, 5) -> -3

Constraints:
    - 1 <= len(nums) <= 10^4
    - up to 10^4 queries.

Hints:
    1. Store prefix[i+1] = sum(nums[0..i]).
    2. sum_range(l, r) = prefix[r+1] - prefix[l].
    3. That shift by 1 avoids a special case for l == 0.
"""
from typing import List


class NumArray:
    def __init__(self, nums: List[int]):
        # Your code here
        pass

    def sum_range(self, left: int, right: int) -> int:
        # Your code here
        pass


if __name__ == "__main__":
    na = NumArray([-2, 0, 3, -5, 2, -1])
    assert na.sum_range(0, 2) == 1
    assert na.sum_range(2, 5) == -1
    assert na.sum_range(0, 5) == -3
    assert na.sum_range(3, 3) == -5

    na2 = NumArray([1])
    assert na2.sum_range(0, 0) == 1
    print("All tests passed!")
