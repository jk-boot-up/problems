# 3043. Find the Length of the Longest Common Prefix

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-length-of-the-longest-common-prefix/)

## Problem

Return the length of the longest common prefix (in digits) between any number of `arr1` and any number of `arr2`, or 0 if there is none.

**Example**
```
arr1 = [1,10,100], arr2 = [1000]  → 3
arr1 = [1,2,3],    arr2 = [4,4,4] → 0
```

**Constraints**
* up to `5 * 10^4` numbers in each array, values up to `10^8`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-set-of-all-prefixes](v1-set-of-all-prefixes/README.md) | Set of all prefixes | `O((m + n) · D)` | `O(m · D)` | [▶ animation](v1-set-of-all-prefixes/animation/index.html) |
| [v2-trie-of-digits](v2-trie-of-digits/README.md) | Trie of digits | `O((m + n) · D)` | `O(m · D)` | [▶ animation](v2-trie-of-digits/animation/index.html) |
