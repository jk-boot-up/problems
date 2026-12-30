# 1000. Minimum Cost to Merge Stones

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-merge-stones/)

## Problem

One move merges exactly `k` neighbouring piles into one and costs the number of stones in them. Return the lowest total cost to get a single pile, or `-1`.

**Example**
```
[3,2,4,1], k = 2   → 20
[3,2,4,1], k = 3   → -1
[3,5,1,2,6], k = 3 → 25
```

**Constraints**
* up to `30` piles, `2 <= k <= 30`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-number-of-piles-as-a-state](v1-number-of-piles-as-a-state/README.md) | Number of piles as a state | `O(n³)` | `O(n² · k)` | [▶ animation](v1-number-of-piles-as-a-state/animation/index.html) |
| [v2-merge-as-far-as-possible](v2-merge-as-far-as-possible/README.md) | Merge as far as possible | `O(n³ / k)` | `O(n²)` | [▶ animation](v2-merge-as-far-as-possible/animation/index.html) |
