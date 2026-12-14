"""
Problem: Container With Most Water
Difficulty: Medium
Pattern: Two pointers (opposite ends) + greedy
LeetCode: https://leetcode.com/problems/container-with-most-water/

Given n non-negative integers representing the heights of vertical lines,
find two lines that form the container holding the most water.

Example:
    Input:  [1, 8, 6, 2, 5, 4, 8, 3, 7]
    Output: 49     (between index 1 (height 8) and index 8 (height 7), width 7)

Constraints:
    - 2 <= len(heights) <= 10^5

Hints:
    1. Area = min(h[left], h[right]) * (right - left).
    2. Start left=0, right=n-1.
    3. To have ANY chance of a bigger area, move the SHORTER line inward.
       Why? Because width only shrinks; if you moved the taller one, min stays
       bounded by the (still-shorter) opposite line, and area must shrink.
    4. Track best along the way.
"""
from typing import List


def max_area(heights: List[int]) -> int:
    n = len(heights)
    res = 0
    left = 0
    right = n-1
    while left < right:
        area = (right-left) * min(heights[left], heights[right])
        res = max(res, area)
        if heights[left] < heights[right]:
            left+=1
        else:
            right -=1
    return res



if __name__ == "__main__":
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    assert max_area([4, 3, 2, 1, 4]) == 16
    assert max_area([1, 2, 1]) == 2
    print("All tests passed!")
