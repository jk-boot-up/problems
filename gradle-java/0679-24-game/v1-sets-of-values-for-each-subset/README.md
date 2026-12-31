# 679. 24 Game — v1: Sets of values for each subset

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/24-game/)

## Problem

Four cards show numbers from 1 to 9. Return whether `+ - * /` and parentheses can combine all four to 24. Division is exact (not integer division); signs cannot be used as a unary minus, and digits cannot be joined.

**Example**
```
[4,1,8,7] → true   ((8 − 4) × (7 − 1))
[1,2,1,2] → false
```

**Constraints**
* exactly four cards

## Approach: Sets of values for each subset

> Compute all values that each subset of cards can produce.

**Combine subsets.** A set of cards is split into two parts in every way; each value of the first is combined with each value of the second. Fractions are stored as reduced pairs of whole numbers, so nothing is rounded.

* Time: **O(1)** — 15 subsets with a limited number of values.
* Space: **O(1)** — the sets of values.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0679/v1/TwentyFourGame.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0679/v1/TwentyFourGameTest.java` | JUnit 6 tests |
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

* [v2-combine-two-numbers-at-a-time](../v2-combine-two-numbers-at-a-time/README.md): Combine two numbers at a time (`O(1)` time, `O(1)` space)
