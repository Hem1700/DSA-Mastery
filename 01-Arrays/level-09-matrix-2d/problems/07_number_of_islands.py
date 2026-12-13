"""
Problem: Number of Islands
Difficulty: Medium
Pattern: DFS/BFS on a grid
LeetCode: https://leetcode.com/problems/number-of-islands/

Given an m x n 2D grid of '1' (land) and '0' (water), return the number of
islands. An island is a maximally connected group of '1's (4-directional
adjacency). The border is surrounded by water.

Example:
    [["1","1","0","0","0"],
     ["1","1","0","0","0"],
     ["0","0","1","0","0"],
     ["0","0","0","1","1"]]
    -> 3

Constraints:
    - 1 <= m, n <= 300

Hints:
    1. Walk every cell. When you find an un-visited '1', increment count and
       DFS/BFS from it, marking every connected '1' as visited.
    2. Mark visited by either using a separate `seen` set or MUTATING the grid
       (set '1' -> '0' as you explore). Mutating is cheaper memory-wise; pick
       what the interviewer prefers.
    3. Four neighbors: (dr, dc) in [(1,0),(-1,0),(0,1),(0,-1)].
    4. O(m * n) time and space (recursion/queue).
"""
from typing import List


def num_islands(grid: List[List[str]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    g1 = [["1", "1", "0", "0", "0"],
          ["1", "1", "0", "0", "0"],
          ["0", "0", "1", "0", "0"],
          ["0", "0", "0", "1", "1"]]
    assert num_islands([row[:] for row in g1]) == 3

    g2 = [["1", "1", "1", "1", "0"],
          ["1", "1", "0", "1", "0"],
          ["1", "1", "0", "0", "0"],
          ["0", "0", "0", "0", "0"]]
    assert num_islands([row[:] for row in g2]) == 1

    assert num_islands([["0"]]) == 0
    assert num_islands([["1"]]) == 1
    print("All tests passed!")
