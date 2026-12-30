# 2468. Split Message Based on Limit

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/split-message-based-on-limit/)

## Problem

Split `message` into parts with the suffix `<a/b>` (part `a` of `b`). All parts have exactly the length `limit`, only the last one may be shorter. Use as few parts as possible; return an empty array if it is impossible.

**Example**
```
"short message", limit = 15 → ["short mess<1/2>","age<2/2>"]
```

**Constraints**
* up to `10^4` letters and spaces, `1 <= limit <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-really-split-every-time](v1-really-split-every-time/README.md) | Really split every time | `O(n²)` | `O(n)` | [▶ animation](v1-really-split-every-time/animation/index.html) |
| [v2-find-the-number-of-parts-first](v2-find-the-number-of-parts-first/README.md) | Find the number of parts first | `O(n)` | `O(n)` | [▶ animation](v2-find-the-number-of-parts-first/animation/index.html) |
