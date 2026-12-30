# 771. Jewels and Stones

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/jewels-and-stones/)

## Problem

`jewels` lists the letter types that are jewels; `stones` lists your stones. Return how many of your stones are jewels (case-sensitive).

**Example**
```
jewels = "aA", stones = "aAAbbbb" → 3,   jewels = "z", stones = "ZZ" → 0
```

**Constraints**
* `1 <= jewels.length, stones.length <= 50`; letters only.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-each-stone-among-the-jewels](v1-search-each-stone-among-the-jewels/README.md) | Search each stone among the jewels | `O(j · s)` | `O(1)` | [▶ animation](v1-search-each-stone-among-the-jewels/animation/index.html) |
| [v2-lookup-table](v2-lookup-table/README.md) | Lookup table | `O(j + s)` | `O(1)` | [▶ animation](v2-lookup-table/animation/index.html) |
