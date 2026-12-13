"""
Problem: Kth Largest Element in an Array
Difficulty: Medium
Pattern: Quickselect (optimal), Min-heap (simplest), or sort
LeetCode: https://leetcode.com/problems/kth-largest-element-in-an-array/

Given an integer array nums and an integer k, return the K-th LARGEST
element in the array. Note: it's the k-th in sorted order, not the k-th distinct.

Example:
    nums = [3, 2, 1, 5, 6, 4], k = 2  -> 5
    nums = [3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4  -> 4

Constraints:
    - 1 <= k <= len(nums) <= 10^5

Hints:
    - Sort: O(n log n). Easy to code: return sorted(nums)[-k].
    - Min-heap of size k: O(n log k). Push each; pop when size > k. Return heap[0].
    - Quickselect: average O(n), worst O(n^2). Random pivot to avoid worst case.
    - Know all three. Interviewers may push you to quickselect once you suggest sort/heap.

Quickselect sketch:
    def select(lo, hi, target_index):
        pivot_index = random index in [lo, hi]
        partition around pivot_value; return final position p of pivot
        if p == target_index: return nums[p]
        elif p < target_index: select(p+1, hi, target_index)
        else:                  select(lo, p-1, target_index)
    Call select(0, n-1, n-k)  (the n-k-th smallest == k-th largest)
"""
import heapq
from typing import List


def find_kth_largest(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert find_kth_largest([1], 1) == 1
    assert find_kth_largest([7, 7, 7, 7], 2) == 7
    assert find_kth_largest([-1, -2, -3], 1) == -1
    print("All tests passed!")
