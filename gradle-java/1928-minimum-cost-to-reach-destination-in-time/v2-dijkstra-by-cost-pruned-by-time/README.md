# 1928. Minimum Cost to Reach Destination in Time — v2: Dijkstra by cost, pruned by time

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

## Approach: Dijkstra by cost, pruned by time

> Expand the cheapest state first; a city is worth visiting again only if it is reached faster than ever before.

**Two goals.** The heap delivers states `(cost, time, city)` by cost, then time. Whenever a city is taken out with a later or equal time than an earlier, cheaper visit, the state is useless. The first arrival at the destination is the cheapest within the time limit.

* Time: **O(E · T · log(E · T))** — each city can improve its time at most `T = maxTime` times.
* Space: **O(E · T)** — states in the heap in the worst case.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1928/v2/MinCostInTime.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1928/v2/MinCostInTimeTest.java` | JUnit 6 tests |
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

* [v1-dp-over-time](../v1-dp-over-time/README.md): DP over time (`O(T · E)` time, `O(T · n)` space)
