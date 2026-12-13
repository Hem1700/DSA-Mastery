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


# 06: Two Sum. O(n), O(n). The foundational hashmap problem.
def two_sum(nums: List[int], target: int) -> List[int]:
    seen: dict = {}
    for i, x in enumerate(nums):
        c = target - x
        if c in seen:
            return [seen[c], i]
        seen[x] = i
    return []


# 07: Non-overlapping Intervals. Sort by END, greedy keep. O(n log n).
def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    last_end = float("-inf")
    kept = 0
    for s, e in intervals:
        if s >= last_end:
            kept += 1
            last_end = e
    return len(intervals) - kept


# 08: Minimum Arrows. Sort by end, shoot at each "new" end. O(n log n).
def find_min_arrow_shots(points: List[List[int]]) -> int:
    if not points:
        return 0
    points.sort(key=lambda p: p[1])
    arrows = 1
    cur = points[0][1]
    for s, e in points[1:]:
        if s > cur:              # strictly past the current arrow
            arrows += 1
            cur = e
    return arrows


# 09: Interval List Intersections. Two-pointer merge. O(m + n).
def interval_intersection(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    i = j = 0
    out: List[List[int]] = []
    while i < len(A) and j < len(B):
        lo = max(A[i][0], B[j][0])
        hi = min(A[i][1], B[j][1])
        if lo <= hi:
            out.append([lo, hi])
        if A[i][1] < B[j][1]:
            i += 1
        else:
            j += 1
    return out


# 10: Car Pooling. Sweep with a diff array. O(n + C).
def car_pooling(trips: List[List[int]], capacity: int) -> bool:
    delta = [0] * 1001
    for p, s, e in trips:
        delta[s] += p
        delta[e] -= p
    cur = 0
    for d in delta:
        cur += d
        if cur > capacity:
            return False
    return True
