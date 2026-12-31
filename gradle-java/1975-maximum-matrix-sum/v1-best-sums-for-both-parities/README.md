# 1975. Maximum Matrix Sum — v1: Best sums for both parities

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-matrix-sum/)

## Problem

One operation multiplies two neighbouring numbers of the matrix by `-1`. Return the largest possible sum after any number of operations.

**Example**
```
[[1,-1],[-1,1]]              → 4
[[1,2,3],[-1,-2,-3],[1,2,3]] → 16
```

**Constraints**
* `2 <= n <= 250`, values from `-10^5` to `10^5`

## Approach: Best sums for both parities

> For each number, choose its sign and keep the best sum with an even and an odd count of changes.

**DP with two states.** The operations can change exactly the sets of even size. So go through all numbers, keep or change each sign, and remember the best sum for an even and for an odd number of changes. The even one is the answer.

* Time: **O(n²)** — constant work per number.
* Space: **O(1)** — two values.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1975/v1/MaximumMatrixSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1975/v1/MaximumMatrixSumTest.java` | JUnit 6 tests |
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

* [v2-parity-of-the-negative-numbers](../v2-parity-of-the-negative-numbers/README.md): Parity of the negative numbers (`O(n²)` time, `O(1)` space)
