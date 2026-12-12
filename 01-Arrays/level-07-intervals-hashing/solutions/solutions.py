"""Level 7 Solutions — Intervals & Hashing."""
import heapq
from collections import defaultdict
from typing import List


# 01: Merge intervals. O(n log n).
def merge(intervals: List[List[int]]) -> List[List[int]]:
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])
    out = [intervals[0][:]]
    for s, e in intervals[1:]:
        if s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


# 02: Insert interval. O(n).
def insert(intervals: List[List[int]], new: List[int]) -> List[List[int]]:
    out = []
    i, n = 0, len(intervals)
    # Phase 1: intervals strictly before new
    while i < n and intervals[i][1] < new[0]:
        out.append(intervals[i])
        i += 1
    # Phase 2: merge overlapping
    while i < n and intervals[i][0] <= new[1]:
        new = [min(new[0], intervals[i][0]), max(new[1], intervals[i][1])]
        i += 1
    out.append(new)
    # Phase 3: rest
    while i < n:
        out.append(intervals[i])
        i += 1
    return out


# 03: Meeting Rooms II. O(n log n) via min-heap of end times.
def min_meeting_rooms(intervals: List[List[int]]) -> int:
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[0])
    heap: list = []                       # end times currently in use
    for s, e in intervals:
        if heap and heap[0] <= s:
            heapq.heappop(heap)           # a room frees up before this starts
        heapq.heappush(heap, e)
    return len(heap)


# 04: Longest consecutive sequence. O(n).
def longest_consecutive(nums: List[int]) -> int:
    s = set(nums)
    best = 0
    for x in s:
        if x - 1 in s:
            continue                      # not a start of a run
        length = 1
        while x + length in s:
            length += 1
        if length > best:
            best = length
    return best


# 05: Group anagrams. O(n * L log L) with sorted-string key.
def group_anagrams(strs: List[str]) -> List[List[str]]:
    groups: dict = defaultdict(list)
    for s in strs:
        groups["".join(sorted(s))].append(s)
    return list(groups.values())
