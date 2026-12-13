"""Level 6 Solutions — Binary Search."""
import math
from typing import List


# 01: Classic binary search. O(log n).
def search(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# 02: Search in rotated sorted array. O(log n).
def search_rotated(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:            # left half sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                                 # right half sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


# 03: Find peak element. O(log n). Works even though input isn't fully sorted.
def find_peak_element(nums: List[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[mid + 1]:
            hi = mid              # peak is at mid or to the left
        else:
            lo = mid + 1          # peak is strictly to the right
    return lo


# 04: Find first and last position. O(log n).
def search_range(nums: List[int], target: int) -> List[int]:
    def lower_bound(t: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < t:
                lo = mid + 1
            else:
                hi = mid
        return lo

    first = lower_bound(target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    last = lower_bound(target + 1) - 1
    return [first, last]


# 05: Koko eating bananas. Binary search on the answer. O(n log max(piles)).
def min_eating_speed(piles: List[int], h: int) -> int:
    def hours_at(k: int) -> int:
        return sum((p + k - 1) // k for p in piles)

    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if hours_at(mid) <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo


# 06: Find Minimum in Rotated Sorted Array. O(log n).
def find_min(nums: List[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]


# 07: Search Insert Position. lower_bound.
def search_insert(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


# 08: Sqrt(x), integer part. O(log x).
def my_sqrt(x: int) -> int:
    if x < 2:
        return x
    lo, hi = 1, x // 2 + 1
    while lo < hi:
        mid = (lo + hi + 1) // 2        # upper mid so lo moves forward
        if mid * mid <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo


# 09: Valid Perfect Square. O(log n).
def is_perfect_square(num: int) -> bool:
    lo, hi = 1, num
    while lo <= hi:
        mid = (lo + hi) // 2
        sq = mid * mid
        if sq == num:
            return True
        if sq < num:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


# 10: Capacity to Ship Packages. Binary search on answer. O(n log sum).
def ship_within_days(weights: List[int], days: int) -> int:
    def feasible(cap: int) -> bool:
        used = 1
        cur = 0
        for w in weights:
            if cur + w > cap:
                used += 1
                cur = 0
            cur += w
        return used <= days

    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
