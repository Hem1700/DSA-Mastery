"""
Problem: Maximum Product Subarray
Difficulty: Medium
Pattern: Kadane with sign tracking (two running states)
LeetCode: https://leetcode.com/problems/maximum-product-subarray/

Find the contiguous subarray with the LARGEST product. Return the product.

Example:
    [2, 3, -2, 4]       -> 6     (subarray [2, 3])
    [-2, 0, -1]         -> 0

Constraints:
    - 1 <= len(nums) <= 2*10^4
    - -10 <= nums[i] <= 10

Hints:
    1. Sums are additive; products can flip sign on a negative number.
    2. Track BOTH the running max and running min ending at i.
       When nums[i] < 0, they swap roles.
    3. Candidates at each step: nums[i], nums[i] * prev_max, nums[i] * prev_min.
    4. new_max = max of the three, new_min = min of the three.
"""
from typing import List


def max_product(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert max_product([2, 3, -2, 4]) == 6
    assert max_product([-2, 0, -1]) == 0
    assert max_product([-2, 3, -4]) == 24
    assert max_product([0, 2]) == 2
    assert max_product([-2]) == -2
    print("All tests passed!")
