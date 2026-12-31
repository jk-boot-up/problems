# 1797. Design Authentication Manager — v2: Expiry order with a linked queue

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

## Approach: Expiry order with a linked queue

> All tokens live equally long, so the order of renewal is the order of expiry: drop dead tokens from the front.

**Queue with stale entries.** Time only moves forward and every token lives equally long, so a queue of `(id, expiry)` in call order is sorted by expiry. A map
holds each token's *current* expiry. Before any action, pop entries from the front that have expired; delete the token only if the popped entry is its
current one (a renewed token has a newer entry further back).

* Time: **O(1)** — amortized: every entry is pushed and popped once.
* Space: **O(n)** — live tokens and stale entries.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1797/v2/AuthenticationManager.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1797/v2/AuthenticationManagerTest.java` | JUnit 6 tests |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone Gradle 9.8.2 project. Only a JDK is needed to start Gradle; JDK 25 is downloaded
automatically if it is missing.

```bash
./gradlew test
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-check-every-token-on-count](../v1-check-every-token-on-count/README.md): Check every token on count (`O(n)` time, `O(n)` space)
