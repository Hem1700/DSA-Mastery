"""Level 4 Solutions — Prefix Sum."""
from typing import List


# 01: Running sum. O(n) time, O(1) extra (in place) or O(n) if returning new.
def running_sum(nums: List[int]) -> List[int]:
    out = nums[:]
    for i in range(1, len(out)):
        out[i] += out[i - 1]
    return out


# 02: Pivot index. O(n) time, O(1) space.
def pivot_index(nums: List[int]) -> int:
    total = sum(nums)
    left = 0
    for i, x in enumerate(nums):
        right = total - left - x
        if left == right:
            return i
        left += x
    return -1


# 03: Subarray sum equals k. O(n) time, O(n) space.
# The empty-prefix trick (seen={0: 1}) counts subarrays that start at index 0.
def subarray_sum(nums: List[int], k: int) -> int:
    seen = {0: 1}
    prefix = 0
    count = 0
    for x in nums:
        prefix += x
        count += seen.get(prefix - k, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
    return count


# 04: Product of array except self. O(n) time, O(1) extra (output doesn't count).
def product_except_self(nums: List[int]) -> List[int]:
    n = len(nums)
    out = [1] * n
    # Pass 1: out[i] = product of everything to the left
    for i in range(1, n):
        out[i] = out[i - 1] * nums[i - 1]
    # Pass 2: multiply by running suffix product
    suffix = 1
    for i in range(n - 1, -1, -1):
        out[i] *= suffix
        suffix *= nums[i]
    return out


# 05: Range Sum Query - Immutable. Precompute once, O(1) per query.
class NumArray:
    def __init__(self, nums: List[int]):
        self.prefix = [0] * (len(nums) + 1)
        for i, x in enumerate(nums):
            self.prefix[i + 1] = self.prefix[i] + x

    def sum_range(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]


# 06: Continuous Subarray Sum. O(n), O(min(n, k)) space.
def check_subarray_sum(nums: List[int], k: int) -> bool:
    first_seen = {0: -1}
    prefix = 0
    for i, x in enumerate(nums):
        prefix += x
        r = prefix % k
        if r in first_seen:
            if i - first_seen[r] >= 2:
                return True
        else:
            first_seen[r] = i      # store earliest
    return False


# 07: Contiguous Array. O(n), O(n) space.
def find_max_length(nums: List[int]) -> int:
    first_seen = {0: -1}
    balance = 0
    best = 0
    for i, x in enumerate(nums):
        balance += 1 if x == 1 else -1
        if balance in first_seen:
            best = max(best, i - first_seen[balance])
        else:
            first_seen[balance] = i
    return best


# 08: Subarray Sums Divisible by K. O(n), O(k) space.
def subarrays_div_by_k(nums: List[int], k: int) -> int:
    seen = {0: 1}
    prefix = 0
    count = 0
    for x in nums:
        prefix += x
        r = prefix % k            # Python's % is always >= 0 even with negative dividends
        count += seen.get(r, 0)
        seen[r] = seen.get(r, 0) + 1
    return count


# 09: Minimum Start Value. One pass to find min prefix.
def min_start_value(nums: List[int]) -> int:
    prefix = 0
    min_prefix = 0
    for x in nums:
        prefix += x
        if prefix < min_prefix:
            min_prefix = prefix
    return max(1, 1 - min_prefix)


# 10: Range Sum Query 2D - Immutable. O(mn) preprocess, O(1) query.
class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        m, n = len(matrix), len(matrix[0])
        self.P = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += matrix[i][j]
                self.P[i + 1][j + 1] = self.P[i][j + 1] + row_sum

    def sum_region(self, r1: int, c1: int, r2: int, c2: int) -> int:
        P = self.P
        return P[r2 + 1][c2 + 1] - P[r1][c2 + 1] - P[r2 + 1][c1] + P[r1][c1]
