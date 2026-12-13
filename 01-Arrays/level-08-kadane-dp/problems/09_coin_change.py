"""
Problem: Coin Change
Difficulty: Medium
Pattern: Unbounded knapsack / bottom-up DP
LeetCode: https://leetcode.com/problems/coin-change/

Given an array of coin denominations and a target amount, return the MINIMUM
number of coins needed to make that amount. Return -1 if impossible.
Each coin may be used unlimited times.

Example:
    coins = [1, 2, 5], amount = 11  -> 3     (5 + 5 + 1)
    coins = [2], amount = 3          -> -1
    coins = [1], amount = 0          -> 0

Constraints:
    - 1 <= len(coins) <= 12
    - 1 <= coins[i] <= 2^31 - 1
    - 0 <= amount <= 10^4

Hints:
    1. Bottom-up: dp[a] = min coins to make amount a. dp[0] = 0.
    2. Recurrence: dp[a] = min over coins c (where c <= a) of 1 + dp[a - c].
    3. Initialize dp[1..amount] = inf (or amount + 1 as a sentinel).
    4. After filling, dp[amount] == sentinel means -1.
    5. O(amount * len(coins)) time, O(amount) space.

The greedy "largest coin first" FAILS: coins=[1,3,4], amount=6 — greedy picks 4+1+1=3 coins; optimal is 3+3=2.
"""
from typing import List


def coin_change(coins: List[int], amount: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert coin_change([1, 3, 4], 6) == 2
    assert coin_change([186, 419, 83, 408], 6249) == 20
    print("All tests passed!")
