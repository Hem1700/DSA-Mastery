"""Level 10 Solutions — Expert / Interview Killers."""
import bisect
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


# 06: Candy. Two-pass greedy. O(n), O(n).
def candy(ratings: List[int]) -> int:
    n = len(ratings)
    c = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            c[i] = c[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1] and c[i] <= c[i + 1]:
            c[i] = c[i + 1] + 1
    return sum(c)


# 07: Max Sum of 3 Non-Overlapping Subarrays. Prefix + left/right best. O(n).
def max_sum_of_three_subarrays(nums: List[int], k: int) -> List[int]:
    n = len(nums)
    # window sums of length k
    s = [0] * (n - k + 1)
    cur = sum(nums[:k])
    s[0] = cur
    for i in range(1, n - k + 1):
        cur += nums[i + k - 1] - nums[i - 1]
        s[i] = cur
    # left[i]: index in [0..i] with max window sum (lex smallest on ties)
    L = len(s)
    left = [0] * L
    best = 0
    for i in range(L):
        if s[i] > s[best]:
            best = i
        left[i] = best
    # right[i]: index in [i..L-1] with max window sum (lex smallest on ties -> strict >)
    right = [0] * L
    best = L - 1
    for i in range(L - 1, -1, -1):
        if s[i] >= s[best]:
            best = i
        right[i] = best
    # middle in [k .. L-1-k]
    out = [0, 0, 0]
    best_sum = -1
    for m in range(k, L - k):
        li = left[m - k]
        ri = right[m + k]
        total = s[li] + s[m] + s[ri]
        if total > best_sum:
            best_sum = total
            out = [li, m, ri]
    return out


# 08: Count of Smaller After Self. Merge sort with index tracking. O(n log n).
def count_smaller(nums: List[int]) -> List[int]:
    n = len(nums)
    counts = [0] * n
    indices = list(range(n))

    def merge_sort(arr: List[int]) -> List[int]:
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = merge_sort(arr[:mid])
        right = merge_sort(arr[mid:])
        merged: List[int] = []
        i = j = 0
        right_smaller = 0
        while i < len(left) and j < len(right):
            if nums[right[j]] < nums[left[i]]:
                merged.append(right[j])
                j += 1
                right_smaller += 1
            else:
                counts[left[i]] += right_smaller
                merged.append(left[i])
                i += 1
        while i < len(left):
            counts[left[i]] += right_smaller
            merged.append(left[i])
            i += 1
        while j < len(right):
            merged.append(right[j])
            j += 1
        return merged

    merge_sort(indices)
    return counts


# 09: Shortest Subarray Sum At Least K. Monotonic deque on prefix sums. O(n).
from collections import deque as _deque
def shortest_subarray(nums: List[int], k: int) -> int:
    n = len(nums)
    prefix = [0] * (n + 1)
    for i, x in enumerate(nums):
        prefix[i + 1] = prefix[i] + x
    dq: _deque = _deque()
    best = n + 1
    for j in range(n + 1):
        while dq and prefix[j] - prefix[dq[0]] >= k:
            best = min(best, j - dq.popleft())
        while dq and prefix[dq[-1]] >= prefix[j]:
            dq.pop()
        dq.append(j)
    return best if best <= n else -1


# 10: Russian Doll Envelopes. Sort trick + LIS. O(n log n).
def max_envelopes(envelopes: List[List[int]]) -> int:
    envelopes.sort(key=lambda x: (x[0], -x[1]))
    tails: List[int] = []
    for _, h in envelopes:
        i = bisect.bisect_left(tails, h)
        if i == len(tails):
            tails.append(h)
        else:
            tails[i] = h
    return len(tails)
