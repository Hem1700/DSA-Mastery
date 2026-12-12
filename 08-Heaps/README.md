# 08 — Heaps (Priority Queues)

When you need "the top K" or "the next event by time" or "the median so far", a heap is the right answer.

## The 10 levels

| Level | Focus | Example problems |
|-------|-------|------------------|
| 1 | **Basics** | Implement min-heap (sift up / sift down); heapify; heapsort |
| 2 | **Top-K** | K largest elements; Kth largest in array; kth smallest in sorted matrix |
| 3 | **Top-K variants** | K closest points to origin; top K frequent elements; top K frequent words |
| 4 | **Merging** | Merge K sorted lists; smallest range covering K lists; ugly number II |
| 5 | **Two-heap pattern** | Find median from data stream; IPO (profits); sliding window median |
| 6 | **Scheduling** | Task scheduler; reorganize string; rearrange string k distance apart |
| 7 | **Dijkstra prep** | Network delay time; cheapest flights within K stops; path with minimum effort |
| 8 | **Heap + hashmap** | Design Twitter; find K pairs with smallest sums; employee free time |
| 9 | **Advanced** | Trapping rain water II (2D, min-heap); swim in rising water; the skyline problem |
| 10 | **Expert** | Minimum cost to hire K workers; maximum performance of a team; constrained subsequence sum (deque+heap); minimum number of refueling stops |

## The two-heap median pattern

To maintain the running median of a stream:
- A **max-heap** holds the lower half.
- A **min-heap** holds the upper half.
- Keep them balanced in size (differ by ≤ 1).
- Median = top of the bigger heap, or avg of both tops if equal size.

This single pattern solves "median of data stream" and "sliding window median" (with lazy deletion).

## Python note

Python's `heapq` is a **min-heap only**. For a max-heap, negate values on push and pop. Memorize this — it bites everyone the first time.
