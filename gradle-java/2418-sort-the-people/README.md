# 2418. Sort the People

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-the-people/)

## Problem

`names[i]` has the height `heights[i]`; all heights differ. Return the names from tallest to shortest.

**Example**
```
["Mary","John","Emma"], [180,165,170] → ["Mary","Emma","John"]
["Alice","Bob","Bob"], [155,185,150]  → ["Bob","Alice","Bob"]
```

**Constraints**
* up to `1000` people

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-the-taller-people](v1-count-the-taller-people/README.md) | Count the taller people | `O(n²)` | `O(1)` | [▶ animation](v1-count-the-taller-people/animation/index.html) |
| [v2-sort-the-indices](v2-sort-the-indices/README.md) | Sort the indices | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-the-indices/animation/index.html) |
