"""
Problem: 3Sum
Difficulty: Medium
Pattern: Sort + fix one + two pointers
LeetCode: https://leetcode.com/problems/3sum/

Given an integer array nums, return all UNIQUE triplets [a, b, c] such that
a + b + c == 0. No duplicate triplets.

Example:
    Input:  [-1, 0, 1, 2, -1, -4]
    Output: [[-1, -1, 2], [-1, 0, 1]]

Constraints:
    - 3 <= len(nums) <= 3000
    - -10^5 <= nums[i] <= 10^5

Hints:
    1. Sort the array first. This makes dedup trivial.
    2. Loop i from 0 to n-3. Skip duplicate i values.
    3. For each i, two-pointer the rest (left=i+1, right=n-1) looking for
       sum == -nums[i].
    4. When you find a triplet, skip duplicate left and right values.
"""
from typing import List


def three_sum(nums: List[int]) -> List[List[int]]:
    nums = sorted(nums)
    n = len(nums)
    res = []
    for i in range(n-2):
        left = i + 1
        right = n-1
        if i > 0 and nums[i] == nums[i-1]:
            continue
        elif nums[i] > 0:
            break
        else:
            while left < right:
                s = nums[i] + nums[left] + nums[right]
                if s< 0:
                    left +=1
                elif s>0:
                    right-=1
                else:
                    res.append([nums[i], nums[left], nums[right]])
                    right -=1
                    left +=1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
    return res






if __name__ == "__main__":
    def canon(xss):
        return sorted(sorted(x) for x in xss)

    assert canon(three_sum([-1, 0, 1, 2, -1, -4])) == canon([[-1, -1, 2], [-1, 0, 1]])
    assert three_sum([0, 1, 1]) == []
    assert canon(three_sum([0, 0, 0])) == canon([[0, 0, 0]])
    assert canon(three_sum([0, 0, 0, 0])) == canon([[0, 0, 0]])
    print("All tests passed!")
