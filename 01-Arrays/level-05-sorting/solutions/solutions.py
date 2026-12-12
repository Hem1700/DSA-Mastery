"""Level 5 Solutions — Sorting-based Patterns."""
from functools import cmp_to_key
from typing import List


# 01: Sort Colors (Dutch flag). O(n) time, O(1) space.
def sort_colors(nums: List[int]) -> None:
    lo, mid, hi = 0, 0, len(nums) - 1
    while mid <= hi:
        if nums[mid] == 0:
            nums[lo], nums[mid] = nums[mid], nums[lo]
            lo += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:  # nums[mid] == 2
            nums[mid], nums[hi] = nums[hi], nums[mid]
            hi -= 1
            # don't advance mid; the swapped-in value is unexamined


# 02: First Missing Positive. O(n) time, O(1) space via cyclic sort.
def first_missing_positive(nums: List[int]) -> int:
    n = len(nums)
    i = 0
    while i < n:
        v = nums[i]
        if 1 <= v <= n and nums[v - 1] != v:
            nums[i], nums[v - 1] = nums[v - 1], nums[i]
        else:
            i += 1
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    return n + 1


# 03: Find duplicates via index marking (negation). O(n) time, O(1) extra.
def find_duplicates(nums: List[int]) -> List[int]:
    out = []
    for x in nums:
        idx = abs(x) - 1
        if nums[idx] < 0:
            out.append(idx + 1)
        else:
            nums[idx] = -nums[idx]
    return out


# 04: H-Index via sort. O(n log n). Counting-sort variant would be O(n).
def h_index(citations: List[int]) -> int:
    citations.sort(reverse=True)
    h = 0
    for i, c in enumerate(citations):
        if c >= i + 1:
            h = i + 1
        else:
            break
    return h


# 05: Largest Number. O(n log n * L) where L is avg string length.
def largest_number(nums: List[int]) -> str:
    strs = [str(n) for n in nums]
    def cmp(a: str, b: str) -> int:
        if a + b > b + a:
            return -1
        if a + b < b + a:
            return 1
        return 0
    strs.sort(key=cmp_to_key(cmp))
    out = "".join(strs)
    return "0" if out[0] == "0" else out
