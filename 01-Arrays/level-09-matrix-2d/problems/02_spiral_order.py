"""
Problem: Spiral Matrix
Difficulty: Medium
Pattern: Shrinking boundaries
LeetCode: https://leetcode.com/problems/spiral-matrix/

Given an m x n matrix, return all elements in spiral order (clockwise
starting from top-left).

Example:
    [[1,2,3],
     [4,5,6],
     [7,8,9]]
    -> [1,2,3,6,9,8,7,4,5]

Constraints:
    - 1 <= m, n <= 10

Hints:
    1. Maintain four boundaries: top, bottom, left, right.
    2. On each loop:
       - Walk left->right along the top row, then top++.
       - Walk top->bottom along the right col, then right--.
       - If top <= bottom: walk right->left along the bottom row, then bottom--.
       - If left <= right: walk bottom->top along the left col, then left++.
    3. Stop when boundaries cross.
"""
from typing import List


def spiral_order(matrix: List[List[int]]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    assert spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == \
        [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
    assert spiral_order([[1]]) == [1]
    assert spiral_order([[1, 2], [3, 4]]) == [1, 2, 4, 3]
    assert spiral_order([[1], [2], [3]]) == [1, 2, 3]
    print("All tests passed!")
