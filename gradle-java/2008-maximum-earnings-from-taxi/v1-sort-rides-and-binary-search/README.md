# 2008. Maximum Earnings From Taxi — v1: Sort rides and binary search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-earnings-from-taxi/)

## Problem

A taxi drives from point 1 to `n` without turning back. Ride `[start, end, tip]` pays `end - start + tip`. Only one passenger at a time is possible, but one may get in where another gets out. Return the largest earnings.

**Example**
```
n = 5, [[2,5,4],[1,5,1]]                                            → 7
n = 20, [[1,6,1],[3,10,2],[10,12,3],[11,12,2],[12,15,2],[13,18,1]] → 20
```

**Constraints**
* `n <= 10^5`, up to `3 * 10^4` rides

## Approach: Sort rides and binary search

> Treat it as weighted interval scheduling, independent of the length of the road.

**Weighted intervals.** Sort the rides by end. For each ride, find by binary search how many rides end at or before its start, and choose between taking and skipping it.

* Time: **O(r log r)** — sorting and one search per ride.
* Space: **O(r)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2008/v1/TaxiEarnings.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2008/v1/TaxiEarningsTest.java` | JUnit 6 tests |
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

* [v2-dp-over-the-road](../v2-dp-over-the-road/README.md): DP over the road (`O(n + r)` time, `O(n + r)` space)
