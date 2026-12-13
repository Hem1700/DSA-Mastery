# Level 6 — Binary Search on Arrays

**Goal:** Binary search is more than "find X in sorted array." The deeper skill is **binary search on the answer**: when the valid answers form a monotonic predicate, you can binary-search them.

## Three flavors
1. **Classic** — find exact value in sorted array
2. **Boundary** — leftmost / rightmost index satisfying a condition
3. **On the answer** — binary search over a range of possible answers, using a `feasible(x)` check

## The boundary template (memorize)
```python
lo, hi = 0, len(arr)
while lo < hi:
    mid = (lo + hi) // 2
    if condition(arr[mid]):
        hi = mid
    else:
        lo = mid + 1
return lo  # leftmost index where condition is True
```

## Problems
1. `01_binary_search.py` — Vanilla warmup
2. `02_search_rotated_sorted.py` — Pivot-aware binary search
3. `03_find_peak_element.py` — Binary search without sorted input
4. `04_find_first_last_position.py` — Boundary pattern
5. `05_koko_eating_bananas.py` — Binary search on the answer (classic)
6. `06_find_min_rotated.py` — Find pivot via nums[mid] vs nums[hi]
7. `07_search_insert_position.py` — lower_bound in one line
8. `08_sqrt.py` — Integer sqrt via binary search
9. `09_valid_perfect_square.py` — Classic exact-hit binary search
10. `10_ship_packages.py` — Binary search on the answer + feasibility sim

## Pattern learned
**Monotonicity enables binary search.** The array doesn't have to be sorted; the predicate just has to be monotonic (False...False, True...True). Once you see "minimum X such that..." or "maximum Y such that...", binary search on the answer is usually it.
