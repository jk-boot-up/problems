# 1146. Snapshot Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/snapshot-array/)

## Problem

Implement an array of the given `length`, all zeros at first, with `set(index, val)`, `snap()` which returns the id of the snapshot just taken
(0, 1, 2, …), and `get(index, snap_id)` which returns the value the index had in that snapshot.

**Example**
```
length = 3: set(0,5), snap() → 0, set(0,6), get(0,0) → 5
```

**Constraints**
* `1 <= length <= 5 * 10^4`, up to `5 * 10^4` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-copy-the-array-on-every-snap](v1-copy-the-array-on-every-snap/README.md) | Copy the array on every snap | `O(length)` | `O(length · snaps)` | [▶ animation](v1-copy-the-array-on-every-snap/animation/index.html) |
| [v2-history-per-index-with-binary-search](v2-history-per-index-with-binary-search/README.md) | History per index with binary search | `O(log s)` | `O(length + sets)` | [▶ animation](v2-history-per-index-with-binary-search/animation/index.html) |
