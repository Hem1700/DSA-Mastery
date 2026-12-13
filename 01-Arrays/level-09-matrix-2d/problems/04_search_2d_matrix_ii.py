"""
Problem: Search a 2D Matrix II
Difficulty: Medium
Pattern: Staircase search (start from top-right)
LeetCode: https://leetcode.com/problems/search-a-2d-matrix-ii/

Given an m x n matrix where:
    - Each row is sorted ascending left to right.
    - Each column is sorted ascending top to bottom.
Determine whether a target value exists. O(m + n) time.

Example:
    matrix = [[1,4,7,11],
              [2,5,8,12],
              [3,6,9,16],
              [10,13,14,17]]
    target = 5 -> True
    target = 20 -> False

Constraints:
    - 1 <= m, n <= 300

Hints:
    1. The brute force is O(m*n). Binary search per row is O(m log n). We want O(m+n).
    2. Start at top-right (or bottom-left). Call this cell (r, c).
    3. If matrix[r][c] == target: found.
    4. If matrix[r][c] > target: entire column c is too big -> c -= 1.
    5. If matrix[r][c] < target: entire row r is too small -> r += 1.
    6. Each move strips a row or column; total O(m+n).

Why does this work? Because a strict partial order keeps both pointers monotone.
"""
from typing import List


def search_matrix(matrix: List[List[int]], target: int) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    m = [[1, 4, 7, 11, 15],
         [2, 5, 8, 12, 19],
         [3, 6, 9, 16, 22],
         [10, 13, 14, 17, 24],
         [18, 21, 23, 26, 30]]
    assert search_matrix(m, 5) is True
    assert search_matrix(m, 20) is False
    assert search_matrix([[-1]], -1) is True
    assert search_matrix([[-5]], -2) is False
    assert search_matrix([[1, 2, 3, 4, 5]], 3) is True
    print("All tests passed!")
