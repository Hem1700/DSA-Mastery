"""
Problem: Find Pivot Index
Difficulty: Easy
Pattern: Prefix sum
LeetCode: https://leetcode.com/problems/find-pivot-index/

Return the leftmost index i such that the sum of elements strictly to the
left of i equals the sum of elements strictly to the right. Return -1 if none.

Example:
    Input:  [1, 7, 3, 6, 5, 6]
    Output: 3     # left=1+7+3=11, right=5+6=11

Constraints:
    - 1 <= len(nums) <= 10^4

Hints:
    1. Precompute total = sum(nums).
    2. Walk left-to-right, maintaining left_sum.
    3. At each i, right_sum = total - left_sum - nums[i].
    4. If left_sum == right_sum, return i.
"""
from typing import List


def pivot_index(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert pivot_index([1, 7, 3, 6, 5, 6]) == 3
    assert pivot_index([1, 2, 3]) == -1
    assert pivot_index([2, 1, -1]) == 0
    assert pivot_index([-1, -1, -1, -1, -1, 0]) == 2
    print("All tests passed!")
