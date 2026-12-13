"""
Problem: Word Search
Difficulty: Medium
Pattern: DFS + backtracking on a grid
LeetCode: https://leetcode.com/problems/word-search/

Given an m x n grid of characters and a target word, return True if word
EXISTS in the grid. The word must be formed from letters of adjacent cells
(horizontal/vertical, 4-directional). The SAME cell may NOT be used more than once.

Example:
    board = [["A","B","C","E"],
             ["S","F","C","S"],
             ["A","D","E","E"]]
    word = "ABCCED"  -> True
    word = "SEE"     -> True
    word = "ABCB"    -> False

Constraints:
    - 1 <= m, n <= 6
    - 1 <= len(word) <= 15

Hints:
    1. Try starting DFS from every cell that matches word[0].
    2. DFS(r, c, k): if word[k] doesn't match board[r][c], return False.
       If k == len(word)-1, return True.
       Mark board[r][c] temporarily (e.g., set to '#'); recurse into 4 neighbors.
       Restore board[r][c] before returning (backtracking).
    3. Bound: r, c inside grid.
    4. O(m * n * 4^L) worst case where L = len(word).
"""
from typing import List


def exist(board: List[List[str]], word: str) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    b = [["A", "B", "C", "E"],
         ["S", "F", "C", "S"],
         ["A", "D", "E", "E"]]
    assert exist([row[:] for row in b], "ABCCED") is True
    assert exist([row[:] for row in b], "SEE") is True
    assert exist([row[:] for row in b], "ABCB") is False
    assert exist([["A"]], "A") is True
    assert exist([["A"]], "B") is False
    print("All tests passed!")
