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
