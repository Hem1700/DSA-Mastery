"""
Problem: Rotate Array
Difficulty: Easy (but the O(1)-space solution is clever)
Pattern: In-place manipulation via reversal
LeetCode: https://leetcode.com/problems/rotate-array/

Rotate the array to the RIGHT by k steps, in-place.

Example:
    Input:  nums = [1,2,3,4,5,6,7], k = 3
    Output: nums = [5,6,7,1,2,3,4]

Constraints:
    - 1 <= len(nums) <= 10^5
    - 0 <= k <= 10^5

Hints:
    1. The easy way: slice a new array. But that uses O(n) extra space. Can you do O(1)?
    2. First, normalize: k %= len(nums).
    3. The three-reversal trick:
       - Reverse the whole array.
       - Reverse the first k elements.
       - Reverse the rest.
       Example: [1,2,3,4,5,6,7] k=3
         full reverse: [7,6,5,4,3,2,1]
         reverse [0..k): [5,6,7, 4,3,2,1]
         reverse [k..n): [5,6,7, 1,2,3,4]  <- answer

Follow-up: Can you prove why three reversals produce a rotation?
"""
from typing import List


def rotate(nums: List[int], k: int) -> None:
    n = len(nums)
    # for O(1) reverse the array ?? 
    # need mod so that we don't run out of bounds
    k = k % n
    l , r = 0 , n-1
    while l<r:
        nums[l] , nums [r] = nums[r] , nums[l]
        l , r = l+1 , r-1
    l , r = 0 , k-1
    while l<r:
        nums[l] , nums [r] = nums[r] , nums[l]
        l , r = l+1 , r-1
    l , r = k , n-1
    while l<r:
        nums[l] , nums [r] = nums[r] , nums[l]
        l , r = l+1 , r-1
        
if __name__ == "__main__":
    a = [1, 2, 3, 4, 5, 6, 7]
    rotate(a, 3)
    assert a == [5, 6, 7, 1, 2, 3, 4], a

    b = [1, 2]
    rotate(b, 3)   # k > n, should rotate by 3 % 2 = 1
    assert b == [2, 1], b

    c = [1, 2, 3]
    rotate(c, 0)
    assert c == [1, 2, 3], c

    d = [-1, -100, 3, 99]
    rotate(d, 2)
    assert d == [3, 99, -1, -100], d

    print("All tests passed!")
