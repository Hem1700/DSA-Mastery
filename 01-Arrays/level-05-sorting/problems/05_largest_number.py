"""
Problem: Largest Number
Difficulty: Medium
Pattern: Custom comparator
LeetCode: https://leetcode.com/problems/largest-number/

Given a list of non-negative integers, arrange them such that they form the
LARGEST possible integer (as a string).

Example:
    Input:  [10, 2]
    Output: "210"

    Input:  [3, 30, 34, 5, 9]
    Output: "9534330"

Constraints:
    - 1 <= len(nums) <= 100
    - 0 <= nums[i] <= 10^9

Hints:
    1. Compare strings a, b using a+b vs b+a:
       "put a before b" iff a+b > b+a as strings.
       Example: "3" vs "30" -> "330" > "303" so "3" comes first.
    2. Python: use functools.cmp_to_key.
    3. Edge case: if the top number is "0", the entire result is "0" (avoid "000...").
"""
from typing import List


def largest_number(nums: List[int]) -> str:
    # Your code here
    pass


if __name__ == "__main__":
    assert largest_number([10, 2]) == "210"
    assert largest_number([3, 30, 34, 5, 9]) == "9534330"
    assert largest_number([0, 0]) == "0"
    assert largest_number([1]) == "1"
    assert largest_number([121, 12]) == "12121"
    print("All tests passed!")
