"""
Problem: Longest Consecutive Sequence
Difficulty: Medium (feels hard the first time)
Pattern: HashSet + start-of-run trick
LeetCode: https://leetcode.com/problems/longest-consecutive-sequence/

Given an unsorted array of integers, return the length of the longest
consecutive elements sequence. O(n) required.

Example:
    [100, 4, 200, 1, 3, 2]  -> 4   (sequence: 1,2,3,4)
    [0,3,7,2,5,8,4,6,0,1]   -> 9

Constraints:
    - 0 <= len(nums) <= 10^5

Hints:
    1. Sorting is O(n log n). We want O(n). So use a HashSet.
    2. For each number, DON'T walk sequences starting from arbitrary numbers,
       or you'll do O(n) per start.
    3. Trick: only start walking from the sequence START. That means a number x
       is a start iff (x - 1) is NOT in the set.
    4. From a start, walk x+1, x+2, ... counting. Each number is visited at most twice.
"""
from typing import List


def longest_consecutive(nums: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert longest_consecutive([]) == 0
    assert longest_consecutive([1]) == 1
    assert longest_consecutive([1, 2, 0, 1]) == 3
    print("All tests passed!")
