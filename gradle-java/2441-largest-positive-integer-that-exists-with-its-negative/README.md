# 2441. Largest Positive Integer That Exists With Its Negative

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/)

## Problem

Return the largest positive `k` for which both `k` and `-k` are in `nums`, or `-1`. There is no 0 in the array.

**Example**
```
[-1,2,-3,3]      → 3
[-1,10,6,7,-7,1] → 7
[-10,8,6,7,-2,-3] → -1
```

**Constraints**
* up to `1000` numbers from `-1000` to `1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(n²)` | `O(1)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-sort-and-close-in](v2-sort-and-close-in/README.md) | Sort and close in | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-and-close-in/animation/index.html) |
| [v3-set-of-seen-numbers](v3-set-of-seen-numbers/README.md) | Set of seen numbers | `O(n)` | `O(n)` | [▶ animation](v3-set-of-seen-numbers/animation/index.html) |
