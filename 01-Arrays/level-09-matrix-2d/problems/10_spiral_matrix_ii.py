"""
Problem: Spiral Matrix II
Difficulty: Medium
Pattern: Fill via shrinking boundaries (sibling of Spiral Order #02)
LeetCode: https://leetcode.com/problems/spiral-matrix-ii/

Given n, generate an n x n matrix filled with numbers 1..n^2 in spiral order
(clockwise from the top-left).

Example:
    n = 3 ->
    [[1, 2, 3],
     [8, 9, 4],
     [7, 6, 5]]

    n = 1 -> [[1]]

Constraints:
    - 1 <= n <= 20

Hints:
    1. Same four-boundary shrinking pattern as Spiral Order — but you're WRITING now.
    2. Maintain a counter starting at 1.
    3. On each layer: fill top row left->right, right col top->bottom,
       bottom row right->left, left col bottom->top. Shrink after each side.
    4. Stop when counter exceeds n^2.
"""
from typing import List


def generate_matrix(n: int) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    assert generate_matrix(3) == [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
    assert generate_matrix(1) == [[1]]
    assert generate_matrix(4) == [[1, 2, 3, 4], [12, 13, 14, 5], [11, 16, 15, 6], [10, 9, 8, 7]]
    assert generate_matrix(2) == [[1, 2], [4, 3]]
    print("All tests passed!")
