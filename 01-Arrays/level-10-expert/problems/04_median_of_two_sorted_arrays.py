"""
Problem: Median of Two Sorted Arrays
Difficulty: Hard
Pattern: Binary search on the partition
LeetCode: https://leetcode.com/problems/median-of-two-sorted-arrays/

Given two sorted arrays nums1 and nums2 of sizes m and n, return the median
of the combined sorted array. Required time: O(log(min(m, n))).

Example:
    nums1=[1,3], nums2=[2]       -> 2.0
    nums1=[1,2], nums2=[3,4]     -> 2.5

Constraints:
    - 0 <= m, n, m+n >= 1

Hints:
    1. WLOG m <= n (swap if not). We binary search over how many elements of
       nums1 fall in the "left half" of the merged array (call it i in [0, m]).
       Then j = (m + n + 1) // 2 - i is how many from nums2 go left.
    2. Invariants: nums1[i-1] <= nums2[j]  AND  nums2[j-1] <= nums1[i]
       (treat out-of-range as -inf / +inf).
    3. If nums1[i-1] > nums2[j], i is too big -> binary search lower half.
       If nums2[j-1] > nums1[i], i is too small -> upper half.
    4. When both hold, compute median from max(left) and min(right).

This problem's trickiness is almost entirely off-by-one; code it carefully.
"""
from typing import List


def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
    # Your code here
    pass


if __name__ == "__main__":
    assert find_median_sorted_arrays([1, 3], [2]) == 2.0
    assert find_median_sorted_arrays([1, 2], [3, 4]) == 2.5
    assert find_median_sorted_arrays([], [1]) == 1.0
    assert find_median_sorted_arrays([2], []) == 2.0
    assert find_median_sorted_arrays([1, 3], [2, 7]) == 2.5
    assert find_median_sorted_arrays([1, 2, 3, 4, 5], [6, 7, 8, 9, 10]) == 5.5
    print("All tests passed!")
