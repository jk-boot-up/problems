# 535. Encode and Decode TinyURL

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/encode-and-decode-tinyurl/)

## Problem

Design `encode(longUrl)`, which returns a short URL, and `decode(shortUrl)`, which returns the original one. How the short code is made is up to you.

**Example**
```
encode("https://leetcode.com/problems/design-tinyurl") → "http://tinyurl.com/…"
decode(that)                                          → the original URL
```

**Constraints**
* `1 <= url.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-random-codes](v1-random-codes/README.md) | Random codes | `O(L)` | `O(n · L)` | [▶ animation](v1-random-codes/animation/index.html) |
| [v2-counter-in-base-62](v2-counter-in-base-62/README.md) | Counter in base 62 | `O(L)` | `O(n · L)` | [▶ animation](v2-counter-in-base-62/animation/index.html) |
