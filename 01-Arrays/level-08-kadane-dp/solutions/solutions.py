"""Level 8 Solutions — Kadane & Linear DP."""
import bisect
from typing import List


# 01: Kadane's max subarray. O(n), O(1).
def max_subarray(nums: List[int]) -> int:
    cur = best = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        if cur > best:
            best = cur
    return best


# 02: Max product subarray. O(n), O(1). Track max AND min because negatives flip.
def max_product(nums: List[int]) -> int:
    cur_max = cur_min = best = nums[0]
    for x in nums[1:]:
        if x < 0:
            cur_max, cur_min = cur_min, cur_max
        cur_max = max(x, cur_max * x)
        cur_min = min(x, cur_min * x)
        if cur_max > best:
            best = cur_max
    return best


# 03: Jump Game, greedy. O(n), O(1).
def can_jump(nums: List[int]) -> bool:
    farthest = 0
    n = len(nums)
    for i in range(n):
        if i > farthest:
            return False
        if i + nums[i] > farthest:
            farthest = i + nums[i]
        if farthest >= n - 1:
            return True
    return True


# 04: House Robber. O(n), O(1).
def rob(nums: List[int]) -> int:
    prev2 = prev1 = 0
    for x in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + x)
    return prev1


# 05: LIS, patience sort. O(n log n).
def length_of_LIS(nums: List[int]) -> int:
    tails: List[int] = []
    for x in nums:
        i = bisect.bisect_left(tails, x)       # first tail >= x
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)
