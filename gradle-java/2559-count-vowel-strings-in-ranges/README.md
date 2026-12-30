# 2559. Count Vowel Strings in Ranges

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-vowel-strings-in-ranges/)

## Problem

For each query `[l, r]`, return how many of `words[l..r]` start and end with a vowel.

**Example**
```
["aba","bcb","ece","aa","e"], [[0,2],[1,4],[1,1]] → [2,3,0]
["a","e","i"], [[0,2],[0,1],[2,2]]                → [3,2,1]
```

**Constraints**
* up to `10^5` words and queries

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-for-every-query](v1-count-for-every-query/README.md) | Count for every query | `O(q · n)` | `O(1)` | [▶ animation](v1-count-for-every-query/animation/index.html) |
| [v2-prefix-counts](v2-prefix-counts/README.md) | Prefix counts | `O(n + q)` | `O(n)` | [▶ animation](v2-prefix-counts/animation/index.html) |
