"""
Problem: Maximum Sum of 3 Non-Overlapping Subarrays
Difficulty: Hard
Pattern: Prefix sum + "best window ending at i / starting at i" precomputation
LeetCode: https://leetcode.com/problems/maximum-sum-of-3-non-overlapping-subarrays/

Given an integer array nums and an integer k, find the three NON-OVERLAPPING
subarrays each of LENGTH K with the maximum total sum. Return the three
starting indices (in order left-to-right). If multiple answers exist, return
the LEXICOGRAPHICALLY SMALLEST tuple of indices.

Example:
    nums = [1,2,1,2,6,7,5,1], k = 2  -> [0, 3, 5]
    (windows [1,2], [2,6], [7,5]; sum = 3 + 8 + 12 = 23)

Constraints:
    - 1 <= len(nums) <= 2 * 10^4
    - 1 <= k <= floor(len(nums) / 3)

Hints:
    1. Compute windowSum[i] = sum of nums[i..i+k-1] for every valid i. O(n).
    2. left[i]  = the index j in [0..i] maximizing windowSum[j]   (lex-smallest on ties).
       right[i] = the index j in [i..n-k] maximizing windowSum[j] (strictly > ties pick smaller index).
    3. For each candidate MIDDLE window index m in [k, n-2k]:
       - L = left[m - k]
       - R = right[m + k]
       - total = windowSum[L] + windowSum[m] + windowSum[R]
       - update best.

Nail the tie-break rules; that's what the problem is really testing.
"""
from typing import List


def max_sum_of_three_subarrays(nums: List[int], k: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    assert max_sum_of_three_subarrays([1, 2, 1, 2, 6, 7, 5, 1], 2) == [0, 3, 5]
    assert max_sum_of_three_subarrays([1, 2, 1, 2, 1, 2, 1, 2, 1], 2) == [0, 2, 4]
    assert max_sum_of_three_subarrays([7, 13, 20, 19, 19, 2, 10, 1, 1, 19], 3) == [1, 4, 7]
    print("All tests passed!")
