# 811. Subdomain Visit Count

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subdomain-visit-count/)

## Problem

Each entry is `"count domain"`. A visit to `discuss.leetcode.com` also counts for `leetcode.com` and `com`. Return the total counts of all domains in the same format, in any order.

**Example**
```
["9001 discuss.leetcode.com"] → ["9001 discuss.leetcode.com","9001 leetcode.com","9001 com"]
```

**Constraints**
* up to `100` entries with two or three parts

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-trie-from-right-to-left](v1-trie-from-right-to-left/README.md) | Trie from right to left | `O(L)` | `O(L)` | [▶ animation](v1-trie-from-right-to-left/animation/index.html) |
| [v2-count-every-suffix](v2-count-every-suffix/README.md) | Count every suffix | `O(L)` | `O(L)` | [▶ animation](v2-count-every-suffix/animation/index.html) |
