"""
Problem: Merge Intervals
Difficulty: Medium
Pattern: Sort by start, then scan
LeetCode: https://leetcode.com/problems/merge-intervals/

Given intervals as pairs [start, end], merge all overlapping intervals and
return the result. Two intervals [a, b] and [c, d] overlap iff c <= b
(after sorting by start, assuming a <= c).

Example:
    [[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]
    [[1,4],[4,5]]                 -> [[1,5]]        # touching counts

Constraints:
    - 1 <= len(intervals) <= 10^4
    - 0 <= start <= end <= 10^4

Hints:
    1. Sort intervals by start.
    2. Iterate; keep the "current" interval as the last one in your result.
    3. If the next interval starts <= current.end, extend current.end = max(current.end, next.end).
    4. Else push next as a new current.
"""
from typing import List


def merge(intervals: List[List[int]]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge([[1, 4], [2, 3]]) == [[1, 4]]
    assert merge([[1, 10], [2, 3], [4, 5], [6, 7], [8, 9]]) == [[1, 10]]
    assert merge([[1, 2]]) == [[1, 2]]
    print("All tests passed!")
