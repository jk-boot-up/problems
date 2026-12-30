# 1792. Maximum Average Pass Ratio

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-average-pass-ratio/)

## Problem

Class `i` has `total` students, of whom `pass` will pass. Assign `extraStudents` additional students who surely pass, so that the average pass ratio of all classes is as large as possible. Return this average.

**Example**
```
[[1,2],[3,5],[2,2]], extra = 2 → 0.78333
[[2,4],[3,9],[4,5],[2,10]], extra = 4 → 0.53485
```

**Constraints**
* up to `10^5` classes and extra students

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-classes-each-time](v1-compare-all-classes-each-time/README.md) | Compare all classes each time | `O(n · e)` | `O(n)` | [▶ animation](v1-compare-all-classes-each-time/animation/index.html) |
| [v2-heap-by-gain](v2-heap-by-gain/README.md) | Heap by gain | `O((n + e) log n)` | `O(n)` | [▶ animation](v2-heap-by-gain/animation/index.html) |
