# 2616. Minimize the Maximum Difference of Pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimize-the-maximum-difference-of-pairs/)

## Problem

Form `p` pairs of indices, no index twice, so that the largest difference `|nums[i] - nums[j]|` of a pair is as small as possible. Return it (0 for `p = 0`).

**Example**
```
[10,1,2,7,1,3], p = 2 → 1
[4,2,1,2], p = 1      → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= p <= n / 2`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dp-over-pairs](v1-dp-over-pairs/README.md) | DP over pairs | `O(n · p)` | `O(p)` | [▶ animation](v1-dp-over-pairs/animation/index.html) |
| [v2-search-the-difference-pair-greedily](v2-search-the-difference-pair-greedily/README.md) | Search the difference, pair greedily | `O(n log n + n log V)` | `O(1)` | [▶ animation](v2-search-the-difference-pair-greedily/animation/index.html) |
