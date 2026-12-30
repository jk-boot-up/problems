# 3304. Find the K-th Character in String Game I

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-k-th-character-in-string-game-i/)

## Problem

Begin with `"a"`. In each operation, append the string in which every letter is replaced by its successor (`z` by `a`): `a`, `ab`, `abbc`, … Return the `k`-th letter, counted from 1.

**Example**
```
k = 5  → 'b'
k = 10 → 'c'
```

**Constraints**
* `1 <= k <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-build-the-string](v1-build-the-string/README.md) | Build the string | `O(k)` | `O(k)` | [▶ animation](v1-build-the-string/animation/index.html) |
| [v2-count-the-ones](v2-count-the-ones/README.md) | Count the ones | `O(log k)` | `O(1)` | [▶ animation](v2-count-the-ones/animation/index.html) |
