# 929. Unique Email Addresses

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-email-addresses/)

## Problem

In the part before `@`, dots are ignored and everything from the first `+` on is ignored. The domain counts as it is. Return how many different addresses receive mail.

**Example**
```
["test.email+alex@leetcode.com","test.e.mail+bob.cathy@leetcode.com","testemail+david@lee.tcode.com"] → 2
["a@leetcode.com","b@leetcode.com","c@leetcode.com"] → 3
```

**Constraints**
* up to `100` addresses with up to `100` characters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-with-all-earlier-ones](v1-compare-with-all-earlier-ones/README.md) | Compare with all earlier ones | `O(n² · l)` | `O(1)` | [▶ animation](v1-compare-with-all-earlier-ones/animation/index.html) |
| [v2-normal-form-in-a-set](v2-normal-form-in-a-set/README.md) | Normal form in a set | `O(L)` | `O(L)` | [▶ animation](v2-normal-form-in-a-set/animation/index.html) |
