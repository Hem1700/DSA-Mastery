"""
Problem: Minimum Absolute Difference
Difficulty: Easy
Pattern: Sort + scan adjacent pairs
LeetCode: https://leetcode.com/problems/minimum-absolute-difference/

Given an array of DISTINCT integers, return a list of all pairs [a, b] (with
a < b) such that b - a equals the MINIMUM absolute difference of any two
numbers in the array. Pairs should be sorted ascending by the first element.

Example:
    [4, 2, 1, 3] -> [[1, 2], [2, 3], [3, 4]]      (min diff is 1)
    [1, 3, 6, 10, 15] -> [[1, 3]]
    [3, 8, -10, 23, 19, -4, -14, 27] -> [[-14, -10], [19, 23], [23, 27]]

Constraints:
    - 2 <= len(nums) <= 10^5
    - All distinct.

Hints:
    1. Any pair with the minimum difference must be ADJACENT after sorting.
       (Else there's something between them with smaller diff.)
    2. Sort, then scan adjacent pairs to find min diff.
    3. Scan again collecting pairs that match the min diff.
"""
from typing import List


def minimum_abs_difference(nums: List[int]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    assert minimum_abs_difference([4, 2, 1, 3]) == [[1, 2], [2, 3], [3, 4]]
    assert minimum_abs_difference([1, 3, 6, 10, 15]) == [[1, 3]]
    assert minimum_abs_difference([3, 8, -10, 23, 19, -4, -14, 27]) == [[-14, -10], [19, 23], [23, 27]]
    assert minimum_abs_difference([1, 2]) == [[1, 2]]
    print("All tests passed!")
