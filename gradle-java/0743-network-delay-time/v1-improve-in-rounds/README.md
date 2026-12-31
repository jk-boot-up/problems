# 743. Network Delay Time — v1: Improve in rounds

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/network-delay-time/)

## Problem

`times[i] = [u, v, w]` is a directed edge from node `u` to `v` taking `w` time. A signal starts at node `k`. Return the time for all `n`
nodes to receive it, or `-1` if some node never does.

**Example**
```
times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2 → 2
times = [[1,2,1]], n = 2, k = 2                  → -1
```

**Constraints**
* `1 <= k <= n <= 100`; `1 <= times.length <= 6000`; `0 <= w <= 100`

## Approach: Improve in rounds

> Bellman–Ford: go through all connections until no arrival gets earlier.

**Relaxation.** All arrival times are unknown at first, except for the start. A connection improves its target if the way over it is shorter. After at most `V - 1` rounds, all times are final.

* Time: **O(V · E)** — `V - 1` rounds over `E` connections in the worst case.
* Space: **O(V)** — the arrival times.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0743/v1/NetworkDelayTime.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0743/v1/NetworkDelayTimeTest.java` | JUnit 6 tests |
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

* [v2-dijkstra-with-a-heap](../v2-dijkstra-with-a-heap/README.md): Dijkstra with a heap (`O(E log V)` time, `O(V + E)` space)
