# 10 — Tries (Prefix Trees)

A niche data structure, but when it's the right tool nothing else comes close. Autocomplete, spell check, IP routing, dictionary-based word games.

## The 10 levels

| Level | Focus | Example problems |
|-------|-------|------------------|
| 1 | **Basics** | Implement Trie (insert, search, startsWith) |
| 2 | **Prefix queries** | Longest common prefix; count prefixes; implement WordDictionary |
| 3 | **Word search with trie** | Word Search II; find words that match pattern |
| 4 | **Replace / match** | Replace words; add-and-search-word (with '.' wildcard) |
| 5 | **Auto-complete** | Design search autocomplete system; stream of characters (reverse-trie trick) |
| 6 | **Serialization & compact storage** | Serialize/deserialize trie; compressed trie (radix tree concept) |
| 7 | **Dictionary + DP** | Word break I/II; concatenated words; longest word in dictionary |
| 8 | **Bit-trie** | Max XOR of two numbers in array (binary trie); max XOR with element from array |
| 9 | **Trie + backtracking** | Camelcase matching; design magic dictionary; word squares |
| 10 | **Expert** | Palindrome pairs (trie of reversed words); longest word in dictionary through deleting; shortest unique prefix |

## Why tries matter

Beyond strings: a **binary trie** (each node has children "0" and "1") lets you solve Max-XOR in O(n log V) by greedily picking the bit that differs at each level. That family of bit-trie problems appears in top-tier interviews.

## Memory caveat

Naive tries can be hungry: each node has an array of 26 (or 128) children. For a few thousand short words it's fine; for IP routing tables you'd use a compressed trie (radix tree). Know the trade-off before you build one.
