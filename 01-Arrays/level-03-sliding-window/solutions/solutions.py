"""Level 3 Solutions — Sliding Window."""
from typing import List


# 01: Max sum subarray of size k. O(n) time, O(1) space.
def max_sum_subarray_k(nums: List[int], k: int) -> int:
    s = sum(nums[:k])
    best = s
    for i in range(k, len(nums)):
        s += nums[i] - nums[i - k]
        if s > best:
            best = s
    return best


# 02: Longest substring without repeating chars. O(n) time, O(min(n, alphabet)) space.
def length_of_longest_substring(s: str) -> int:
    last = {}
    left = 0
    best = 0
    for right, c in enumerate(s):
        if c in last and last[c] >= left:
            left = last[c] + 1
        last[c] = right
        if right - left + 1 > best:
            best = right - left + 1
    return best


# 03: Max consecutive ones after k flips. O(n) time, O(1) space.
def longest_ones(nums: List[int], k: int) -> int:
    left = 0
    zeros = 0
    best = 0
    for right, x in enumerate(nums):
        if x == 0:
            zeros += 1
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        if right - left + 1 > best:
            best = right - left + 1
    return best


# 04: Fruit into baskets. O(n) time, O(1) space (map has at most 3 keys).
def total_fruit(fruits: List[int]) -> int:
    counts: dict = {}
    left = 0
    best = 0
    for right, f in enumerate(fruits):
        counts[f] = counts.get(f, 0) + 1
        while len(counts) > 2:
            fl = fruits[left]
            counts[fl] -= 1
            if counts[fl] == 0:
                del counts[fl]
            left += 1
        if right - left + 1 > best:
            best = right - left + 1
    return best


# 05: Minimum size subarray sum. O(n) time, O(1) space. Requires nums[i] > 0.
def min_subarray_len(target: int, nums: List[int]) -> int:
    left = 0
    cur = 0
    best = float("inf")
    for right, x in enumerate(nums):
        cur += x
        while cur >= target:
            length = right - left + 1
            if length < best:
                best = length
            cur -= nums[left]
            left += 1
    return 0 if best == float("inf") else best
