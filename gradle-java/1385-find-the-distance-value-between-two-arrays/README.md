# 1385. Find the Distance Value Between Two Arrays

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-distance-value-between-two-arrays/)

## Problem

Return the number of elements `x` in `arr1` for which no element `y` in `arr2` satisfies `|x - y| <= d`.

**Example**
```
[4,5,8], [10,9,1,8], d = 2         → 2
[1,4,2,3], [-4,-3,6,10,20,30], d = 3 → 2
```

**Constraints**
* up to `500` elements each

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(n · m)` | `O(1)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-closest-element-by-bisection](v2-closest-element-by-bisection/README.md) | Closest element by bisection | `O((n + m) log m)` | `O(m)` | [▶ animation](v2-closest-element-by-bisection/animation/index.html) |
