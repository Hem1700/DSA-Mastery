"""
Problem: First Missing Positive
Difficulty: Hard
Pattern: Cyclic sort / index-as-key
LeetCode: https://leetcode.com/problems/first-missing-positive/

Given an unsorted integer array, find the smallest positive integer MISSING.
Must run in O(n) time and use O(1) extra space.

Example:
    [1, 2, 0]           -> 3
    [3, 4, -1, 1]       -> 2
    [7, 8, 9, 11, 12]   -> 1

Constraints:
    - 1 <= len(nums) <= 10^5
    - -2^31 <= nums[i] <= 2^31 - 1

Hints:
    1. The answer is in [1, n+1] where n = len(nums). Why? Because if 1..n are
       all present, the answer is n+1; otherwise it's some value in that range.
    2. Place each value v in nums at index v-1 (if 1 <= v <= n).
    3. Use the index-as-key trick: swap nums[i] with nums[nums[i]-1] until
       nums[i] is out of range or already in place.
    4. After cyclic sorting, scan: the first index i where nums[i] != i+1 gives i+1 missing.
"""
from typing import List


def first_missing_positive(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert first_missing_positive([1, 2, 0]) == 3
    assert first_missing_positive([3, 4, -1, 1]) == 2
    assert first_missing_positive([7, 8, 9, 11, 12]) == 1
    assert first_missing_positive([1]) == 2
    assert first_missing_positive([2, 1]) == 3
    assert first_missing_positive([1, 1]) == 2
    print("All tests passed!")
