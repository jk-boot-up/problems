# 1189. Maximum Number of Balloons

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-balloons/)

## Problem

Using each character of `text` at most once, how many times can you form the word `"balloon"`?

**Example**
```
"nlaebolko" → 1,   "loonbalxballpoon" → 2,   "leetcode" → 0
```

**Constraints**
* `1 <= text.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-take-out-one-word-after-the-other](v1-take-out-one-word-after-the-other/README.md) | Take out one word after the other | `O(n²)` | `O(n)` | [▶ animation](v1-take-out-one-word-after-the-other/animation/index.html) |
| [v2-letter-counts](v2-letter-counts/README.md) | Letter counts | `O(n)` | `O(1)` | [▶ animation](v2-letter-counts/animation/index.html) |
