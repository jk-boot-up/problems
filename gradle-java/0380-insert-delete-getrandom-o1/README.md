# 380. Insert Delete GetRandom O(1)

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array / String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/insert-delete-getrandom-o1/)

## Problem

Implement `RandomizedSet`:
* `boolean insert(int val)`: inserts `val` if absent. Returns `true` if it was inserted.
* `boolean remove(int val)`: removes `val` if present. Returns `true` if it was removed.
* `int getRandom()`: returns a random element (the set is non-empty when called); each element must be equally likely.

Every operation must run in **average O(1)** time.

**Example**
```
insert(1) → true, remove(2) → false, insert(2) → true, getRandom() → 1 or 2,
remove(1) → true, insert(2) → false, getRandom() → 2
```

**Constraints**
* `-2^31 <= val <= 2^31 - 1`
* At most `2 * 10^5` calls in total.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-only-a-list](v1-only-a-list/README.md) | Only a list | `O(n)` | `O(n)` | [▶ animation](v1-only-a-list/animation/index.html) |
| [v2-array-plus-hash-map](v2-array-plus-hash-map/README.md) | Array plus hash map | `O(1)` | `O(n)` | [▶ animation](v2-array-plus-hash-map/animation/index.html) |
