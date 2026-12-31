# 826. Most Profit Assigning Work — v1: Sort jobs and workers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/most-profit-assigning-work/)

## Problem

Job `i` has `difficulty[i]` and `profit[i]`. A worker can do one job whose difficulty is at most their ability `worker[j]`; the same job can be done by several workers. Return the largest total profit.

**Example**
```
difficulty = [2,4,6,8,10], profit = [10,20,30,40,50], worker = [4,5,6,7] → 100
difficulty = [85,47,57], profit = [24,66,99], worker = [40,25,25]        → 0
```

**Constraints**
* up to `10^4` jobs and workers, values up to `10^5`

## Approach: Sort jobs and workers

> Go through the workers by rising ability and add the jobs they can do.

**Two pointers.** For a stronger worker, all jobs of the weaker ones stay possible. The job pointer only moves forward and keeps the best profit so far.

* Time: **O(n log n + m log m)** — sorting.
* Space: **O(n + m)** — sorted copies.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0826/v1/MostProfitAssignment.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0826/v1/MostProfitAssignmentTest.java` | JUnit 6 tests |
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

* [v2-best-profit-for-each-ability](../v2-best-profit-for-each-ability/README.md): Best profit for each ability (`O(n + m + V)` time, `O(V)` space)
