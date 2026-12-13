# Level 3 — Sliding Window

**Goal:** When you see "subarray" or "substring" with some property, your first instinct should be *sliding window*.

## Variants
- **Fixed-size window** — window length is given (max average of k consecutive elements)
- **Variable-size window** — grow until invalid, shrink until valid again
- **Window + hashmap** — track counts of elements inside the window

## The template (variable window)
```python
left = 0
best = 0
state = {}  # counts, sum, etc.
for right in range(len(arr)):
    # 1. add arr[right] to state
    while not valid(state):
        # 2. shrink from left
        state_remove(arr[left])
        left += 1
    best = max(best, right - left + 1)
return best
```
Memorize this. Every variable sliding-window problem is a riff on it.

## Problems
1. `01_max_sum_subarray_k.py` — Fixed window, warmup
2. `02_longest_substring_no_repeat.py` — Variable window + set
3. `03_longest_ones_after_k_flips.py` — Variable window + count of zeros
4. `04_fruit_into_baskets.py` — Longest subarray with at most 2 distinct values
5. `05_minimum_window_sum.py` — Smallest subarray with sum ≥ target
6. `06_permutation_in_string.py` — Fixed window + char-count match
7. `07_longest_k_distinct.py` — Generalization of fruit baskets
8. `08_max_consecutive_ones.py` — Running counter warmup
9. `09_subarray_product_less_than_k.py` — "Count subarrays ending at right" trick
10. `10_find_all_anagrams.py` — Fixed window + collect indices

## Pattern learned
**Monotonic expansion/contraction.** A window never moves backward; `left` and `right` each visit each index at most once → O(n).
