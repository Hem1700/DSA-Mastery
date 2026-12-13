# Level 5 — Sorting-based Patterns

**Goal:** Sometimes the optimal move is "sort, then scan." Learn when this applies and the tricks that let you avoid a full sort when O(n) is possible.

## The sort-then-scan family
- After sorting, duplicates are adjacent (dedupe in one pass).
- After sorting by start time, overlaps become comparisons of neighbors.
- Sorting unlocks two-pointer and binary-search techniques.

## When NOT to sort
- When the input is already positional (sorting destroys order you need).
- When O(n) is possible via Dutch flag, cyclic sort, or counting sort.

## Problems
1. `01_sort_colors.py` — Dutch National Flag, O(n) three-way partition
2. `02_first_missing_positive.py` — Cyclic sort trick, O(n) in-place
3. `03_find_duplicates_in_place.py` — Index-marking trick (no extra space)
4. `04_h_index.py` — Classic sort + scan
5. `05_largest_number.py` — Custom comparator (sort by concatenation)
6. `06_sort_array_by_parity.py` — Two-pointer partition
7. `07_kth_largest.py` — Min-heap of size k / quickselect
8. `08_wiggle_sort.py` — O(n) greedy swap
9. `09_largest_perimeter_triangle.py` — Sort + scan from the back
10. `10_minimum_absolute_difference.py` — Sort then adjacent pairs

## Pattern learned
**Sorting gives structure.** When elements must be adjacent / comparable to neighbors / in order, sorting is your preprocessing. And when you're told the values are bounded (1..n), you often don't need a real sort — you can place each value at its own index in O(n).
