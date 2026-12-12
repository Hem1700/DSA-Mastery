"""
Level 1 Solutions — Array Basics

Each solution: approach + code + complexity.
Try the problem FIRST. Only read the matching section when you're truly stuck or done.
"""
from typing import Tuple, List


# -----------------------------------------------------------------------------
# 01: Find Max and Min
# Approach: single pass, update both running min and max.
# Time: O(n), Space: O(1)
# -----------------------------------------------------------------------------
def find_max_and_min(nums: List[int]) -> Tuple[int, int]:
    mn = mx = nums[0]
    for x in nums[1:]:
        if x < mn:
            mn = x
        elif x > mx:
            mx = x
    return (mn, mx)

# Note: using elif is a tiny optimization — if x < mn, it can't be > mx (assuming mn <= mx invariant).
# Follow-up (fewer comparisons): process pairs. Compare the pair first (1 cmp),
# then the smaller against mn (1 cmp) and larger against mx (1 cmp) = 3 cmps per 2 elements,
# versus 2 per 1 element naively. Cuts total comparisons from 2n to ~1.5n.


# -----------------------------------------------------------------------------
# 02: Reverse In Place
# Approach: two pointers from opposite ends, swap.
# Time: O(n), Space: O(1)
# -----------------------------------------------------------------------------
def reverse_in_place(nums: List[int]) -> None:
    left, right = 0, len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


# -----------------------------------------------------------------------------
# 03: Check if Sorted
# Approach: compare adjacent pairs; early return on violation.
# Time: O(n), Space: O(1)
# -----------------------------------------------------------------------------
def is_sorted(nums: List[int]) -> bool:
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            return False
    return True


# -----------------------------------------------------------------------------
# 04: Remove Duplicates from Sorted Array
# Approach: slow/fast two pointers. slow = next write position.
# Time: O(n), Space: O(1)
# -----------------------------------------------------------------------------
def remove_duplicates(nums: List[int]) -> int:
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1


# -----------------------------------------------------------------------------
# 05: Rotate Array (right by k)
# Approach: three reversals. Elegant O(1) extra space.
# Time: O(n), Space: O(1)
# -----------------------------------------------------------------------------
def rotate(nums: List[int], k: int) -> None:
    n = len(nums)
    k %= n
    if k == 0:
        return

    def rev(lo: int, hi: int) -> None:
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1

    rev(0, n - 1)
    rev(0, k - 1)
    rev(k, n - 1)

# Proof sketch: a right-rotation by k sends index i to (i + k) % n.
# Reversing the whole array sends i -> n-1-i. Reversing [0..k-1] sends
# the first k back into their original relative order but moved to the end,
# and reversing [k..n-1] does the same for the last n-k. Net effect = rotation.
