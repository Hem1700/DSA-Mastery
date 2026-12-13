"""
Problem: Single Number
Difficulty: Easy
Pattern: XOR trick (bit manipulation on arrays)
LeetCode: https://leetcode.com/problems/single-number/

Every element appears TWICE except for ONE element which appears once.
Find that one. Must run in O(n) time and O(1) EXTRA space.

Example:
    [2, 2, 1]           -> 1
    [4, 1, 2, 1, 2]     -> 4

Constraints:
    - 1 <= len(nums) <= 3 * 10^4

Hints:
    1. The O(n) time with a hashmap is easy, but uses O(n) space. Needs to be O(1).
    2. Two identical numbers XORed = 0. Any number XORed with 0 = itself.
    3. XOR is commutative and associative. So XOR of the whole array = the lonely number.
    4. One line: `return reduce(xor, nums)` or a simple for loop.

Follow-ups:
    - What if every element appears THREE times except one? (Hint: bit counts mod 3.)
    - What if TWO elements appear once? (Hint: XOR all, then use the rightmost set bit to partition.)
"""
from typing import List


def single_number(nums: List[int]) -> int:
    seen = set()
    for x in nums:
        if x in seen:
            seen.discard(x)
        else:
            seen.add(x)
    return seen.pop()

            
        


            


if __name__ == "__main__":
    assert single_number([2, 2, 1]) == 1
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([1]) == 1
    assert single_number([-1, -1, -2]) == -2
    print("All tests passed!")
