# 1299. Replace Elements with Greatest Element on Right Side

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/replace-elements-with-greatest-element-on-right-side/)

## Problem

Replace every element with the greatest element to its right, and the last element with `-1`.

**Example**
```
[17,18,5,4,6,1] → [18,6,6,6,1,-1],   [400] → [-1]
```

**Constraints**
* `1 <= arr.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-the-maximum-each-time](v1-search-the-maximum-each-time/README.md) | Search the maximum each time | `O(n²)` | `O(1)` | [▶ animation](v1-search-the-maximum-each-time/animation/index.html) |
| [v2-right-to-left-running-maximum](v2-right-to-left-running-maximum/README.md) | Right-to-left running maximum | `O(n)` | `O(1)` | [▶ animation](v2-right-to-left-running-maximum/animation/index.html) |
