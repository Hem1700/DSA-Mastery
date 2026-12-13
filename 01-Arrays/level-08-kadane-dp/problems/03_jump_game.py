"""
Problem: Jump Game
Difficulty: Medium
Pattern: Greedy / DP on reachability
LeetCode: https://leetcode.com/problems/jump-game/

Given a non-negative integer array nums. You start at index 0.
nums[i] = the maximum jump length from that index.
Return True iff you can reach the LAST index.

Example:
    [2, 3, 1, 1, 4] -> True   (2 -> 3 -> last)
    [3, 2, 1, 0, 4] -> False  (stuck at index 3)

Constraints:
    - 1 <= len(nums) <= 10^4

Hints (greedy, O(n)):
    1. Track the farthest index reachable so far.
    2. Iterate i from 0 to n-1. If i > farthest, you can't even get here -> False.
    3. Update farthest = max(farthest, i + nums[i]).
    4. If farthest >= n-1, return True.

Follow-up (Jump Game II): return the MINIMUM number of jumps to reach the end.
    (BFS-style: track current "jump horizon" and update on arrival.)
"""
from typing import List


def can_jump(nums: List[int]) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert can_jump([3, 2, 1, 0, 4]) is False
    assert can_jump([0]) is True                  # already at the last index
    assert can_jump([1, 0, 1, 0]) is False
    assert can_jump([2, 0, 0]) is True
    print("All tests passed!")
