"""
Problem: Contains Duplicate
Difficulty: Easy
Pattern: Hashset lookup
LeetCode: https://leetcode.com/problems/contains-duplicate/

Return True if any value appears at least twice in the array, else False.

Example:
    [1, 2, 3, 1] -> True
    [1, 2, 3, 4] -> False

Constraints:
    - 1 <= len(nums) <= 10^5

Hints:
    1. Brute force is O(n^2). Can you trade space for time?
    2. One pass through the array; use a set to remember what you've seen.
    3. If the current element is already in the set, return True.
    4. Python one-liner: `return len(set(nums)) != len(nums)`. Know BOTH forms.
"""
from typing import List


def contains_duplicate(nums: List[int]) -> bool:
    n = len(nums)
    for i in range(n):
        for j in range(i+1 , n):
            if nums[i] == nums[j]:
                return True
    return False






if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    assert contains_duplicate([1]) is False
    print("All tests passed!")
