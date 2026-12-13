"""
Problem: Group Anagrams
Difficulty: Medium
Pattern: Hashmap with a canonical key
LeetCode: https://leetcode.com/problems/group-anagrams/

Given a list of strings, group the anagrams together.

Example:
    Input:  ["eat","tea","tan","ate","nat","bat"]
    Output: [["bat"],["nat","tan"],["ate","eat","tea"]]   # order of groups doesn't matter

Constraints:
    - 1 <= len(strs) <= 10^4

Hints:
    1. Two strings are anagrams iff they have the same multiset of characters.
    2. A canonical key: sorted string. "eat" -> "aet", "tea" -> "aet".
    3. Group by key with a dict of lists.
    4. Alternative key: a 26-length tuple of counts (O(n*L) total vs O(n*L log L)).

Follow-up: Which key is faster for very long strings? Which for short?
"""
from typing import List


def group_anagrams(strs: List[str]) -> List[List[str]]:
    # Your code here
    pass


if __name__ == "__main__":
    def canon(groups):
        return sorted(sorted(g) for g in groups)

    assert canon(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == \
        canon([["bat"], ["nat", "tan"], ["ate", "eat", "tea"]])
    assert canon(group_anagrams([""])) == canon([[""]])
    assert canon(group_anagrams(["a"])) == canon([["a"]])
    print("All tests passed!")
