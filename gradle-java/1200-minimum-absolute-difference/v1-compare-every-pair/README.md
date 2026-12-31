# 1200. Minimum Absolute Difference — v1: Compare every pair

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-absolute-difference/)

## Problem

Given distinct integers `arr`, return every pair `[a, b]` with `a < b` whose difference is the minimum over all pairs, in ascending order.

**Example**
```
[4,2,1,3]                   → [[1,2],[2,3],[3,4]]
[1,3,6,10,15]               → [[1,3]]
[3,8,-10,23,19,-4,-14,27]   → [[-14,-10],[19,23],[23,27]]
```

**Constraints**
* `2 <= arr.length <= 10^5`, `-10^6 <= arr[i] <= 10^6`

## Approach: Compare every pair

> Compute the difference of all pairs, keep those equal to the minimum, and sort them.

**Brute force.** Check all `n(n-1)/2` pairs, resetting the list on a smaller difference. Sort the surviving pairs at the end.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the answer.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1200/v1/MinimumAbsDifference.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1200/v1/MinimumAbsDifferenceTest.java` | JUnit 6 tests |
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

* [v2-sort-and-compare-neighbours](../v2-sort-and-compare-neighbours/README.md): Sort and compare neighbours (`O(n log n)` time, `O(n)` space)
