# 888. Fair Candy Swap

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/fair-candy-swap/)

## Problem

Alice and Bob have boxes with candies and different totals. Each gives one box to the other so that both have the same total afterwards. Return `[Alice's box, Bob's box]`; any valid answer will do.

**Example**
```
alice = [1,1], bob = [2,2] → [1,2]
alice = [1,2], bob = [2,3] → [1,2]
alice = [2], bob = [1,3]   → [2,3]
```

**Constraints**
* up to `10^4` boxes each; an answer exists

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-pairs](v1-try-all-pairs/README.md) | Try all pairs | `O(n · m)` | `O(1)` | [▶ animation](v1-try-all-pairs/animation/index.html) |
| [v2-look-up-the-needed-partner](v2-look-up-the-needed-partner/README.md) | Look up the needed partner | `O(n + m)` | `O(m)` | [▶ animation](v2-look-up-the-needed-partner/animation/index.html) |
