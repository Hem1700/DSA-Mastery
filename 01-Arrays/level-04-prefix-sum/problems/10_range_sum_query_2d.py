"""
Problem: Range Sum Query 2D - Immutable
Difficulty: Medium
Pattern: 2D prefix sum (inclusion-exclusion)
LeetCode: https://leetcode.com/problems/range-sum-query-2d-immutable/

Implement a class NumMatrix that:
    - Is initialized with an m x n integer matrix.
    - Supports query sum_region(r1, c1, r2, c2) returning the sum of the
      submatrix with top-left (r1, c1) and bottom-right (r2, c2), inclusive.

Many queries will be made, so preprocess once.

Example:
    matrix = [[3,0,1,4,2],
              [5,6,3,2,1],
              [1,2,0,1,5],
              [4,1,0,1,7],
              [1,0,3,0,5]]
    sum_region(2, 1, 4, 3) -> 8

Constraints:
    - 1 <= m, n <= 200
    - up to 10^4 queries.

Hints:
    1. Build P[i+1][j+1] = sum of all matrix[0..i][0..j].
    2. P[i][j] = matrix[i-1][j-1] + P[i-1][j] + P[i][j-1] - P[i-1][j-1].
    3. Query by inclusion-exclusion:
       sum(r1..r2, c1..c2) = P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1].
    4. The +1 offset lets you skip a special case for r1=0 or c1=0.
"""
from typing import List


class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        # Your code here
        pass

    def sum_region(self, r1: int, c1: int, r2: int, c2: int) -> int:
        # Your code here
        pass


if __name__ == "__main__":
    m = NumMatrix([[3, 0, 1, 4, 2],
                   [5, 6, 3, 2, 1],
                   [1, 2, 0, 1, 5],
                   [4, 1, 0, 1, 7],
                   [1, 0, 3, 0, 5]])
    assert m.sum_region(2, 1, 4, 3) == 8
    assert m.sum_region(1, 1, 2, 2) == 11
    assert m.sum_region(1, 2, 2, 4) == 12
    assert m.sum_region(0, 0, 0, 0) == 3

    m2 = NumMatrix([[1]])
    assert m2.sum_region(0, 0, 0, 0) == 1
    print("All tests passed!")
