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


# 06: Permutation in String. O(len(s2)). Compare 26-arrays each slide.
def check_inclusion(s1: str, s2: str) -> bool:
    if len(s1) > len(s2):
        return False
    need = [0] * 26
    have = [0] * 26
    for c in s1:
        need[ord(c) - 97] += 1
    for i, c in enumerate(s2):
        have[ord(c) - 97] += 1
        if i >= len(s1):
            have[ord(s2[i - len(s1)]) - 97] -= 1
        if have == need:
            return True
    return False


# 07: Longest substring with at most K distinct. Variable window + dict.
def length_of_longest_substring_k_distinct(s: str, k: int) -> int:
    if k == 0:
        return 0
    counts: dict = {}
    left = 0
    best = 0
    for right, c in enumerate(s):
        counts[c] = counts.get(c, 0) + 1
        while len(counts) > k:
            lc = s[left]
            counts[lc] -= 1
            if counts[lc] == 0:
                del counts[lc]
            left += 1
        if right - left + 1 > best:
            best = right - left + 1
    return best


# 08: Max Consecutive Ones. O(n), O(1).
def find_max_consecutive_ones(nums: List[int]) -> int:
    cur = best = 0
    for x in nums:
        if x == 1:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    return best


# 09: Subarray Product Less Than K. O(n), O(1).
def num_subarray_product_less_than_k(nums: List[int], k: int) -> int:
    if k <= 1:
        return 0
    prod = 1
    left = 0
    count = 0
    for right, x in enumerate(nums):
        prod *= x
        while prod >= k:
            prod //= nums[left]
            left += 1
        count += right - left + 1
    return count


# 10: Find All Anagrams in String. O(len(s)) with 26-letter count match.
def find_anagrams(s: str, p: str) -> List[int]:
    if len(p) > len(s):
        return []
    need = [0] * 26
    have = [0] * 26
    for c in p:
        need[ord(c) - 97] += 1
    out: List[int] = []
    for i, c in enumerate(s):
        have[ord(c) - 97] += 1
        if i >= len(p):
            have[ord(s[i - len(p)]) - 97] -= 1
        if have == need:
            out.append(i - len(p) + 1)
    return out
