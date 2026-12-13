# Level 9 — Matrix (2D Arrays)

**Goal:** 2D arrays are just arrays of arrays, but the patterns are distinct enough to deserve their own level.

## Core techniques
- **In-place rotation** — transpose + reverse (or layer-by-layer)
- **Spiral traversal** — four boundaries, shrink after each side
- **Row/col marker** — use first row and column as flags (O(1) extra space)
- **Diagonal iteration** — i+j or i-j gives you anti-/diagonals
- **Search in sorted matrix** — start from top-right (or bottom-left)

## Edge cases that always bite
- Non-square matrices (`m != n`) — matrix rotation only works in-place on square
- Empty matrix, 1-row matrix, 1-col matrix
- Modifying while iterating → use a marker or a second pass

## Problems
1. `01_rotate_matrix.py` — Rotate NxN 90° clockwise, in-place
2. `02_spiral_order.py` — Spiral traversal with four pointers
3. `03_set_matrix_zeroes.py` — O(1) space using first row/col as markers
4. `04_search_2d_matrix_ii.py` — Staircase search from top-right, O(m+n)
5. `05_valid_sudoku.py` — Row/col/box hashsets; the box index trick
6. `06_diagonal_traverse.py` — Anti-diagonal iteration (i+j constant)
7. `07_number_of_islands.py` — DFS/BFS on grid; mutate as visited marker
8. `08_game_of_life.py` — In-place state encoding with extra bit
9. `09_word_search.py` — DFS + backtracking on grid
10. `10_spiral_matrix_ii.py` — Fill with shrinking boundaries

## Pattern learned
**Think in terms of boundaries and invariants.** In 2D, you're almost always maintaining a shrinking rectangle, a monotonically moving pointer across rows+cols, or a reusable marker lane.
