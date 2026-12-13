"""Level 8 Solutions — Kadane & Linear DP."""
import bisect
from typing import List


# 01: Kadane's max subarray. O(n), O(1).
def max_subarray(nums: List[int]) -> int:
    cur = best = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        if cur > best:
            best = cur
    return best


# 02: Max product subarray. O(n), O(1). Track max AND min because negatives flip.
def max_product(nums: List[int]) -> int:
    cur_max = cur_min = best = nums[0]
    for x in nums[1:]:
        if x < 0:
            cur_max, cur_min = cur_min, cur_max
        cur_max = max(x, cur_max * x)
        cur_min = min(x, cur_min * x)
        if cur_max > best:
            best = cur_max
    return best


# 03: Jump Game, greedy. O(n), O(1).
def can_jump(nums: List[int]) -> bool:
    farthest = 0
    n = len(nums)
    for i in range(n):
        if i > farthest:
            return False
        if i + nums[i] > farthest:
            farthest = i + nums[i]
        if farthest >= n - 1:
            return True
    return True


# 04: House Robber. O(n), O(1).
def rob(nums: List[int]) -> int:
    prev2 = prev1 = 0
    for x in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + x)
    return prev1


# 05: LIS, patience sort. O(n log n).
def length_of_LIS(nums: List[int]) -> int:
    tails: List[int] = []
    for x in nums:
        i = bisect.bisect_left(tails, x)       # first tail >= x
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


# 06: Best Time to Buy and Sell Stock. O(n), O(1).
def max_profit_once(prices: List[int]) -> int:
    best = 0
    lo = prices[0]
    for p in prices[1:]:
        if p < lo:
            lo = p
        elif p - lo > best:
            best = p - lo
    return best


# 07: Best Time II (unlimited transactions). Sum of positive deltas. O(n), O(1).
def max_profit_many(prices: List[int]) -> int:
    return sum(max(0, prices[i] - prices[i - 1]) for i in range(1, len(prices)))


# 08: Max Circular Subarray. Kadane max + Kadane min + total trick. O(n), O(1).
def max_subarray_sum_circular(nums: List[int]) -> int:
    cur_max = best_max = nums[0]
    cur_min = best_min = nums[0]
    total = nums[0]
    for x in nums[1:]:
        cur_max = max(x, cur_max + x)
        best_max = max(best_max, cur_max)
        cur_min = min(x, cur_min + x)
        best_min = min(best_min, cur_min)
        total += x
    if best_max < 0:
        return best_max                    # all negative; wrap would give empty subarray
    return max(best_max, total - best_min)


# 09: Coin Change. Bottom-up DP. O(amount * len(coins)) time, O(amount) space.
def coin_change(coins: List[int], amount: int) -> int:
    INF = amount + 1
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return -1 if dp[amount] == INF else dp[amount]


# 10: Partition Equal Subset Sum. Subset-sum DP, backward iteration. O(n * target) / O(target).
def can_partition(nums: List[int]) -> bool:
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for x in nums:
        for j in range(target, x - 1, -1):
            if dp[j - x]:
                dp[j] = True
    return dp[target]
