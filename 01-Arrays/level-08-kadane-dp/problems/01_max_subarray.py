"""
Problem: Maximum Subarray (Kadane's Algorithm)
Difficulty: Medium (but canonical)
Pattern: Kadane's — "extend or restart"
LeetCode: https://leetcode.com/problems/maximum-subarray/

Find the contiguous subarray with the largest sum. Return its sum.

Example:
    [-2, 1, -3, 4, -1, 2, 1, -5, 4]  -> 6     (subarray [4, -1, 2, 1])
    [1]                                -> 1
    [5, 4, -1, 7, 8]                   -> 23

Constraints:
    - 1 <= len(nums) <= 10^5

Hints:
    1. At each i, two choices:
       (a) extend the current subarray -> cur + nums[i]
       (b) start fresh from here        -> nums[i]
       Take max of (a) and (b).
    2. Track global best along the way.
    3. This is O(n), O(1) space, and the clearest 5 lines in all of algorithms.

Follow-up: Can you also return the START and END indices? (Track where "restart" happens.)
"""
from typing import List


def max_subarray(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([1]) == 1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    assert max_subarray([-1]) == -1
    assert max_subarray([-2, -1]) == -1
    print("All tests passed!")
