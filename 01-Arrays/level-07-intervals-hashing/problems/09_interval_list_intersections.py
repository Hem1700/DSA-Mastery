"""
Problem: Interval List Intersections
Difficulty: Medium
Pattern: Two-pointer walk across two sorted interval lists
LeetCode: https://leetcode.com/problems/interval-list-intersections/

Given two lists of CLOSED, SORTED, PAIRWISE-DISJOINT intervals, return their
intersection: every closed interval that appears in both.

Example:
    A = [[0,2],[5,10],[13,23],[24,25]]
    B = [[1,5],[8,12],[15,24],[25,26]]
    -> [[1,2],[5,5],[8,10],[15,23],[24,24],[25,25]]

Constraints:
    - 0 <= len(A), len(B) <= 1000

Hints:
    1. Two pointers i, j over A and B.
    2. For current A[i] and B[j], the intersection is
       [max(A[i][0], B[j][0]), min(A[i][1], B[j][1])]  — if nonempty (lo <= hi).
    3. Advance the pointer whose interval ENDS first (it can't intersect anything else).
    4. Loop while i < len(A) and j < len(B).

This is a merge-like two-pointer walk — the same shape as merging two sorted arrays.
"""
from typing import List


def interval_intersection(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    assert interval_intersection(
        [[0, 2], [5, 10], [13, 23], [24, 25]],
        [[1, 5], [8, 12], [15, 24], [25, 26]]
    ) == [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]

    assert interval_intersection([], [[1, 2]]) == []
    assert interval_intersection([[1, 3]], [[2, 4]]) == [[2, 3]]
    assert interval_intersection([[1, 7]], [[3, 10]]) == [[3, 7]]
    print("All tests passed!")
