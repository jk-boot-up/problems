# 1743. Restore the Array From Adjacent Pairs — v2: Walk from an end

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/restore-the-array-from-adjacent-pairs/)

## Problem

Every pair of neighbours of a forgotten array of `n` unique numbers is given in `adjacentPairs`, in any order and direction. Return the array (either direction is accepted).

**Example**
```
[[2,1],[3,4],[3,2]]     → [1,2,3,4]
[[4,-2],[1,4],[-3,1]]   → [-2,4,1,-3]
```

**Constraints**
* `2 <= n <= 10^5`

## Approach: Walk from an end

> The numbers form a chain; the two ends appear in only one pair, so start there and follow neighbours.

**Follow the chain.** Map each number to its neighbours. A number with a single neighbour is an end. From there, the next number is always the neighbour that is not the one we came from.

* Time: **O(n)** — build the map and walk once.
* Space: **O(n)** — the map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1743/v2/RestoreArrayFromPairs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1743/v2/RestoreArrayFromPairsTest.java` | JUnit 6 tests |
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

* [v1-grow-the-chain-from-the-middle](../v1-grow-the-chain-from-the-middle/README.md): Grow the chain from the middle (`O(n²)` time, `O(n)` space)
