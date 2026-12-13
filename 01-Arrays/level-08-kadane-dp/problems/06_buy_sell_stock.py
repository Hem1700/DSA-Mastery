"""
Problem: Best Time to Buy and Sell Stock
Difficulty: Easy
Pattern: Single-pass with running minimum
LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Given an array prices where prices[i] is the stock price on day i, return
the MAXIMUM profit from a SINGLE buy and SINGLE sell (buy must come first).
Return 0 if no profit is possible.

Example:
    [7, 1, 5, 3, 6, 4] -> 5    (buy @1, sell @6)
    [7, 6, 4, 3, 1]    -> 0    (prices only fall)

Constraints:
    - 1 <= len(prices) <= 10^5

Hints:
    1. Walk prices left-to-right.
    2. Track the MINIMUM price seen so far (the best day to have bought).
    3. For each day's price p, the profit if selling today is p - min_so_far.
    4. Track the maximum such profit.

This is secretly a Kadane variant: at each i, track "best profit ending today."
"""
from typing import List


def max_profit(prices: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([1]) == 0
    assert max_profit([2, 4, 1]) == 2
    assert max_profit([3, 2, 6, 5, 0, 3]) == 4
    print("All tests passed!")
