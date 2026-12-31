# 1552. Magnetic Force Between Two Balls — v1: Try every distance downwards

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/magnetic-force-between-two-balls/)

## Problem

Put `m` balls into baskets at different `position`s so that the smallest distance between any two balls is as large as possible. Return that distance.

**Example**
```
[1,2,3,4,7], m = 3              → 3
[5,4,3,2,1,1000000000], m = 2   → 999999999
```

**Constraints**
* `2 <= m <= position.length <= 10^5`

## Approach: Try every distance downwards

> Start from the largest possible distance and go down until the balls fit.

**Linear search.** The same greedy check, for one distance after another.

* Time: **O(n · R)** — up to `R` distances.
* Space: **O(1)** — besides sorting.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1552/v1/MagneticForce.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1552/v1/MagneticForceTest.java` | JUnit 6 tests |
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

* [v2-binary-search-on-the-distance](../v2-binary-search-on-the-distance/README.md): Binary search on the distance (`O(n log n + n log R)` time, `O(1)` space)
