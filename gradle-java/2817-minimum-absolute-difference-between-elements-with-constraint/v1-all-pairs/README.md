# 2817. Minimum Absolute Difference Between Elements With Constraint — v1: All pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-absolute-difference-between-elements-with-constraint/)

## Problem

Return the smallest absolute difference between two elements of `nums` whose indices are at least `x` apart.

**Example**
```
[4,3,2,4], x = 2     → 0
[5,3,2,10,15], x = 1 → 1
[1,2,3,4], x = 3     → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= x < nums.length`

## Approach: All pairs

> Compare every two elements that are far enough apart.

**Brute force.** For each `i`, try every `j >= i + x`.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2817/v1/MinDifferenceWithDistance.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2817/v1/MinDifferenceWithDistanceTest.java` | JUnit 6 tests |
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

* [v2-sorted-set-that-lags-behind](../v2-sorted-set-that-lags-behind/README.md): Sorted set that lags behind (`O(n log n)` time, `O(n)` space)
