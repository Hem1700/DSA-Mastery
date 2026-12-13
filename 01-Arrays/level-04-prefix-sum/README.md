# Level 4 — Prefix Sum

**Goal:** Any time you need the sum of a range `[i..j]`, think prefix sum. Combined with a hashmap it unlocks counting subarrays with a target sum.

## The idea
`prefix[i] = sum(nums[0..i-1])`. Then `sum(nums[i..j]) = prefix[j+1] - prefix[i]`.

Every range-sum query becomes O(1) after O(n) precompute.

## The hashmap variant (critical)
Count subarrays where sum == K:
```python
count = 0
prefix = 0
seen = {0: 1}  # one way to have empty prefix
for x in nums:
    prefix += x
    count += seen.get(prefix - K, 0)
    seen[prefix] = seen.get(prefix, 0) + 1
return count
```
This single pattern solves a shockingly wide family of problems.

## Problems
1. `01_running_sum.py` — Warmup; build prefix sum
2. `02_pivot_index.py` — Find index where left-sum == right-sum
3. `03_subarray_sum_equals_k.py` — Count subarrays summing to K (hashmap variant)
4. `04_product_except_self.py` — Prefix/suffix product, O(1) extra space
5. `05_range_sum_query_immutable.py` — Class design with prefix sum
6. `06_continuous_subarray_sum.py` — Prefix sum mod K + earliest index
7. `07_contiguous_array.py` — Map 0→-1 to find "sum 0" subarrays
8. `08_subarray_sums_divisible_by_k.py` — Count via remainder hashmap
9. `09_min_start_value.py` — Running min of prefix sums
10. `10_range_sum_query_2d.py` — 2D prefix sum, inclusion-exclusion

## Pattern learned
**Transform range questions into point questions.** sum(i..j) → prefix[j+1] - prefix[i]. Pairs beautifully with hashmap when you want to count.
