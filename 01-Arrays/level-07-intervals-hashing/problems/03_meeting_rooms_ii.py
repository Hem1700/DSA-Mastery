"""
Problem: Meeting Rooms II
Difficulty: Medium
Pattern: Min-heap of end times  (or sweep line of +1/-1 events)
LeetCode: https://leetcode.com/problems/meeting-rooms-ii/

Given meeting intervals [[start, end], ...], return the minimum number of
conference rooms required so no two overlapping meetings share a room.

Example:
    [[0,30],[5,10],[15,20]] -> 2
    [[7,10],[2,4]]          -> 1

Constraints:
    - 1 <= len(intervals) <= 10^4

Approach A (heap):
    1. Sort by start.
    2. Min-heap of current end times.
    3. For each meeting: if heap top <= start, pop (room freed up). Push current end.
    4. Max heap size seen is the answer.

Approach B (sweep):
    1. Create events: (start, +1) and (end, -1).
    2. Sort; on tie, process -1 before +1 (end before start).
    3. Running counter; track max.
"""
import heapq
from typing import List


def min_meeting_rooms(intervals: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert min_meeting_rooms([[0, 30], [5, 10], [15, 20]]) == 2
    assert min_meeting_rooms([[7, 10], [2, 4]]) == 1
    assert min_meeting_rooms([[1, 5], [2, 6], [3, 7]]) == 3
    assert min_meeting_rooms([]) == 0
    assert min_meeting_rooms([[1, 10]]) == 1
    print("All tests passed!")
