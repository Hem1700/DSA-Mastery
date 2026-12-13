"""
Problem: Sort Colors (Dutch National Flag)
Difficulty: Medium
Pattern: Three-way partition
LeetCode: https://leetcode.com/problems/sort-colors/

Given an array of 0s, 1s, and 2s, sort it IN-PLACE in one pass, O(1) extra space.
Do NOT use library sort.

Example:
    Input:  [2, 0, 2, 1, 1, 0]
    Output: [0, 0, 1, 1, 2, 2]

Constraints:
    - 1 <= len(nums) <= 300
    - nums[i] in {0, 1, 2}

Hints:
    1. Three pointers: low (end of 0s region), mid (current), high (start of 2s region).
    2. While mid <= high:
       - If nums[mid] == 0: swap(low, mid); low++; mid++.
       - If nums[mid] == 1: mid++.
       - If nums[mid] == 2: swap(mid, high); high--;  (don't advance mid — new value at mid is unknown)
    3. Note the asymmetry: when we swap a 2 out, we need to re-examine mid.
"""
from typing import List


def sort_colors(nums: List[int]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    a = [2, 0, 2, 1, 1, 0]
    sort_colors(a)
    assert a == [0, 0, 1, 1, 2, 2], a

    b = [2, 0, 1]
    sort_colors(b)
    assert b == [0, 1, 2], b

    c = [0]
    sort_colors(c)
    assert c == [0], c

    d = [1, 2, 0, 1, 2, 0]
    sort_colors(d)
    assert d == [0, 0, 1, 1, 2, 2], d
    print("All tests passed!")
