# 763. Partition Labels

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-labels/)

## Problem

Split `s` into as many parts as possible so that each letter appears in at most one part. Return the part sizes in order.

**Example**
```
"ababcbacadefegdehijhklij" → [9,7,8]
"eccbbbbdec"               → [10]
```

**Constraints**
* `1 <= s.length <= 500`; lowercase letters.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-merge-the-areas-of-the-letters](v1-merge-the-areas-of-the-letters/README.md) | Merge the areas of the letters | `O(26 · n)` | `O(1)` | [▶ animation](v1-merge-the-areas-of-the-letters/animation/index.html) |
| [v2-last-occurrence-greedy](v2-last-occurrence-greedy/README.md) | Last-occurrence greedy | `O(n)` | `O(1)` | [▶ animation](v2-last-occurrence-greedy/animation/index.html) |
