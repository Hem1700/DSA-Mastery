"""
Problem: Maximum Sum Circular Subarray
Difficulty: Medium
Pattern: Kadane twice (max AND min) + total-sum trick
LeetCode: https://leetcode.com/problems/maximum-sum-circular-subarray/

Given a CIRCULAR integer array (the next of nums[-1] is nums[0]), return the
MAXIMUM possible sum of a non-empty subarray.

Example:
    [1, -2, 3, -2]  -> 3           (the subarray [3])
    [5, -3, 5]      -> 10          ([5, 5] wrapping around)
    [3, -1, 2, -1]  -> 4           ([2, -1, 3] wrapping)

Constraints:
    - 1 <= len(nums) <= 3 * 10^4

Hints:
    1. Case A: the max subarray is non-wrapping. Standard Kadane gives it.
    2. Case B: the max subarray wraps. Then its COMPLEMENT (the unused middle) is the
       MIN subarray of the array. So the wrapping max = total_sum - min_subarray.
    3. Answer = max(case A, case B).
    4. Edge case: all elements negative. In that case total_sum - min == 0 (empty),
       which is invalid. Fall back to Kadane's max.
"""
from typing import List


def max_subarray_sum_circular(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert max_subarray_sum_circular([1, -2, 3, -2]) == 3
    assert max_subarray_sum_circular([5, -3, 5]) == 10
    assert max_subarray_sum_circular([3, -1, 2, -1]) == 4
    assert max_subarray_sum_circular([-3, -2, -3]) == -2
    assert max_subarray_sum_circular([5]) == 5
    assert max_subarray_sum_circular([-5]) == -5
    print("All tests passed!")
