# 1696. Jump Game VI

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/jump-game-vi/)

## Problem

Start at index 0 and jump at most `k` steps forward each time until the last index. The score is the sum of all visited numbers. Return the largest score.

**Example**
```
[1,-1,-2,4,-7,3], k = 2 → 7   (1, -1, 4, 3)
[10,-5,-2,4,0,3], k = 3 → 17
```

**Constraints**
* `1 <= nums.length, k <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-plain-dp](v1-plain-dp/README.md) | Plain DP | `O(n · k)` | `O(n)` | [▶ animation](v1-plain-dp/animation/index.html) |
| [v2-max-heap](v2-max-heap/README.md) | Max-heap | `O(n log n)` | `O(n)` | [▶ animation](v2-max-heap/animation/index.html) |
| [v3-monotonic-deque](v3-monotonic-deque/README.md) | Monotonic deque | `O(n)` | `O(n)` | [▶ animation](v3-monotonic-deque/animation/index.html) |
