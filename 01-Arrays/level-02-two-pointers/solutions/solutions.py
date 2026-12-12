"""Level 2 Solutions — Two Pointers."""
from typing import List


# 01: Two Sum II - Sorted. O(n) time, O(1) space.
def two_sum_sorted(nums: List[int], target: int) -> List[int]:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        s = nums[lo] + nums[hi]
        if s == target:
            return [lo + 1, hi + 1]
        if s < target:
            lo += 1
        else:
            hi -= 1
    return []  # per spec, unreachable


# 02: 3Sum. O(n^2) time, O(1) extra.
def three_sum(nums: List[int]) -> List[List[int]]:
    nums = sorted(nums)
    n = len(nums)
    out = []
    for i in range(n - 2):
        if nums[i] > 0:
            break                              # all remaining are positive
        if i > 0 and nums[i] == nums[i - 1]:
            continue                           # skip dup anchor
        lo, hi = i + 1, n - 1
        need = -nums[i]
        while lo < hi:
            s = nums[lo] + nums[hi]
            if s == need:
                out.append([nums[i], nums[lo], nums[hi]])
                lo += 1
                hi -= 1
                while lo < hi and nums[lo] == nums[lo - 1]:
                    lo += 1
                while lo < hi and nums[hi] == nums[hi + 1]:
                    hi -= 1
            elif s < need:
                lo += 1
            else:
                hi -= 1
    return out


# 03: Container With Most Water. O(n) time, O(1) space.
# Greedy argument: moving the taller line can never improve the area because
# min(h[l], h[r]) is already capped by the shorter one.
def max_area(h: List[int]) -> int:
    lo, hi = 0, len(h) - 1
    best = 0
    while lo < hi:
        area = min(h[lo], h[hi]) * (hi - lo)
        if area > best:
            best = area
        if h[lo] < h[hi]:
            lo += 1
        else:
            hi -= 1
    return best


# 04: Move Zeroes. O(n) time, O(1) space, each element touched at most twice.
def move_zeroes(nums: List[int]) -> None:
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1


# 05: Merge Sorted Array. O(m+n) time, O(1) extra.
# Fill from the back so we never overwrite unread data.
def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    i, j, k = m - 1, n - 1, m + n - 1
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1
