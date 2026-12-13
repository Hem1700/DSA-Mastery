"""
Problem: Contiguous Array
Difficulty: Medium
Pattern: Prefix "balance" (+1/-1) + hashmap of first-seen index
LeetCode: https://leetcode.com/problems/contiguous-array/

Given a binary array, find the maximum length of a contiguous subarray with
an EQUAL NUMBER of 0s and 1s.

Example:
    [0, 1]           -> 2   ([0, 1])
    [0, 1, 0]        -> 2   ([0, 1] or [1, 0])
    [0, 1, 1, 0, 1, 1, 1, 0] -> 6

Constraints:
    - 1 <= len(nums) <= 10^5

Hints:
    1. Replace every 0 with -1. Then "equal zeros and ones" means SUM 0.
    2. That reduces to: longest subarray with sum 0.
    3. Walk nums maintaining prefix sum. If the same prefix sum appears at
       indices i < j, then nums[i+1..j] sums to 0.
    4. Hashmap: prefix_sum -> FIRST index seen. Seed {0: -1}.
    5. Track max (j - first_index) over all matches.
"""
from typing import List


def find_max_length(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert find_max_length([0, 1]) == 2
    assert find_max_length([0, 1, 0]) == 2
    assert find_max_length([0, 1, 1, 0, 1, 1, 1, 0]) == 6
    assert find_max_length([0, 0, 0]) == 0
    assert find_max_length([1]) == 0
    assert find_max_length([0, 1, 0, 1]) == 4
    print("All tests passed!")
