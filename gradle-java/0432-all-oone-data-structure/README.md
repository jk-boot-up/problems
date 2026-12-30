# 432. All O`one Data Structure

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/all-oone-data-structure/)

## Problem

Keep a count per string with `inc(key)`, `dec(key)` (a key at 0 disappears), `getMaxKey()` and `getMinKey()` (any such key, or `""`), each in O(1) average time.

**Example**
```
inc("hello"), inc("hello"), getMaxKey() → "hello", getMinKey() → "hello"
inc("leet"), getMaxKey() → "hello", getMinKey() → "leet"
```

**Constraints**
* up to `5 * 10^4` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-hash-map-with-a-scan](v1-hash-map-with-a-scan/README.md) | Hash map with a scan | `O(n)` | `O(n)` | [▶ animation](v1-hash-map-with-a-scan/animation/index.html) |
| [v2-linked-list-of-count-buckets](v2-linked-list-of-count-buckets/README.md) | Linked list of count buckets | `O(1)` | `O(n)` | [▶ animation](v2-linked-list-of-count-buckets/animation/index.html) |
