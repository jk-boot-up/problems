# 1011. Capacity To Ship Packages Within D Days

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/)

## Problem

Packages with the given `weights` are loaded in order onto a ship that sails once a day. Return the smallest ship capacity that delivers all of
them within `days` days.

**Example**
```
weights = [1,2,3,4,5,6,7,8,9,10], days = 5 → 15
weights = [3,2,2,4,1,4],          days = 3 → 6
weights = [1,2,3,1,1],            days = 4 → 3
```

**Constraints**
* `1 <= days <= weights.length <= 5 * 10^4`, `1 <= weights[i] <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-capacity](v1-try-every-capacity/README.md) | Try every capacity | `O(n · S)` | `O(1)` | [▶ animation](v1-try-every-capacity/animation/index.html) |
| [v2-binary-search-on-the-capacity](v2-binary-search-on-the-capacity/README.md) | Binary search on the capacity | `O(n log S)` | `O(1)` | [▶ animation](v2-binary-search-on-the-capacity/animation/index.html) |
