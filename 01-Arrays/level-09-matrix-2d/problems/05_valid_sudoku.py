"""
Problem: Valid Sudoku
Difficulty: Medium
Pattern: Three sets (row, col, box) with a clever box index
LeetCode: https://leetcode.com/problems/valid-sudoku/

Determine if a 9x9 Sudoku board is valid. Each row, each column, and each
of the 9 3x3 sub-boxes must contain the digits 1-9 WITHOUT repetition.
Empty cells are represented by '.' and don't need to be filled; just verify.

Example (valid):
    [["5","3",".",".","7",".",".",".","."],
     ["6",".",".","1","9","5",".",".","."],
     [".","9","8",".",".",".",".","6","."],
     ... (9 rows total)]
    -> True

Constraints:
    - Board is 9x9.

Hints:
    1. Three lists of 9 sets each: rows[i], cols[j], boxes[b].
    2. Box index trick: b = (i // 3) * 3 + (j // 3).
    3. For each non-'.' cell, check all three sets; if found, invalid; else add.
"""
from typing import List


def is_valid_sudoku(board: List[List[str]]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    valid = [["5","3",".",".","7",".",".",".","."],
             ["6",".",".","1","9","5",".",".","."],
             [".","9","8",".",".",".",".","6","."],
             ["8",".",".",".","6",".",".",".","3"],
             ["4",".",".","8",".","3",".",".","1"],
             ["7",".",".",".","2",".",".",".","6"],
             [".","6",".",".",".",".","2","8","."],
             [".",".",".","4","1","9",".",".","5"],
             [".",".",".",".","8",".",".","7","9"]]
    assert is_valid_sudoku(valid) is True

    invalid = [row[:] for row in valid]
    invalid[0][0] = "8"                   # now col 0 has two 8s
    assert is_valid_sudoku(invalid) is False

    empty = [["." for _ in range(9)] for _ in range(9)]
    assert is_valid_sudoku(empty) is True
    print("All tests passed!")
