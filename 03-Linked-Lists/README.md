# 03 — Linked Lists

Pointer manipulation is the entire game. Few data structures, many bug-generating edge cases: null checks, head/tail references, cycle detection.

## The 10 levels

| Level | Focus | Example problems |
|-------|-------|------------------|
| 1 | **Basics** | Build node class; traverse; find length; search |
| 2 | **In-place modification** | Reverse list (iterative + recursive); remove node by value |
| 3 | **Two pointers** | Middle of list; cycle detection (Floyd); cycle start |
| 4 | **Dummy head pattern** | Remove nth from end; remove duplicates; partition list |
| 5 | **Merging & sorting** | Merge two sorted; sort list (merge sort); merge k sorted (heap) |
| 6 | **Advanced reversal** | Reverse in groups of k; swap pairs; reverse between m and n |
| 7 | **Palindrome & rotation** | Palindrome linked list; rotate list; reorder list |
| 8 | **Copy & deep structure** | Clone list with random pointer; copy list with next & random (O(1) extra) |
| 9 | **Doubly linked / design** | LRU cache; flatten doubly linked; design skip list |
| 10 | **Expert** | Add two numbers II (no reverse); intersection of two lists; reverse nodes in k-group (recursive + iterative) |

## Mental model
The **dummy head** pattern solves half the edge cases. The **two-pointer (slow/fast)** pattern solves the rest. Learn both cold.

## Key invariant to build
Always ask: *"When I reassign a `next` pointer, what did I just lose?"* Hold the "losing" node in a temp variable first.
