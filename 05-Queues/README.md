# 05 — Queues

FIFO. The queue's superpower is **BFS** (coming in Graphs/Trees) and the **monotonic deque** for sliding-window problems.

## The 10 levels

| Level | Focus | Example problems |
|-------|-------|------------------|
| 1 | **Basics** | Implement queue w/ array; w/ linked list; circular queue |
| 2 | **Deque basics** | Implement deque; check palindrome w/ deque |
| 3 | **Queue from stacks / stack from queues** | Implement queue using stacks; stack using queues |
| 4 | **BFS warmup** | Number of islands (BFS); walls and gates; rotting oranges |
| 5 | **BFS with state** | Open the lock; shortest path in binary matrix; word ladder |
| 6 | **Monotonic deque** | Sliding window maximum; shortest subarray with sum at least K |
| 7 | **Scheduling / simulation** | Task scheduler; design hit counter; recent counter |
| 8 | **Priority queue intro** | Kth largest element in stream; last stone weight; k closest points to origin |
| 9 | **Multi-source BFS** | 01 matrix; shortest distance from all buildings; as far from land as possible |
| 10 | **Expert** | Shortest path visiting all nodes (BFS + bitmask); race car; cat and mouse |

## When to pick queue vs stack

Ask: *"Do I need to process in the order I discovered, or reverse?"* Discovered-order = queue. Reverse = stack.

For graphs/trees: **BFS gives shortest path in unweighted graphs**. Memorize that one fact. Any time a problem says "minimum number of steps" on an unweighted structure, think BFS.
