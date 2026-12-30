# 1797. Design Authentication Manager

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-authentication-manager/)

## Problem

Tokens expire `timeToLive` seconds after they are generated or renewed. Implement `generate(id, now)`, `renew(id, now)` (ignored for missing or expired tokens) and
`countUnexpiredTokens(now)`. A token expiring at time `t` is already dead at time `t`. Times strictly increase.

**Example**
```
timeToLive = 5
renew("aaa",1) ignored, generate("aaa",2), count(6) → 1
generate("bbb",7), renew("aaa",8) ignored (expired at 7), renew("bbb",10), count(15) → 0
```

**Constraints**
* up to `2000` calls of each kind

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-every-token-on-count](v1-check-every-token-on-count/README.md) | Check every token on count | `O(n)` | `O(n)` | [▶ animation](v1-check-every-token-on-count/animation/index.html) |
| [v2-expiry-order-with-a-linked-queue](v2-expiry-order-with-a-linked-queue/README.md) | Expiry order with a linked queue | `O(1)` | `O(n)` | [▶ animation](v2-expiry-order-with-a-linked-queue/animation/index.html) |
