"""
Problem: Missing Number
Difficulty: Easy
Pattern: Math (Gauss sum) or XOR
LeetCode: https://leetcode.com/problems/missing-number/

Given an array containing n DISTINCT numbers from the range [0, n], return
the one number in that range missing from the array.

Example:
    [3, 0, 1]           -> 2
    [0, 1]              -> 2
    [9, 6, 4, 2, 3, 5, 7, 0, 1] -> 8

Constraints:
    - 1 <= n <= 10^4
    - 0 <= nums[i] <= n, all distinct.

Hints:
    - Approach 1 (math): the sum of 0..n is n*(n+1)/2. Missing = expected - actual.
    - Approach 2 (XOR): xor 0..n with all of nums; the missing value remains.
    - Both are O(n) time, O(1) space. The math one is simpler; the XOR one avoids
      any theoretical overflow concern in other languages.
"""
from typing import List


def missing_number(nums: List[int]) -> int:
    nums = sorted(nums)
    n = len(nums)
    low , high = 0 , n 
    while low < high:
        mid = (low+high)//2
        if nums[mid] != mid:
            high = mid
        else:
            low = mid+1
    return low

        


    

if __name__ == "__main__":
    assert missing_number([3, 0, 1]) == 2
    assert missing_number([0, 1]) == 2
    assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    assert missing_number([0]) == 1
    assert missing_number([1]) == 0
    print("All tests passed!")
