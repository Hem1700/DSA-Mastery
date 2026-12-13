"""
Problem: Game of Life
Difficulty: Medium
Pattern: In-place state encoding (use extra bits to defer updates)
LeetCode: https://leetcode.com/problems/game-of-life/

Conway's Game of Life rules on an m x n grid of 0s (dead) and 1s (alive):
    1. Any live cell with fewer than 2 live neighbors dies (underpop).
    2. Any live cell with 2 or 3 live neighbors stays alive.
    3. Any live cell with more than 3 live neighbors dies (overpop).
    4. Any dead cell with exactly 3 live neighbors becomes alive (reproduction).

Update the grid IN-PLACE to the next state. 8-directional neighbors (including diagonals).

Example:
    [[0,1,0],
     [0,0,1],
     [1,1,1],
     [0,0,0]]
    becomes
    [[0,0,0],
     [1,0,1],
     [0,1,1],
     [0,1,0]]

Constraints:
    - 1 <= m, n <= 25

Hints:
    - Naive: copy to a second grid, compute into original. O(m*n) extra space.
    - In-place trick: use the second bit to store the NEW state.
      Encode: 0b00 = dead stays dead, 0b01 = alive stays alive, 0b10 = dead -> alive,
      0b11 = alive -> dead. Count neighbors using (grid[r][c] & 1) to read OLD state.
      After the pass, shift right by 1 to reveal the new state.
"""
from typing import List


def game_of_life(board: List[List[int]]) -> None:
    # Your code here (modify board in place)
    pass


if __name__ == "__main__":
    a = [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]
    game_of_life(a)
    assert a == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]], a

    b = [[1, 1], [1, 0]]
    game_of_life(b)
    assert b == [[1, 1], [1, 1]], b

    c = [[0]]
    game_of_life(c)
    assert c == [[0]], c

    d = [[1]]
    game_of_life(d)
    assert d == [[0]], d          # a lone live cell dies
    print("All tests passed!")
