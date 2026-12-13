"""
Problem: Maximum Sum Subarray of Size K
Difficulty: Easy
Pattern: Fixed-size sliding window
LeetCode: https://leetcode.com/problems/maximum-average-subarray-i/

Given an array of positive integers and k, return the maximum sum of any
contiguous subarray of size k.

Example:
    Input:  nums = [2, 1, 5, 1, 3, 2], k = 3
    Output: 9       # subarray [5, 1, 3]

Constraints:
    - 1 <= k <= len(nums) <= 10^5

Hints:
    1. The brute force is O(nk). Can you reuse work?
    2. Compute the sum of the first k elements. That's your first window.
    3. Slide: on each step, add nums[right] and subtract nums[left-k].
    4. Track the maximum sum as you slide.
"""
from typing import List


def max_sum_subarray_k(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert max_sum_subarray_k([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_sum_subarray_k([2, 3], 2) == 5
    assert max_sum_subarray_k([1, 2, 3, 4, 5], 1) == 5
    assert max_sum_subarray_k([5, 4, 3, 2, 1], 2) == 9
    print("All tests passed!")
