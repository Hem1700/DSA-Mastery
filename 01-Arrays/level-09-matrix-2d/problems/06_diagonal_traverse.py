"""
Problem: Diagonal Traverse
Difficulty: Medium
Pattern: Anti-diagonal iteration (i + j is constant)
LeetCode: https://leetcode.com/problems/diagonal-traverse/

Given an m x n matrix, return its elements in ZIG-ZAG diagonal order:
- Up-right along diagonal 0, then
- Down-left along diagonal 1, then
- Up-right along diagonal 2, etc.

Example:
    [[1,2,3],
     [4,5,6],
     [7,8,9]]
    -> [1, 2, 4, 7, 5, 3, 6, 8, 9]

Constraints:
    - 1 <= m, n <= 10^4

Hints:
    1. On the d-th anti-diagonal (0-indexed), i + j = d.
    2. For each d from 0 to m+n-2:
       - If d is EVEN: walk up-right (i decreasing, j increasing).
       - If d is ODD : walk down-left (i increasing, j decreasing).
    3. Bound: 0 <= i < m, 0 <= j < n.
    4. Alternative: collect per-diagonal lists in a dict keyed by i+j; reverse even ones.
"""
from typing import List


def find_diagonal_order(mat: List[List[int]]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    assert find_diagonal_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 4, 7, 5, 3, 6, 8, 9]
    assert find_diagonal_order([[1, 2], [3, 4]]) == [1, 2, 3, 4]
    assert find_diagonal_order([[1]]) == [1]
    assert find_diagonal_order([[1, 2, 3]]) == [1, 2, 3]
    assert find_diagonal_order([[1], [2], [3]]) == [1, 2, 3]
    print("All tests passed!")
