"""
Problem: Maximal Rectangle
Difficulty: Hard
Pattern: Row-by-row reduction to Largest Rectangle in Histogram
LeetCode: https://leetcode.com/problems/maximal-rectangle/

Given a 2D binary matrix (entries '0' or '1'), find the largest rectangle
containing only 1s and return its area.

Example:
    [["1","0","1","0","0"],
     ["1","0","1","1","1"],
     ["1","1","1","1","1"],
     ["1","0","0","1","0"]]
    -> 6

Constraints:
    - 1 <= rows, cols <= 200

Hints:
    1. Build a `heights` array that treats each row as the ground of a histogram:
       heights[j] = how many consecutive 1s end at this row in column j.
       If matrix[i][j] == '1', heights[j] += 1 else heights[j] = 0.
    2. After updating heights for row i, run Largest Rectangle in Histogram on heights.
    3. Take the max across all rows. Total O(m * n).
"""
from typing import List


def maximal_rectangle(matrix: List[List[str]]) -> int:
    # Your code here (reuse your histogram helper mentally)
    pass


if __name__ == "__main__":
    m = [["1", "0", "1", "0", "0"],
         ["1", "0", "1", "1", "1"],
         ["1", "1", "1", "1", "1"],
         ["1", "0", "0", "1", "0"]]
    assert maximal_rectangle(m) == 6
    assert maximal_rectangle([]) == 0
    assert maximal_rectangle([["0"]]) == 0
    assert maximal_rectangle([["1"]]) == 1
    assert maximal_rectangle([["0", "0"]]) == 0
    print("All tests passed!")
