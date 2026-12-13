"""
Problem: Plus One
Difficulty: Easy
Pattern: Digit-by-digit carry
LeetCode: https://leetcode.com/problems/plus-one/

Given a non-negative integer represented as a list of digits (most significant
digit first, no leading zeros except for the number 0 itself), add one and
return the resulting digit list.

Example:
    [1, 2, 3]   -> [1, 2, 4]
    [9, 9]      -> [1, 0, 0]
    [0]         -> [1]

Constraints:
    - 1 <= len(digits) <= 100
    - 0 <= digits[i] <= 9

Hints:
    1. Walk from the LAST digit backward.
    2. Add 1, handle carry: if digit becomes 10, write 0 and carry to the next.
    3. If you finish the loop with a carry (all-9s case), prepend a 1.
"""
from typing import List


def plus_one(digits: List[int]) -> List[int]:
    num = int("".join(map(str, digits)))
    num += 1
    new_list = list(map(int, str(num))) 
    return new_list
    




if __name__ == "__main__":
    assert plus_one([1, 2, 3]) == [1, 2, 4]
    assert plus_one([9, 9]) == [1, 0, 0]
    assert plus_one([0]) == [1]
    assert plus_one([4, 3, 2, 1]) == [4, 3, 2, 2]
    assert plus_one([9]) == [1, 0]
    print("All tests passed!")
