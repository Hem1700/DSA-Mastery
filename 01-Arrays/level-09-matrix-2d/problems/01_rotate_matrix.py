"""
Problem: Rotate Image 90° Clockwise
Difficulty: Medium
Pattern: Transpose + reverse each row (or layer-by-layer)
LeetCode: https://leetcode.com/problems/rotate-image/

Rotate an n x n matrix by 90° clockwise, IN-PLACE.

Example:
    [[1,2,3],
     [4,5,6],
     [7,8,9]]
    becomes
    [[7,4,1],
     [8,5,2],
     [9,6,3]]

Constraints:
    - Matrix is square, 1 <= n <= 20.
    - MUST be in-place (don't allocate another n x n matrix).

Hints (transpose + reverse):
    1. Transpose the matrix (swap matrix[i][j] with matrix[j][i] for i < j).
    2. Reverse each row.
    3. That's it. Two simple loops.

Hints (layer-by-layer, four-way swap):
    1. Outer loop over layers (0 to n//2 - 1).
    2. Inner loop over positions within the layer; do a 4-cycle swap.
"""
from typing import List


def rotate(matrix: List[List[int]]) -> None:
    # Your code here (modify matrix in place)
    pass


if __name__ == "__main__":
    a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    rotate(a)
    assert a == [[7, 4, 1], [8, 5, 2], [9, 6, 3]], a

    b = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
    rotate(b)
    assert b == [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]], b

    c = [[1]]
    rotate(c)
    assert c == [[1]], c
    print("All tests passed!")
