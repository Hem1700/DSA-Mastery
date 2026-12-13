"""
Problem: Product of Array Except Self
Difficulty: Medium
Pattern: Prefix / suffix product
LeetCode: https://leetcode.com/problems/product-of-array-except-self/

Given an integer array nums, return an array answer such that answer[i]
equals the product of ALL the elements of nums EXCEPT nums[i].

Constraints:
    - You must NOT use division.
    - O(n) time.
    - Output array does not count toward extra space; the challenge is O(1) EXTRA space.

Example:
    Input:  [1, 2, 3, 4]
    Output: [24, 12, 8, 6]

    Input:  [-1, 1, 0, -3, 3]
    Output: [0, 0, 9, 0, 0]

Hints:
    1. answer[i] = (product of elements to the LEFT of i) * (product to the RIGHT).
    2. Two-pass approach:
       - Pass 1: answer[i] = product of all nums[0..i-1]  (prefix product)
       - Pass 2: multiply by product of all nums[i+1..n-1] (running suffix product)
    3. Pass 2 uses a single scalar for the suffix product, no extra array needed.
"""
from typing import List


def product_except_self(nums: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert product_except_self([2, 3]) == [3, 2]
    assert product_except_self([1, 1, 1, 1]) == [1, 1, 1, 1]
    print("All tests passed!")
