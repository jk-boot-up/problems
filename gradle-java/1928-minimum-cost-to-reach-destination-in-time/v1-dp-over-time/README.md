# 1928. Minimum Cost to Reach Destination in Time — v1: DP over time

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-reach-destination-in-time/)

## Problem

Roads `[x, y, time]` connect cities. Passing a city `j` costs `passingFees[j]`, also for the start 0 and the destination `n - 1`. Return the smallest cost to get from 0 to `n - 1` within `maxTime` minutes, or -1.

**Example**
```
maxTime = 30, edges = [[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]],
fees = [5,1,2,20,20,3] → 11   (0, 1, 2, 5)
maxTime = 29, same map → 48   (0, 3, 4, 5)
```

**Constraints**
* `maxTime, n, edges.length <= 1000`

## Approach: DP over time

> For every minute, store the smallest cost to be in each city at that time.

**Table by minutes.** `cost[t][city]` is the smallest cost of arriving exactly at minute `t`. Fill it minute by minute, using every road in both directions. Travel times are positive, so earlier rows are complete.

* Time: **O(T · E)** — all roads for every minute.
* Space: **O(T · n)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1928/v1/MinCostInTime.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1928/v1/MinCostInTimeTest.java` | JUnit 6 tests |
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

* [v2-dijkstra-by-cost-pruned-by-time](../v2-dijkstra-by-cost-pruned-by-time/README.md): Dijkstra by cost, pruned by time (`O(E · T · log(E · T))` time, `O(E · T)` space)
