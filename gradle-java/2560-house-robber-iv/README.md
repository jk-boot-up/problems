# 2560. House Robber IV

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/house-robber-iv/)

## Problem

A robber never robs two neighbouring houses and takes at least `k` houses. The capability is the largest amount taken from a single house. Return the smallest possible capability.

**Example**
```
[2,3,5,9], k = 2   → 5
[2,7,9,3,1], k = 2 → 2
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`, `k <= (n + 1) / 2`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dp-over-houses-and-count](v1-dp-over-houses-and-count/README.md) | DP over houses and count | `O(n · k)` | `O(k)` | [▶ animation](v1-dp-over-houses-and-count/animation/index.html) |
| [v2-search-the-capability](v2-search-the-capability/README.md) | Search the capability | `O(n log V)` | `O(1)` | [▶ animation](v2-search-the-capability/animation/index.html) |
