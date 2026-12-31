# 888. Fair Candy Swap — v2: Look up the needed partner

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/fair-candy-swap/)

## Problem

Alice and Bob have boxes with candies and different totals. Each gives one box to the other so that both have the same total afterwards. Return `[Alice's box, Bob's box]`; any valid answer will do.

**Example**
```
alice = [1,1], bob = [2,2] → [1,2]
alice = [1,2], bob = [2,3] → [1,2]
alice = [2], bob = [1,3]   → [2,3]
```

**Constraints**
* up to `10^4` boxes each; an answer exists

## Approach: Look up the needed partner

> The difference of the sums fixes which box Bob must give for each of Alice's.

**Solve for y.** Alice gives `x` and gets `y`: `A - x + y = B - y + x`, so `y = x + (B - A) / 2`. Store Bob's sizes in a set and test each `x`.

* Time: **O(n + m)** — sums, set and one lookup per box.
* Space: **O(m)** — Bob's sizes.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0888/v2/FairCandySwap.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0888/v2/FairCandySwapTest.java` | JUnit 6 tests |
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

* [v1-try-all-pairs](../v1-try-all-pairs/README.md): Try all pairs (`O(n · m)` time, `O(1)` space)
