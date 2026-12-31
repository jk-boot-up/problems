# 1802. Maximum Value at a Given Index in a Bounded Array — v1: Raise layer by layer

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-value-at-a-given-index-in-a-bounded-array/)

## Problem

Build an array of `n` positive integers in which neighbours differ by at most 1 and the sum is at most `maxSum`. Return the largest possible `nums[index]`.

**Example**
```
n = 4, index = 2, maxSum = 6  → 2   ([1,2,2,1] or [1,1,2,1])
n = 6, index = 1, maxSum = 10 → 3
```

**Constraints**
* `1 <= n <= maxSum <= 10^9`

## Approach: Raise layer by layer

> Start with ones everywhere and put wider and wider layers below the peak.

**Pyramid.** The first extra unit goes to the peak alone, the next layer covers three cells, then five, cut off at the borders. When a layer covers the whole array, the rest is divided by `n`.

* Time: **O(min(n, √maxSum))** — the layers get wider with each step; at most `n` until all cells are covered.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1802/v1/BoundedArrayMaximum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1802/v1/BoundedArrayMaximumTest.java` | JUnit 6 tests |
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

* [v2-search-the-peak-value](../v2-search-the-peak-value/README.md): Search the peak value (`O(log maxSum)` time, `O(1)` space)
