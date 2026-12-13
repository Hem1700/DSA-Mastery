"""
Problem: Check if Array is Sorted (Non-Decreasing)
Difficulty: Easy
Pattern: Pairwise comparison
LeetCode: https://leetcode.com/problems/monotonic-array/

Return True if the array is sorted in non-decreasing order
(i.e., for all i, nums[i] <= nums[i+1]), else False.

Examples:
    [1, 2, 2, 3]   -> True
    [3, 2, 1]      -> False
    [5]            -> True   (single element)
    []             -> True   (vacuously true)

Constraints:
    - 0 <= len(nums) <= 10^5

Hints:
    1. You only need to compare adjacent pairs.
    2. If you find ANY pair where nums[i] > nums[i+1], return False immediately.
    3. If you finish the loop without finding one, return True.

Follow-up: Can you check "strictly increasing"? What changes?
"""
from typing import List


def is_sorted(nums: List[int]) -> bool:
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            return False
    return True



if __name__ == "__main__":
    assert is_sorted([1, 2, 2, 3]) is True
    assert is_sorted([3, 2, 1]) is False
    assert is_sorted([5]) is True
    assert is_sorted([]) is True
    assert is_sorted([1, 1, 1]) is True
    assert is_sorted([1, 2, 3, 2, 5]) is False
    print("All tests passed!")
