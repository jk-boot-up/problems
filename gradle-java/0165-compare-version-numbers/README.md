# 165. Compare Version Numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/compare-version-numbers/)

## Problem

Compare two version strings made of revisions separated by dots. Revisions compare as integers (leading zeros ignored); a missing revision
counts as 0. Return `-1`, `0` or `1`.

**Example**
```
"1.2", "1.10" → -1,   "1.01", "1.001" → 0,   "1.0", "1.0.0.0" → 0
```

**Constraints**
* `1 <= length <= 500`; revisions fit in 32 bits.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-split-at-the-points](v1-split-at-the-points/README.md) | Split at the points | `O(m + n)` | `O(m + n)` | [▶ animation](v1-split-at-the-points/animation/index.html) |
| [v2-revision-wise-parsing](v2-revision-wise-parsing/README.md) | Revision-wise parsing | `O(m + n)` | `O(1)` | [▶ animation](v2-revision-wise-parsing/animation/index.html) |
