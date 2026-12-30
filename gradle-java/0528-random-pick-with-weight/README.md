# 528. Random Pick with Weight

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Randomized &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/random-pick-with-weight/)

## Problem

Given positive weights `w`, implement `pickIndex()` so that index `i` is returned with probability `w[i] / sum(w)`.

**Example**
```
w = [1]    → always 0
w = [1,3]  → 0 about 25% of the time, 1 about 75%
```

**Constraints**
* `1 <= w.length <= 10^4`, `1 <= w[i] <= 10^5`, up to `10^4` picks

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-subtract-weights-one-by-one](v1-subtract-weights-one-by-one/README.md) | Subtract weights one by one | `O(n)` | `O(1)` | [▶ animation](v1-subtract-weights-one-by-one/animation/index.html) |
| [v2-prefix-sums-and-binary-search](v2-prefix-sums-and-binary-search/README.md) | Prefix sums and binary search | `O(log n)` | `O(n)` | [▶ animation](v2-prefix-sums-and-binary-search/animation/index.html) |
