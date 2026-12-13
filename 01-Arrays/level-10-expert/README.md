# Level 10 — Expert / Interview Killers

**Goal:** The problems interviewers at FAANG+ pull out when they want to see how you think. Each requires combining 2-3 patterns, or finding a non-obvious invariant.

## What makes these hard
- The optimal solution is **not** the obvious one. Brute force and even "smart" O(n log n) solutions miss the target.
- They often require **monotonic stacks**, **binary search on the answer**, or a **clever precomputation**.
- You have to **look at the problem differently** — the insight is the whole point.

## Problems
1. `01_trapping_rain_water.py` — Two pointers + "max so far from each side"
2. `02_largest_rectangle_histogram.py` — Monotonic stack (the pattern that unlocks a whole family)
3. `03_sliding_window_maximum.py` — Monotonic deque
4. `04_median_of_two_sorted_arrays.py` — Binary search on the partition (O(log(min(m,n))))
5. `05_max_rectangle_in_matrix.py` — Reduces to histogram problem per row
6. `06_candy.py` — Two-pass greedy
7. `07_max_sum_3_subarrays.py` — Prefix + left-best + right-best precompute
8. `08_count_smaller_after_self.py` — Merge sort with index tracking
9. `09_shortest_subarray_sum_at_least_k.py` — Monotonic deque on prefix sums (negatives break sliding window)
10. `10_russian_doll_envelopes.py` — 2D sort trick + LIS

## Pattern learned
**Monotonic stacks and deques** are the secret weapon for "next greater/smaller" and "max in window." They turn O(n²) into O(n). Once you see the pattern — "I keep popping while the stack top is worse than current" — you'll see it everywhere.

## After this level
You have seen every major array pattern used in top-tier coding interviews. Review your weakest 2-3 levels, redo them cold, then move to **02-Strings** (which reuses almost everything you learned here).
