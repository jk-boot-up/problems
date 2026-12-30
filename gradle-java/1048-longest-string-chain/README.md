# 1048. Longest String Chain

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-string-chain/)

## Problem

`wordA` is a predecessor of `wordB` if inserting exactly one letter somewhere in `wordA` gives `wordB`. Return the length of the longest chain of words in
which each is a predecessor of the next.

**Example**
```
["a","b","ba","bca","bda","bdca"]      → 4   (a, ba, bda, bdca)
["xbc","pcxbcf","xb","cxbc","pcxbc"]   → 5
["abcd","dbqca"]                       → 1
```

**Constraints**
* up to `1000` words of length up to `16`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-every-pair-of-words](v1-compare-every-pair-of-words/README.md) | Compare every pair of words | `O(n² · L)` | `O(n)` | [▶ animation](v1-compare-every-pair-of-words/animation/index.html) |
| [v2-dp-with-a-hash-map-of-words](v2-dp-with-a-hash-map-of-words/README.md) | DP with a hash map of words | `O(n log n + n · L²)` | `O(n · L)` | [▶ animation](v2-dp-with-a-hash-map-of-words/animation/index.html) |
