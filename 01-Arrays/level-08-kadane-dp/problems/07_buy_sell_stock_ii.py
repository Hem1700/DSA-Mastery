"""
Problem: Best Time to Buy and Sell Stock II
Difficulty: Medium (really Easy with the right insight)
Pattern: Greedy — sum of all positive deltas
LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/

Same setup, but now you can make AS MANY transactions as you want.
You must sell before you buy again (no overlapping positions).

Example:
    [7, 1, 5, 3, 6, 4] -> 7      (buy@1 sell@5 (+4), buy@3 sell@6 (+3))
    [1, 2, 3, 4, 5]    -> 4      (one trade: 1->5, same as summing daily gains)
    [7, 6, 4, 3, 1]    -> 0

Constraints:
    - 1 <= len(prices) <= 3 * 10^4

Hints:
    1. The insight: any multi-day gain decomposes into day-by-day gains.
       Sum every positive prices[i+1] - prices[i].
    2. O(n), O(1). Four lines of code.

If the interviewer requires a strict DP: state machine with two states
    (holding / not-holding). Transitions: hold->sell, not_hold->buy, stay.
"""
from typing import List


def max_profit(prices: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 7
    assert max_profit([1, 2, 3, 4, 5]) == 4
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([1]) == 0
    assert max_profit([2, 1, 2, 0, 1]) == 2
    print("All tests passed!")
