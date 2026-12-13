"""
Problem: Set Matrix Zeroes
Difficulty: Medium
Pattern: In-place marker (reuse first row/col as flags)
LeetCode: https://leetcode.com/problems/set-matrix-zeroes/

Given an m x n matrix, if an element is 0, set its entire ROW and COLUMN to 0.
Modify in place. O(1) extra space is possible.

Example:
    [[1,1,1],
     [1,0,1],
     [1,1,1]]
    becomes
    [[1,0,1],
     [0,0,0],
     [1,0,1]]

Constraints:
    - 1 <= m, n <= 200

Hints (O(1) space, the fun way):
    1. Use row 0 and column 0 as "should be zeroed" flags for the rest of the matrix.
    2. But first, check separately whether row 0 and col 0 THEMSELVES contain any zeros
       (store two booleans).
    3. Walk the inner submatrix (1..m-1, 1..n-1). For each zero, set matrix[i][0] = 0 and matrix[0][j] = 0.
    4. Walk the inner submatrix again. If matrix[i][0] == 0 or matrix[0][j] == 0, zero matrix[i][j].
    5. Zero out row 0 and col 0 at the end if their booleans said so.
"""
from typing import List


def set_zeroes(matrix: List[List[int]]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    a = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    set_zeroes(a)
    assert a == [[1, 0, 1], [0, 0, 0], [1, 0, 1]], a

    b = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    set_zeroes(b)
    assert b == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]], b

    c = [[1]]
    set_zeroes(c)
    assert c == [[1]], c
    print("All tests passed!")
