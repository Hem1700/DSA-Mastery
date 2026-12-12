"""Level 10 Solutions — Expert / Interview Killers."""
from collections import deque
from typing import List


# 01: Trapping Rain Water, two pointers. O(n), O(1).
def trap(h: List[int]) -> int:
    if not h:
        return 0
    lo, hi = 0, len(h) - 1
    lmax = rmax = 0
    water = 0
    while lo < hi:
        if h[lo] < h[hi]:
            if h[lo] >= lmax:
                lmax = h[lo]
            else:
                water += lmax - h[lo]
            lo += 1
        else:
            if h[hi] >= rmax:
                rmax = h[hi]
            else:
                water += rmax - h[hi]
            hi -= 1
    return water


# 02: Largest Rectangle in Histogram, monotonic stack. O(n).
def largest_rectangle_area(heights: List[int]) -> int:
    stack: List[int] = []           # indices, values monotonic non-decreasing
    best = 0
    for i, h in enumerate(heights + [0]):      # sentinel flushes the stack
        while stack and heights[stack[-1]] > h:
            top = stack.pop()
            left = stack[-1] if stack else -1
            width = i - left - 1
            area = heights[top] * width
            if area > best:
                best = area
        stack.append(i)
    return best


# 03: Sliding Window Maximum, monotonic deque. O(n).
def max_sliding_window(nums: List[int], k: int) -> List[int]:
    dq: deque = deque()                    # indices, values strictly decreasing
    out: List[int] = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] < x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out


# 04: Median of two sorted arrays, binary search on partition. O(log(min(m, n))).
def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    m, n = len(nums1), len(nums2)
    half = (m + n + 1) // 2
    lo, hi = 0, m
    INF = float("inf")
    while lo <= hi:
        i = (lo + hi) // 2
        j = half - i
        l1 = nums1[i - 1] if i > 0 else -INF
        r1 = nums1[i] if i < m else INF
        l2 = nums2[j - 1] if j > 0 else -INF
        r2 = nums2[j] if j < n else INF
        if l1 <= r2 and l2 <= r1:
            if (m + n) % 2:
                return float(max(l1, l2))
            return (max(l1, l2) + min(r1, r2)) / 2.0
        if l1 > r2:
            hi = i - 1
        else:
            lo = i + 1
    return 0.0  # unreachable with valid inputs


# 05: Maximal Rectangle. Reuse histogram trick. O(m * n).
def maximal_rectangle(matrix: List[List[str]]) -> int:
    if not matrix or not matrix[0]:
        return 0
    cols = len(matrix[0])
    heights = [0] * cols
    best = 0
    for row in matrix:
        for j in range(cols):
            heights[j] = heights[j] + 1 if row[j] == "1" else 0
        best = max(best, largest_rectangle_area(heights))
    return best
