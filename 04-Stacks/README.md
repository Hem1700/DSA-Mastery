# 04 — Stacks

LIFO. On the surface, a trivial data structure. In practice, the **monotonic stack** is one of the most powerful algorithmic techniques you'll learn.

## The 10 levels

| Level | Focus | Example problems |
|-------|-------|------------------|
| 1 | **Basics** | Implement stack w/ array; w/ linked list; min stack |
| 2 | **Parenthesis matching** | Valid parentheses; min add to make valid; remove outermost parens |
| 3 | **Expression evaluation** | Evaluate reverse polish; basic calculator (no parens); with parens |
| 4 | **Stack simulation** | Backspace string compare; simplify path; asteroid collision |
| 5 | **Next greater / smaller** | Next greater element I, II (circular); daily temperatures |
| 6 | **Monotonic stack** | Largest rectangle in histogram; maximal rectangle; sum of subarray minimums |
| 7 | **Two stacks / queue** | Implement queue using two stacks; stack with getMin O(1); max stack |
| 8 | **Decoding & parsing** | Decode string; number of atoms; basic calculator III (full expression parser) |
| 9 | **Stack with state** | Online stock span; longest valid parentheses; remove k digits (keep smallest) |
| 10 | **Expert** | Remove duplicate letters (smallest lexicographic); 132 pattern; largest rectangle on multiple rows |

## The monotonic stack pattern

If you can summarize the state you need as "find the nearest element greater/smaller than me on the left/right," reach for a monotonic stack. Template:

```python
stack = []
for i, x in enumerate(nums):
    while stack and <stack_top_fails_invariant>:
        top = stack.pop()
        # process top with its RIGHT boundary = i
    stack.append(i)
```

This one pattern solves: Daily Temperatures, Next Greater Element, Largest Rectangle, Trapping Rain Water (alt solution), Sum of Subarray Minimums, and many more.
