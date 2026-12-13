"""
Problem: Trapping Rain Water
Difficulty: Hard
Pattern: Two pointers + "max so far from each side"
LeetCode: https://leetcode.com/problems/trapping-rain-water/

Given n non-negative integers representing an elevation map (bars of width 1),
compute how much water can be trapped after it rains.

Example:
    [0,1,0,2,1,0,1,3,2,1,2,1] -> 6

Constraints:
    - 1 <= len(h) <= 2 * 10^4

Hints (two-pointer, O(n), O(1) space):
    1. For each index i, water above it = min(max_left[i], max_right[i]) - h[i].
    2. The brute force precomputes both max arrays. We can do it with pointers.
    3. left=0, right=n-1, left_max, right_max = 0.
    4. Whichever side's current bar is SMALLER, we know the water above it is
       bounded by that side's max (the other side's max is at least as big).
       Advance the smaller side; update its max; accumulate water.
"""
from typing import List


def trap(h: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([4, 2, 0, 3, 2, 5]) == 9
    assert trap([]) == 0
    assert trap([1]) == 0
    assert trap([3, 0, 2, 0, 4]) == 7
    print("All tests passed!")
