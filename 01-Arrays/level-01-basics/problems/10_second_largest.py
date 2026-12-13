"""
Problem: Second Largest Distinct Element
Difficulty: Easy (but watch the edge cases)
Pattern: Single-pass with two running variables
LeetCode: https://leetcode.com/problems/third-maximum-number/

Return the SECOND LARGEST DISTINCT element in the array.
If no such element exists (all equal, or length < 2), return -1.

Example:
    [10, 5, 10]           -> 5
    [5, 5, 5]             -> -1
    [1, 2, 3, 4, 5]       -> 4
    [3, 1]                -> 1

Constraints:
    - 1 <= len(nums) <= 10^5

Hints:
    1. Track two values: largest and second (both initialized to -inf).
    2. For each x:
       - If x > largest: second = largest; largest = x.
       - Elif x > second AND x != largest: second = x.   (handle the "distinct" clause!)
    3. If second never got set (still -inf), return -1.

The second-condition detail is the whole interview-trap: forgetting `x != largest`
    turns [10, 10, 5] into 10 instead of 5.
"""
from typing import List


def second_largest(nums: List[int]) -> int:
    nums = sorted(nums, reverse = True)
    n = len(nums)
    largest_number = nums[0]
    for i in range(n):
        if nums[i] < largest_number:
            return nums[i]
    return -1
    


if __name__ == "__main__":
    assert second_largest([10, 5, 10]) == 5
    assert second_largest([5, 5, 5]) == -1
    assert second_largest([1, 2, 3, 4, 5]) == 4
    assert second_largest([3, 1]) == 1
    assert second_largest([7]) == -1
    assert second_largest([2, 2, 1]) == 1
    print("All tests passed!")
