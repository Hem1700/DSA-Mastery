"""
Problem: Fruit Into Baskets
Difficulty: Medium
Pattern: Longest subarray with at most K distinct values (K=2)
LeetCode: https://leetcode.com/problems/fruit-into-baskets/

You have an array fruits where fruits[i] is the type of fruit at tree i.
You have 2 baskets, each holding ONE type of fruit, unlimited quantity.
Starting from some tree, pick one fruit per tree moving right; you stop
when you'd need a third basket. Return the max number of fruits you can pick.

Reformulated: longest contiguous subarray containing at most 2 distinct values.

Example:
    Input:  [1, 2, 1]        -> 3
    Input:  [0, 1, 2, 2]     -> 3
    Input:  [1, 2, 3, 2, 2]  -> 4

Constraints:
    - 1 <= len(fruits) <= 10^5

Hints:
    1. Variable window + hashmap of counts.
    2. Expand right. While len(counts) > 2, shrink from left and decrement.
    3. Track best = max(best, right - left + 1).

Generalize: replace the "> 2" with "> K" and you've solved "at most K distinct."
"""
from typing import List


def total_fruit(fruits: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert total_fruit([1, 2, 1]) == 3
    assert total_fruit([0, 1, 2, 2]) == 3
    assert total_fruit([1, 2, 3, 2, 2]) == 4
    assert total_fruit([3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]) == 5
    assert total_fruit([1]) == 1
    print("All tests passed!")
