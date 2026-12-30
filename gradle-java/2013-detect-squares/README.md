# 2013. Detect Squares

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/detect-squares/)

## Problem

`add(point)` adds a point; equal points count several times. `count(point)` returns in how many ways three added points form a square with the given point whose sides are parallel to the axes and longer than 0.

**Example**
```
add (3,10), (11,2), (3,2): count(11,10) → 1, count(14,8) → 0
add (11,2): count(11,10) → 2
```

**Constraints**
* coordinates from 0 to 1000, up to `3000` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-opposite-corner](v1-opposite-corner/README.md) | Opposite corner | `O(p)` | `O(p)` | [▶ animation](v1-opposite-corner/animation/index.html) |
| [v2-partners-in-the-same-column](v2-partners-in-the-same-column/README.md) | Partners in the same column | `O(C)` | `O(C²)` | [▶ animation](v2-partners-in-the-same-column/animation/index.html) |
