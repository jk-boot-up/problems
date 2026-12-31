# 2065. Maximum Path Quality of a Graph — v1: Walk in all directions

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-path-quality-of-a-graph/)

## Problem

A path starts and ends at node 0 and takes at most `maxTime` seconds; nodes and edges can be used several times. Its quality is the sum of the values of all different nodes on it. Return the largest quality. Each node has at most four edges, and each edge takes at least 10 seconds.

**Example**
```
values = [0,32,10,43], [[0,1,10],[1,2,15],[0,3,10]], maxTime = 49 → 75
```

**Constraints**
* up to `1000` nodes and `2000` edges, `10 <= time, maxTime <= 100`

## Approach: Walk in all directions

> Follow every edge as long as there is time and check at node 0.

**Plain backtracking.** No preparation; the quality only counts when the walk is back at node 0. Many walks end somewhere without having enough time to return.

* Time: **O(4^(T/10))** — at most ten edges with four choices each.
* Space: **O(n + m)** — the graph.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2065/v1/MaximumPathQuality.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2065/v1/MaximumPathQualityTest.java` | JUnit 6 tests |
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

* [v2-walk-only-if-there-is-time-to-return](../v2-walk-only-if-there-is-time-to-return/README.md): Walk only if there is time to return (`O(4^(T/10))` time, `O(n + m)` space)
