# 870. Advantage Shuffle

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/advantage-shuffle/)

## Problem

Rearrange `nums1` so that as many indices as possible have `nums1[i] > nums2[i]`. Return any best arrangement.

**Example**
```
[2,7,11,15], [1,10,4,11]   → [2,11,7,15]
[12,24,8,32], [13,25,32,11] → [24,32,8,12]
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-smallest-winner-from-a-sorted-map](v1-smallest-winner-from-a-sorted-map/README.md) | Smallest winner from a sorted map | `O(n log n)` | `O(n)` | [▶ animation](v1-smallest-winner-from-a-sorted-map/animation/index.html) |
| [v2-strongest-against-strongest](v2-strongest-against-strongest/README.md) | Strongest against strongest | `O(n log n)` | `O(n)` | [▶ animation](v2-strongest-against-strongest/animation/index.html) |
