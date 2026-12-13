"""
Problem: Non-Overlapping Intervals
Difficulty: Medium
Pattern: Sort by END + greedy
LeetCode: https://leetcode.com/problems/non-overlapping-intervals/

Given intervals, return the MINIMUM number you need to remove so that the
remaining intervals are non-overlapping. (Touching at an endpoint is OK.)

Example:
    [[1,2],[2,3],[3,4],[1,3]]       -> 1   (remove [1,3])
    [[1,2],[1,2],[1,2]]             -> 2
    [[1,2],[2,3]]                    -> 0

Constraints:
    - 1 <= len(intervals) <= 10^5

Hints:
    1. Greedy classic: sort by END time.
    2. Keep an "end of last kept" pointer, initially -inf.
    3. For each interval in sorted order:
       - If its start >= last_end, keep it (update last_end).
       - Else remove it (increment counter).
    4. Return counter.

Why sort by end, not start? The one that ends earliest leaves the MOST room for others.
    This is the same greedy argument as the classic interval scheduling problem.
"""
from typing import List


def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]) == 2
    assert erase_overlap_intervals([[1, 2], [2, 3]]) == 0
    assert erase_overlap_intervals([]) == 0
    assert erase_overlap_intervals([[1, 100], [11, 22], [1, 11], [2, 12]]) == 2
    print("All tests passed!")
