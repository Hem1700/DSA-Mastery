# 02 — Strings

Strings are arrays of characters. Most array patterns apply directly; strings add their own: parsing, pattern matching (KMP, Rabin-Karp), palindrome tricks, and encoding.

## The 10 levels

| Level | Focus | Example problems |
|-------|-------|------------------|
| 1 | **Basics & traversal** | Reverse string; valid palindrome; reverse words |
| 2 | **Frequency & anagrams** | Valid anagram; isomorphic; first unique char |
| 3 | **Two pointers** | Valid palindrome II (one delete allowed); reverse vowels; sort by frequency |
| 4 | **Sliding window on strings** | Longest substring without repeating; min window substring; permutation in string |
| 5 | **Palindromes** | Longest palindromic substring (expand around center); palindrome partitioning (count) |
| 6 | **Parsing & stacks** | Valid parentheses; decode string; basic calculator I/II |
| 7 | **Pattern matching** | Implement strStr (KMP); repeated substring pattern; rotate string |
| 8 | **String DP** | Edit distance; longest common subsequence; wildcard matching |
| 9 | **Encoding & compression** | Encode/decode strings; LZ-style run length; string compression |
| 10 | **Expert** | Regex matching; shortest palindrome (KMP trick); word break II |

## Pattern bridges to Arrays
- Two pointers, sliding window, prefix sums, hashmap counting — all the same.
- The only NEW ideas here are KMP's failure function and DP over two string indices.

## When this folder is built out
Problems and solutions will live in each `level-NN-*/problems/` and `solutions/`, same format as `01-Arrays`.
