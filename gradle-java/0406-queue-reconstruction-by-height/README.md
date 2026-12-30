# 406. Queue Reconstruction by Height

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/queue-reconstruction-by-height/)

## Problem

Each person is `[h, k]`: height `h`, and exactly `k` people **in front** of them have height `>= h`. Reconstruct the queue from a shuffled
list.

**Example**
```
[[7,0],[4,4],[7,1],[5,0],[6,1],[5,2]] → [[5,0],[7,0],[5,2],[6,1],[4,4],[7,1]]
```

**Constraints**
* `1 <= n <= 2000`; a valid queue always exists

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-tall-first-insert-at-k](v1-sort-tall-first-insert-at-k/README.md) | Sort tall-first, insert at k | `O(n²)` | `O(n)` | [▶ animation](v1-sort-tall-first-insert-at-k/animation/index.html) |
| [v2-fill-the-free-places](v2-fill-the-free-places/README.md) | Fill the free places | `O(n²)` | `O(n)` | [▶ animation](v2-fill-the-free-places/animation/index.html) |
