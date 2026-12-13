"""
Problem: Sliding Window Maximum
Difficulty: Hard
Pattern: Monotonic deque
LeetCode: https://leetcode.com/problems/sliding-window-maximum/

Given an array and a window size k, return an array where the i-th element
is the max of nums[i..i+k-1]. Must run in O(n).

Example:
    nums = [1,3,-1,-3,5,3,6,7], k = 3 -> [3,3,5,5,6,7]

Constraints:
    - 1 <= len(nums) <= 10^5
    - 1 <= k <= len(nums)

Hints:
    1. Maintain a deque of INDICES whose values are a decreasing monotonic sequence.
    2. The front is the index of the current window maximum.
    3. On each i:
       - Pop indices from the BACK while their value < nums[i] (they can't be max anymore).
       - Append i.
       - Pop from the FRONT if it fell out of the window (front <= i - k).
       - Once i >= k-1, the front's value is the current max; record it.
"""
from collections import deque
from typing import List


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    # Your code here
    pass


if __name__ == "__main__":
    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert max_sliding_window([1], 1) == [1]
    assert max_sliding_window([1, -1], 1) == [1, -1]
    assert max_sliding_window([9, 11], 2) == [11]
    assert max_sliding_window([4, -2], 2) == [4]
    print("All tests passed!")
