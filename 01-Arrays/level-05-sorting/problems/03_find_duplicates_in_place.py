"""
Problem: Find All Duplicates in Array
Difficulty: Medium
Pattern: Index marking (negation)
LeetCode: https://leetcode.com/problems/find-all-duplicates-in-an-array/

Given an integer array nums of length n where all nums[i] are in [1, n],
return all elements that appear TWICE.

Must run in O(n) time and use O(1) EXTRA space (the output doesn't count).

Example:
    Input:  [4,3,2,7,8,2,3,1]
    Output: [2, 3]   (order doesn't matter)

Constraints:
    - 1 <= len(nums) <= 10^5

Hints:
    1. Each value v is in [1, n], so you can map it to index v-1.
    2. First time you see v, negate nums[v-1] to mark "seen".
    3. If nums[v-1] is already negative, you've seen v before -> duplicate.
    4. Use abs(nums[i]) when reading, since you flip signs.
"""
from typing import List


def find_duplicates(nums: List[int]) -> List[int]:
    # Your code here (you may modify nums)
    pass


if __name__ == "__main__":
    assert sorted(find_duplicates([4, 3, 2, 7, 8, 2, 3, 1])) == [2, 3]
    assert find_duplicates([1, 1, 2]) == [1]
    assert find_duplicates([1]) == []
    assert sorted(find_duplicates([1, 2, 3, 4, 5, 1, 2, 3, 4, 5])) == [1, 2, 3, 4, 5]
    print("All tests passed!")
