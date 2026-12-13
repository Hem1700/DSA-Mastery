"""
Problem: Max Consecutive Ones III
Difficulty: Medium
Pattern: Variable sliding window + invariant counter
LeetCode: https://leetcode.com/problems/max-consecutive-ones-iii/

Given a binary array and integer k, return the maximum number of consecutive
1s if you can flip at most k zeros to 1s.

Example:
    Input:  nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
    Output: 6
    Explanation: flip the two zeros starting at index 5 and 10; longest run = 6.

Constraints:
    - 1 <= len(nums) <= 10^5
    - nums[i] in {0, 1}
    - 0 <= k <= len(nums)

Hints:
    1. Window invariant: at most k zeros inside.
    2. Expand right; if nums[right] == 0, increment zero_count.
    3. While zero_count > k, shrink from left (decrement zero_count on 0s).
    4. Track best window length.

This is a template problem — many "longest subarray with at most X of Y" are
    solved with the same skeleton.
"""
from typing import List


def longest_ones(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert longest_ones([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2) == 6
    assert longest_ones([0, 0, 1, 1, 1, 0, 0], 0) == 3
    assert longest_ones([0, 0, 0, 1], 4) == 4
    assert longest_ones([1, 1, 1, 1], 0) == 4
    print("All tests passed!")
