"""
Problem: Subarray Sum Equals K
Difficulty: Medium
Pattern: Prefix sum + hashmap  (the crown jewel of this level)
LeetCode: https://leetcode.com/problems/subarray-sum-equals-k/

Given an array of integers (may be negative!) and an integer k, return the
total number of CONTIGUOUS subarrays whose sum equals k.

Example:
    Input:  nums = [1, 1, 1], k = 2
    Output: 2     # [1,1] appears twice as adjacent pairs

    Input:  nums = [1, 2, 3], k = 3
    Output: 2     # [1,2] and [3]

Constraints:
    - 1 <= len(nums) <= 2*10^4
    - -1000 <= nums[i] <= 1000
    - -10^7 <= k <= 10^7

Hints:
    1. Sliding window FAILS here because elements can be negative.
    2. Let prefix[i] = sum of nums[0..i-1]. Then sum(nums[i..j]) = prefix[j+1] - prefix[i].
    3. We want prefix[j+1] - prefix[i] == k, i.e., prefix[i] == prefix[j+1] - k.
    4. As we walk right, keep a hashmap: prefix_value -> how many times seen.
    5. For current prefix p, answer += seen.get(p - k, 0). Then increment seen[p].
    6. Initialize seen = {0: 1} to account for the empty prefix (subarrays starting at 0).
"""
from typing import List


def subarray_sum(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2
    assert subarray_sum([1], 0) == 0
    assert subarray_sum([1, -1, 0], 0) == 3   # [1,-1], [-1,0,... wait], [0]
    assert subarray_sum([-1, -1, 1], 0) == 1
    assert subarray_sum([1, 2, 1, 2, 1], 3) == 4
    print("All tests passed!")
