"""Level 9 Solutions — Matrix (2D Arrays)."""
from typing import List


# 01: Rotate 90° CW. Transpose + reverse each row. O(n^2), in place.
def rotate(matrix: List[List[int]]) -> None:
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()


# 02: Spiral order. O(m*n) with four shrinking boundaries.
def spiral_order(matrix: List[List[int]]) -> List[int]:
    if not matrix:
        return []
    out: List[int] = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        for j in range(left, right + 1):
            out.append(matrix[top][j])
        top += 1
        for i in range(top, bottom + 1):
            out.append(matrix[i][right])
        right -= 1
        if top <= bottom:
            for j in range(right, left - 1, -1):
                out.append(matrix[bottom][j])
            bottom -= 1
        if left <= right:
            for i in range(bottom, top - 1, -1):
                out.append(matrix[i][left])
            left += 1
    return out


# 03: Set matrix zeroes, O(1) extra. Use first row/col as markers.
def set_zeroes(matrix: List[List[int]]) -> None:
    m, n = len(matrix), len(matrix[0])
    first_row_zero = any(matrix[0][j] == 0 for j in range(n))
    first_col_zero = any(matrix[i][0] == 0 for i in range(m))

    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0

    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0

    if first_row_zero:
        for j in range(n):
            matrix[0][j] = 0
    if first_col_zero:
        for i in range(m):
            matrix[i][0] = 0


# 04: Search 2D matrix II. Staircase from top-right. O(m+n).
def search_matrix(matrix: List[List[int]], target: int) -> bool:
    if not matrix or not matrix[0]:
        return False
    r, c = 0, len(matrix[0]) - 1
    while r < len(matrix) and c >= 0:
        v = matrix[r][c]
        if v == target:
            return True
        if v > target:
            c -= 1
        else:
            r += 1
    return False


# 05: Valid Sudoku. O(1) (fixed 9x9).
def is_valid_sudoku(board: List[List[str]]) -> bool:
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    for i in range(9):
        for j in range(9):
            v = board[i][j]
            if v == ".":
                continue
            b = (i // 3) * 3 + (j // 3)
            if v in rows[i] or v in cols[j] or v in boxes[b]:
                return False
            rows[i].add(v)
            cols[j].add(v)
            boxes[b].add(v)
    return True


# 06: Diagonal Traverse. O(m*n).
def find_diagonal_order(mat: List[List[int]]) -> List[int]:
    if not mat:
        return []
    m, n = len(mat), len(mat[0])
    out: List[int] = []
    for d in range(m + n - 1):
        if d % 2 == 0:
            r = min(d, m - 1)
            c = d - r
            while r >= 0 and c < n:
                out.append(mat[r][c])
                r -= 1
                c += 1
        else:
            c = min(d, n - 1)
            r = d - c
            while c >= 0 and r < m:
                out.append(mat[r][c])
                r += 1
                c -= 1
    return out


# 07: Number of Islands. DFS, mutating the grid as visited marker. O(m*n).
def num_islands(grid: List[List[str]]) -> int:
    if not grid or not grid[0]:
        return 0
    m, n = len(grid), len(grid[0])

    def dfs(r: int, c: int) -> None:
        if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] != "1":
            return
        grid[r][c] = "0"
        dfs(r + 1, c); dfs(r - 1, c); dfs(r, c + 1); dfs(r, c - 1)

    count = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] == "1":
                count += 1
                dfs(r, c)
    return count


# 08: Game of Life. Encode next state in bit 1. O(m*n), O(1).
def game_of_life(board: List[List[int]]) -> None:
    m, n = len(board), len(board[0])
    for r in range(m):
        for c in range(n):
            live = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and (board[nr][nc] & 1):
                        live += 1
            old = board[r][c] & 1
            if old == 1 and (live == 2 or live == 3):
                board[r][c] |= 2
            elif old == 0 and live == 3:
                board[r][c] |= 2
    for r in range(m):
        for c in range(n):
            board[r][c] >>= 1


# 09: Word Search. DFS + backtracking. O(m*n*4^L) worst.
def exist(board: List[List[str]], word: str) -> bool:
    m, n = len(board), len(board[0])

    def dfs(r: int, c: int, k: int) -> bool:
        if k == len(word):
            return True
        if r < 0 or r >= m or c < 0 or c >= n or board[r][c] != word[k]:
            return False
        tmp = board[r][c]
        board[r][c] = "#"
        found = (dfs(r + 1, c, k + 1) or dfs(r - 1, c, k + 1)
                 or dfs(r, c + 1, k + 1) or dfs(r, c - 1, k + 1))
        board[r][c] = tmp
        return found

    for r in range(m):
        for c in range(n):
            if dfs(r, c, 0):
                return True
    return False


# 10: Spiral Matrix II. Fill with shrinking boundaries. O(n^2).
def generate_matrix(n: int) -> List[List[int]]:
    m = [[0] * n for _ in range(n)]
    top, bottom, left, right = 0, n - 1, 0, n - 1
    k = 1
    while k <= n * n:
        for j in range(left, right + 1):
            m[top][j] = k; k += 1
        top += 1
        for i in range(top, bottom + 1):
            m[i][right] = k; k += 1
        right -= 1
        for j in range(right, left - 1, -1):
            m[bottom][j] = k; k += 1
        bottom -= 1
        for i in range(bottom, top - 1, -1):
            m[i][left] = k; k += 1
        left += 1
    return m
