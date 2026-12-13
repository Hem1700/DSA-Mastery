"""
Problem: Continuous Subarray Sum
Difficulty: Medium
Pattern: Prefix sum modulo K + hashmap of first-seen index
LeetCode: https://leetcode.com/problems/continuous-subarray-sum/

Given an integer array nums and an integer k, return True if there EXISTS a
CONTIGUOUS subarray of length AT LEAST 2 whose sum is a MULTIPLE of k.
(A multiple includes 0*k, 1*k, 2*k, ...)

Example:
    nums = [23, 2, 4, 6, 7], k = 6 -> True  ([2, 4] sums to 6)
    nums = [23, 2, 6, 4, 7], k = 6 -> True  ([23, 2, 6, 4, 7] sums to 42)
    nums = [23, 2, 6, 4, 7], k = 13 -> False

Constraints:
    - 1 <= len(nums) <= 10^5
    - 0 <= nums[i] <= 10^9
    - 1 <= k <= 2^31 - 1

Hints:
    1. sum(nums[i..j]) is a multiple of k iff prefix[j+1] % k == prefix[i] % k.
    2. Walk through nums maintaining running prefix % k.
    3. Hashmap: remainder -> earliest index seen with that remainder.
       Seed: {0: -1} (empty prefix is "before index 0").
    4. When you see a remainder you've seen before at index i, and current j - i >= 2,
       return True.
    5. Don't overwrite remainder entries — keep the EARLIEST so the subarray is as long as possible.
"""
from typing import List


def check_subarray_sum(nums: List[int], k: int) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    assert check_subarray_sum([23, 2, 4, 6, 7], 6) is True
    assert check_subarray_sum([23, 2, 6, 4, 7], 6) is True
    assert check_subarray_sum([23, 2, 6, 4, 7], 13) is False
    assert check_subarray_sum([0, 0], 1) is True   # [0, 0], sum 0 is a multiple of 1
    assert check_subarray_sum([1, 0], 2) is False
    assert check_subarray_sum([5, 0, 0, 0], 3) is True
    print("All tests passed!")
