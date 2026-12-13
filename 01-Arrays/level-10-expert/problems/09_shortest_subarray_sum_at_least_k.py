"""
Problem: Shortest Subarray with Sum At Least K
Difficulty: Hard
Pattern: Monotonic deque on prefix sums  (deals with NEGATIVE numbers — sliding window fails)
LeetCode: https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/

Given an integer array (may contain NEGATIVES) and an integer k, return the
length of the SHORTEST non-empty contiguous subarray with sum >= k. Return -1
if none.

Example:
    [1], k = 1          -> 1
    [1, 2], k = 4       -> -1
    [2, -1, 2], k = 3   -> 3
    [84, -37, 32, 40, 95], k = 167 -> 3

Constraints:
    - 1 <= len(nums) <= 10^5
    - -10^5 <= nums[i] <= 10^5

Why sliding window fails:
    With negatives, growing the window can DECREASE the sum, so you can't simply
    shrink from the left. Need a smarter structure.

Hints:
    1. Build prefix[] (length n+1).
    2. We seek i < j with prefix[j] - prefix[i] >= k and (j - i) minimized.
    3. Maintain a monotonic deque of indices into prefix, with prefix values strictly increasing.
    4. For each j:
       (a) While deque front's prefix satisfies prefix[j] - prefix[front] >= k, pop front and update best.
           (We'll never need it again because j - front only grows.)
       (b) While deque back's prefix >= prefix[j], pop back. (A later j paired with that back can't beat
           pairing with this j, since prefix[j] is smaller.)
       (c) Push j.
    5. Return best length or -1.

Key realization: both operations keep the deque monotonic AND each index pushed/popped at most once -> O(n).
"""
from collections import deque
from typing import List


def shortest_subarray(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert shortest_subarray([1], 1) == 1
    assert shortest_subarray([1, 2], 4) == -1
    assert shortest_subarray([2, -1, 2], 3) == 3
    assert shortest_subarray([84, -37, 32, 40, 95], 167) == 3
    assert shortest_subarray([17, 85, 93, -45, -21], 150) == 2
    print("All tests passed!")
