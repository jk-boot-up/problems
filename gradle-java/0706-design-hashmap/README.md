# 706. Design HashMap

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-hashmap/)

## Problem

Design a hash map **without** any built-in hash table library:
* `put(key, value)`: insert or update;
* `get(key)`: the value, or `-1` if the key is absent;
* `remove(key)`.

**Example**
```
put(1,1); put(2,2); get(1) → 1; get(3) → -1; put(2,1); get(2) → 1; remove(2); get(2) → -1
```

**Constraints**
* `0 <= key, value <= 10^6`; at most `10^4` calls.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-array-with-all-keys](v1-array-with-all-keys/README.md) | Array with all keys | `O(1)` | `O(R)` | [▶ animation](v1-array-with-all-keys/animation/index.html) |
| [v2-separate-chaining-with-resizing](v2-separate-chaining-with-resizing/README.md) | Separate chaining with resizing | `O(1)` | `O(n)` | [▶ animation](v2-separate-chaining-with-resizing/animation/index.html) |
