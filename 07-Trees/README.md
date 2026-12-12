# 07 — Trees

The data structure where recursion becomes natural. Master recursion on trees and you're 80% of the way to master recursion in general.

## The 10 levels

| Level | Focus | Example problems |
|-------|-------|------------------|
| 1 | **Basics & traversal** | Preorder / inorder / postorder (recursive + iterative); level order |
| 2 | **Shape metrics** | Max depth; min depth; count nodes; invert binary tree |
| 3 | **Symmetry & comparison** | Same tree; symmetric tree; subtree of another tree |
| 4 | **Path problems** | Has path sum; all root-to-leaf paths; path sum II; path sum III |
| 5 | **BST operations** | Validate BST; search BST; insert / delete; kth smallest in BST |
| 6 | **Views & serialization** | Right side view; top view; serialize/deserialize binary tree |
| 7 | **Lowest common ancestor** | LCA of BST; LCA of binary tree; LCA with parent pointers |
| 8 | **Construction** | Build tree from preorder+inorder; from inorder+postorder; recover BST |
| 9 | **Advanced recursion** | Maximum path sum; diameter of binary tree; house robber III; count good nodes |
| 10 | **Expert** | Serialize/deserialize N-ary tree; vertical order traversal; max width of binary tree; sum root to leaf numbers; distribute coins in binary tree |

## The recursion recipe

For every tree problem, answer three questions:

1. **Base case** — what happens at `None` or at a leaf?
2. **Recurse** — what do I ask my left and right children to tell me?
3. **Combine** — how do I combine their answers with my own value?

If you can answer all three, write the recursive function and you're done.

## Iterative vs recursive

Know both. Recursion is clean and matches the data structure. Iterative (with an explicit stack/queue) wins when the stack would overflow (deep trees) or when you need fine-grained control over traversal order.
