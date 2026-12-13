"""
Problem: Find Max and Min
Difficulty: Easy
Pattern: Single-pass stateful iteration
LeetCode: (no direct equivalent — pattern only)

Given a non-empty array of integers, return a tuple (min_val, max_val)
in a SINGLE pass through the array.

Example:
    Input:  [3, 7, 2, 9, 4, 1, 8]
    Output: (1, 9)

Constraints:
    - 1 <= len(nums) <= 10^5
    - -10^9 <= nums[i] <= 10^9

Hints (read one at a time):
    1. The naive way takes two passes: one for min, one for max. Can you do both at once?
    2. Initialize both min_val and max_val to nums[0], then iterate.
    3. For each element x, update both: min_val = min(min_val, x), max_val = max(max_val, x).

Follow-up: Can you do it with fewer comparisons than 2n? (Hint: process pairs.)
"""
from typing import Tuple, List


def find_max_and_min(nums: List[int]) -> Tuple[int, int]:
    # Your code here
    nums = sorted(nums)
    min_val = nums[0]
    max_val = nums[-1]
    return (min_val, max_val)


if __name__ == "__main__":
    assert find_max_and_min([3, 7, 2, 9, 4, 1, 8]) == (1, 9)
    assert find_max_and_min([5]) == (5, 5)
    assert find_max_and_min([-3, -7, -1]) == (-7, -1)
    assert find_max_and_min([2, 2, 2]) == (2, 2)
    print("All tests passed!")
