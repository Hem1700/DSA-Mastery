# 06 — Hash Tables

O(1) lookup is a superpower. Hashmaps turn "search in a loop" from O(n²) into O(n). Half of all Easy and Medium interview problems have a hashmap somewhere.

## The 10 levels

| Level | Focus | Example problems |
|-------|-------|------------------|
| 1 | **Basics** | Two sum; contains duplicate; intersection of arrays |
| 2 | **Frequency counting** | Valid anagram; majority element; happy number |
| 3 | **Hashmap + value** | Longest substring w/o repeating (track last index); group anagrams (canonical key) |
| 4 | **Complement lookup** | Two sum variants; 4Sum II (split into pairs); find all duplicates |
| 5 | **Prefix sum + hashmap** | Subarray sum equals K; continuous subarray sum; contiguous array (equal 0s and 1s) |
| 6 | **Design problems** | LRU cache; LFU cache; design HashMap from scratch |
| 7 | **Sets & roll-your-own** | Longest consecutive sequence; isomorphic strings; word pattern |
| 8 | **Encode / canonical key** | Number of boomerangs; line through most points (slope as key); H-Index II |
| 9 | **Hashmap + heap/order** | Top K frequent elements; sort characters by frequency; first unique character stream |
| 10 | **Expert** | Longest substring with at most K distinct (sliding window + hashmap); fraction to recurring decimal; design a Twitter |

## The key insight

Hashmaps are not just for lookup. They store **state** at a point in time: "the last index I saw X," "the count of each value so far," "the running prefix sum." The key chooses the state. Pick the right key and the problem collapses.

## Collision caveat (interviewer gotcha)

If asked "what's the worst-case time complexity of hashmap operations?" — it's O(n), not O(1), because of collisions. O(1) is average / amortized. Know this before you say O(1) with confidence.
