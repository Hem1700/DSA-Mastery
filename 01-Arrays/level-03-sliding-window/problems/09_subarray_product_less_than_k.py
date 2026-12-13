"""
Problem: Subarray Product Less Than K
Difficulty: Medium
Pattern: Variable sliding window + "count subarrays ending at right"
LeetCode: https://leetcode.com/problems/subarray-product-less-than-k/

Given an array of positive integers and an integer k, return the NUMBER of
contiguous subarrays whose PRODUCT is strictly less than k.

Example:
    nums = [10, 5, 2, 6], k = 100 -> 8
    Subarrays: [10], [5], [2], [6], [10,5], [5,2], [2,6], [5,2,6].

Constraints:
    - 1 <= len(nums) <= 3 * 10^4
    - 1 <= nums[i] <= 1000
    - 0 <= k <= 10^6

Hints:
    1. If k <= 1, no subarray qualifies (positive products are >= 1). Return 0.
    2. Keep a window with running product. Expand right.
    3. While product >= k, shrink from left (divide out nums[left]).
    4. At every right, the window [left..right] gives (right - left + 1) valid
       subarrays ENDING at right (singletons + all extending leftward).
    5. Sum those counts.

Why positive integers only? The "shrink until valid" step requires that
    removing an element reduces the product. True iff nums[i] >= 1.
"""
from typing import List


def num_subarray_product_less_than_k(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert num_subarray_product_less_than_k([10, 5, 2, 6], 100) == 8
    assert num_subarray_product_less_than_k([1, 2, 3], 0) == 0
    assert num_subarray_product_less_than_k([1, 1, 1], 2) == 6
    assert num_subarray_product_less_than_k([10, 9, 10, 4, 3, 8, 3, 3, 6, 2, 10, 10, 9, 3], 19) == 18
    print("All tests passed!")
