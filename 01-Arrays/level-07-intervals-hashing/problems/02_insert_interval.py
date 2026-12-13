"""
Problem: Insert Interval
Difficulty: Medium
Pattern: Three-phase interval scan
LeetCode: https://leetcode.com/problems/insert-interval/

You are given a list of non-overlapping intervals sorted by start, and a
new interval. Insert the new interval, merging if necessary; return the
resulting sorted non-overlapping list.

Example:
    [[1,3],[6,9]], new=[2,5]  -> [[1,5],[6,9]]
    [[1,2],[3,5],[6,7],[8,10],[12,16]], new=[4,8] -> [[1,2],[3,10],[12,16]]

Constraints:
    - 0 <= len(intervals) <= 10^4

Hints:
    Three phases:
      1. Phase 1: push all intervals that END before new starts.
      2. Phase 2: while the current interval starts <= new.end, merge:
         new = [min(new.start, cur.start), max(new.end, cur.end)].
      3. Push new. Then push the remaining intervals.

    All of this is one linear pass with a single index.
"""
from typing import List


def insert(intervals: List[List[int]], new: List[int]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    assert insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]
    assert insert([], [5, 7]) == [[5, 7]]
    assert insert([[1, 5]], [2, 3]) == [[1, 5]]
    assert insert([[1, 5]], [6, 8]) == [[1, 5], [6, 8]]
    print("All tests passed!")
