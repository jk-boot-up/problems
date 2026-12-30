# 1534. Count Good Triplets

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-good-triplets/)

## Problem

Count the triples `i < j < k` with `|arr[i] - arr[j]| <= a`, `|arr[j] - arr[k]| <= b` and `|arr[i] - arr[k]| <= c`.

**Example**
```
[3,0,1,1,9,7], a = 7, b = 2, c = 3 → 4
[1,1,2,2,3], a = 0, b = 0, c = 1   → 0
```

**Constraints**
* `3 <= arr.length <= 100`, values and limits up to `1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-three-loops](v1-three-loops/README.md) | Three loops | `O(n³)` | `O(1)` | [▶ animation](v1-three-loops/animation/index.html) |
| [v2-prefix-counts-for-the-first-element](v2-prefix-counts-for-the-first-element/README.md) | Prefix counts for the first element | `O(n² + n · V)` | `O(V)` | [▶ animation](v2-prefix-counts-for-the-first-element/animation/index.html) |
