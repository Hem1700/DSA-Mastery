"""
Problem: Largest Rectangle in Histogram
Difficulty: Hard
Pattern: Monotonic stack  (the pattern that unlocks a whole family)
LeetCode: https://leetcode.com/problems/largest-rectangle-in-histogram/

Given a histogram (array of non-negative bar heights of width 1), return the
area of the largest rectangle you can carve out.

Example:
    [2, 1, 5, 6, 2, 3] -> 10   (5 and 6, width 2 -> 10)
    [2, 4]              -> 4

Constraints:
    - 1 <= len(h) <= 10^5

Hints:
    1. For each bar i, if we knew the max rectangle using h[i] as the SHORTEST bar,
       the answer is max of those over i.
    2. That requires finding "how far left and right can we extend while bars are >= h[i]."
       Equivalently: "nearest smaller to the left" and "nearest smaller to the right."
    3. A monotonic INCREASING stack of indices gives you both in one pass:
       - When we see a bar shorter than stack top, we pop the top and know:
         * its RIGHT boundary is i-1 (current index - 1)
         * its LEFT boundary is the new top + 1 (or 0 if stack is empty)
       - Compute its area and update the best.
    4. Append a sentinel 0 at the end so you flush the stack cleanly.
"""
from typing import List


def largest_rectangle_area(heights: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert largest_rectangle_area([2, 1, 5, 6, 2, 3]) == 10
    assert largest_rectangle_area([2, 4]) == 4
    assert largest_rectangle_area([1]) == 1
    assert largest_rectangle_area([0, 9]) == 9
    assert largest_rectangle_area([6, 7, 5, 2, 4, 5, 9, 3]) == 16
    print("All tests passed!")
