# 705. Design HashSet

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-hashset/)

## Problem

Design a hash set **without** any built-in hash table library: `add(key)`, `contains(key)`, `remove(key)` (removing a missing key does
nothing).

**Example**
```
add(1); add(2); contains(1) → true; contains(3) → false; add(2); contains(2) → true; remove(2); contains(2) → false
```

**Constraints**
* `0 <= key <= 10^6`; at most `10^4` calls.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-unsorted-list](v1-unsorted-list/README.md) | Unsorted list | `O(n)` | `O(n)` | [▶ animation](v1-unsorted-list/animation/index.html) |
| [v2-separate-chaining-with-resizing](v2-separate-chaining-with-resizing/README.md) | Separate chaining with resizing | `O(1)` | `O(n)` | [▶ animation](v2-separate-chaining-with-resizing/animation/index.html) |
| [v3-one-bit-per-possible-key](v3-one-bit-per-possible-key/README.md) | One bit per possible key | `O(1)` | `O(R)` | [▶ animation](v3-one-bit-per-possible-key/animation/index.html) |
