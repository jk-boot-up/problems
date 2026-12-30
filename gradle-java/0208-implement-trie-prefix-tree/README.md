# 208. Implement Trie (Prefix Tree)

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/implement-trie-prefix-tree/)

## Problem

Implement a **trie** (prefix tree) of lowercase words:
* `insert(word)`
* `search(word)`: `true` if `word` was inserted
* `startsWith(prefix)`: `true` if some inserted word starts with `prefix`

**Example**
```
insert("apple"); search("apple") → true; search("app") → false;
startsWith("app") → true; insert("app"); search("app") → true
```

**Constraints**
* `1 <= word.length, prefix.length <= 2000`; at most `3 * 10^4` calls.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sorted-set-of-words](v1-sorted-set-of-words/README.md) | Sorted set of words | `O(L · log n)` | `O(total letters)` | [▶ animation](v1-sorted-set-of-words/animation/index.html) |
| [v2-array-of-children-trie](v2-array-of-children-trie/README.md) | Array-of-children trie | `O(L)` | `O(total letters)` | [▶ animation](v2-array-of-children-trie/animation/index.html) |
