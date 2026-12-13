"""
Problem: Largest Perimeter Triangle
Difficulty: Easy
Pattern: Sort + greedy scan (three adjacent after sort)
LeetCode: https://leetcode.com/problems/largest-perimeter-triangle/

Given an array of positive side lengths, return the largest perimeter of a
triangle you can form using three of them. Return 0 if no triangle is possible.

A triangle is valid iff for any three sides a, b, c with a <= b <= c:
    a + b > c.

Example:
    [2, 1, 2]       -> 5
    [1, 2, 1, 10]   -> 0
    [3, 2, 3, 4]    -> 10

Constraints:
    - 3 <= len(nums) <= 10^4

Hints:
    1. Sort nums ascending.
    2. To maximize the perimeter, you want the three LARGEST sides that form a valid triangle.
    3. Walk from the back: for i from n-1 down to 2, check nums[i-2] + nums[i-1] > nums[i].
       First success gives the best perimeter.
    4. Why does this work? If three non-consecutive large sides form a valid triangle,
       the three consecutive ones ending at the largest do too (with larger or equal sum).
"""
from typing import List


def largest_perimeter(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert largest_perimeter([2, 1, 2]) == 5
    assert largest_perimeter([1, 2, 1, 10]) == 0
    assert largest_perimeter([3, 2, 3, 4]) == 10
    assert largest_perimeter([3, 6, 2, 3]) == 8
    assert largest_perimeter([1, 1, 1]) == 3
    print("All tests passed!")
