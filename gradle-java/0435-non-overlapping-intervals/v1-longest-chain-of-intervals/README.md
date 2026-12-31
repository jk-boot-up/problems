# 435. Non-overlapping Intervals — v1: Longest chain of intervals

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Intervals &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/non-overlapping-intervals/)

## Problem

Return the minimum number of intervals to remove so the rest do not overlap (touching at an endpoint is fine).

**Example**
```
[[1,2],[2,3],[3,4],[1,3]] → 1
[[1,2],[1,2],[1,2]]       → 2
[[1,2],[2,3]]             → 0
```

**Constraints**
* `1 <= intervals.length <= 10^5`

## Approach: Longest chain of intervals

> Find how many intervals can stay, and remove the rest.

**DP over sorted starts.** `keep[i]` is the largest number of non-overlapping intervals that ends with interval `i`. It extends the best earlier interval that ends before `i` begins. This is the pattern of the longest increasing subsequence.

* Time: **O(n²)** — each pair is compared once.
* Space: **O(n)** — one number per interval.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0435/v1/NonOverlappingIntervals.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0435/v1/NonOverlappingIntervalsTest.java` | JUnit 6 tests |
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

* [v2-greedy-by-end](../v2-greedy-by-end/README.md): Greedy by end (`O(n log n)` time, `O(log n)` space)
