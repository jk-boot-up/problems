# 2239. Find Closest Number to Zero — v1: Sort by distance

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-closest-number-to-zero/)

## Problem

Return the number closest to 0; if two are equally close, return the larger one.

**Example**
```
[-4,-2,1,4,8] → 1
[2,-1,1]      → 1
```

**Constraints**
* `1 <= n <= 1000`

## Approach: Sort by distance

> Put the numbers in the wanted order and take the first.

**Comparator.** Sort by absolute value, then by the number in falling order. More work than necessary, but the rule is written down directly.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the boxed numbers.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2239/v1/ClosestToZero.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2239/v1/ClosestToZeroTest.java` | JUnit 6 tests |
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

* [v2-one-pass-with-two-criteria](../v2-one-pass-with-two-criteria/README.md): One pass with two criteria (`O(n)` time, `O(1)` space)
