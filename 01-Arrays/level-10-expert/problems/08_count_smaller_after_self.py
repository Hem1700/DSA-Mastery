"""
Problem: Count of Smaller Numbers After Self
Difficulty: Hard
Pattern: Merge sort with index tracking  (or BIT / segment tree)
LeetCode: https://leetcode.com/problems/count-of-smaller-numbers-after-self/

Given an integer array nums, return a NEW array counts where
    counts[i] = number of j > i with nums[j] < nums[i].

Example:
    [5, 2, 6, 1]  -> [2, 1, 1, 0]
        5 has 2 smaller to its right (2, 1)
        2 has 1 (1)
        6 has 1 (1)
        1 has 0

Constraints:
    - 1 <= len(nums) <= 10^5
    - -10^4 <= nums[i] <= 10^4

Hints (merge sort, O(n log n)):
    1. Pair each value with its ORIGINAL index: pairs = [(v, i) for i, v in enumerate(nums)].
    2. Modified merge sort on pairs. During the merge step, when a RIGHT-half element
       is smaller than a LEFT-half element, every remaining right-half element will also
       be smaller than EVERY remaining left-half element — but that's not quite how we
       accumulate; rather, when we pop a value from the LEFT half, the number of right
       values already popped equals the number of elements smaller than it to its original right.
    3. Accumulate into counts[index] at pop time.

Alternative (BIT): coordinate-compress values; walk right-to-left; for each v,
    counts[i] = BIT_query(rank(v) - 1), then BIT_update(rank(v), +1).
"""
from typing import List


def count_smaller(nums: List[int]) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    assert count_smaller([5, 2, 6, 1]) == [2, 1, 1, 0]
    assert count_smaller([-1]) == [0]
    assert count_smaller([-1, -1]) == [0, 0]
    assert count_smaller([2, 0, 1]) == [2, 0, 0]
    assert count_smaller([1, 9, 7, 8, 5]) == [0, 3, 1, 1, 0]
    print("All tests passed!")
