# 279. Perfect Squares — v1: Recursion

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/perfect-squares/)

## Problem

Return the least number of perfect squares (`1, 4, 9, 16, …`) that sum to `n`.

**Example**
```
12 → 3 (4 + 4 + 4),   13 → 2 (4 + 9)
```

**Constraints**
* `1 <= n <= 10^4`

## Approach: Recursion

> Subtract each possible square and solve the rest.

**Direct translation.** The number of squares for `n` is 1 plus the smallest result for `n - s·s`. The same rests are solved again and again.

* Time: **O(√nⁿ)** — an upper bound; up to `√n` calls per level.
* Space: **O(n)** — recursion depth, if only ones are subtracted.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0279/v1/PerfectSquares.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0279/v1/PerfectSquaresTest.java` | JUnit 6 tests |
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

* [v2-dp-over-amounts](../v2-dp-over-amounts/README.md): DP over amounts (`O(n·√n)` time, `O(n)` space)
* [v3-theorem-of-lagrange](../v3-theorem-of-lagrange/README.md): Theorem of Lagrange (`O(√n)` time, `O(1)` space)
