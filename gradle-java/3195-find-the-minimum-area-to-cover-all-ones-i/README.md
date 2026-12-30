# 3195. Find the Minimum Area to Cover All Ones I

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-minimum-area-to-cover-all-ones-i/)

## Problem

Return the smallest area of a rectangle with horizontal and vertical sides that contains all ones of the binary grid. There is at least one 1.

**Example**
```
[[0,1,0],[1,0,1]] → 6
[[1,0],[0,0]]     → 1
```

**Constraints**
* up to `1000 × 1000` cells

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-empty-border-lines](v1-remove-empty-border-lines/README.md) | Remove empty border lines | `O(m · n)` | `O(1)` | [▶ animation](v1-remove-empty-border-lines/animation/index.html) |
| [v2-bounding-box](v2-bounding-box/README.md) | Bounding box | `O(m · n)` | `O(1)` | [▶ animation](v2-bounding-box/animation/index.html) |
