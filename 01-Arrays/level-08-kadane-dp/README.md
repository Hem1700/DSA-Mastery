# Level 8 — Kadane & Linear DP on Arrays

**Goal:** Max/min subarray problems, and 1D dynamic programming where state at `i` depends on state at `i-1`.

## Kadane's algorithm (the archetype)
```python
cur = best = nums[0]
for x in nums[1:]:
    cur = max(x, cur + x)   # extend or restart
    best = max(best, cur)
return best
```
That `max(x, cur + x)` is the entire insight: either extend the current subarray or start fresh. Every variant uses this same decision.

## Variants in this level
- Max product subarray (track both min and max; negatives flip)
- Longest increasing subsequence (O(n²) DP or O(n log n) patience)
- Jump game (reachability DP)
- House robber family (state machine on 1D)

## Problems
1. `01_max_subarray.py` — Kadane, the OG
2. `02_max_product_subarray.py` — Kadane with sign flipping
3. `03_jump_game.py` — Greedy OR DP; farthest reachable
4. `04_house_robber.py` — Linear DP, two states per index
5. `05_longest_increasing_subsequence.py` — O(n log n) patience sorting variant
6. `06_buy_sell_stock.py` — One-pass with running min
7. `07_buy_sell_stock_ii.py` — Sum of positive daily deltas
8. `08_max_circular_subarray.py` — Kadane twice + total - min trick
9. `09_coin_change.py` — Bottom-up DP, min coins
10. `10_partition_equal_subset_sum.py` — Subset-sum 0/1 knapsack

## Pattern learned
**At each index, make a local decision.** Extend or restart. Take or skip. That local choice, carried left to right with a running best, is what 1D array DP is.
