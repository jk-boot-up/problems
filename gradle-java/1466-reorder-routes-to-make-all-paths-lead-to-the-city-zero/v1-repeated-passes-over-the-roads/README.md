# 1466. Reorder Routes to Make All Paths Lead to the City Zero — v1: Repeated passes over the roads

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reorder-routes-to-make-all-paths-lead-to-the-city-zero/)

## Problem

`n` cities form a tree of `n - 1` one-way roads `connections[i] = [a, b]` (from `a` to `b`). Return the minimum number of roads to reverse
so that every city can reach city 0.

**Example**
```
n = 6, connections = [[0,1],[1,3],[2,3],[4,0],[4,5]] → 3
n = 5, connections = [[1,0],[1,2],[3,2],[3,4]]       → 2
```

**Constraints**
* `2 <= n <= 5 * 10^4`

## Approach: Repeated passes over the roads

> Grow the set of reached cities until it contains all.

**Without a graph.** A road with exactly one reached end leads to a new city. If the road points away from the reached side, it must be turned around. One pass can miss roads that become usable later, so the passes are repeated.

* Time: **O(n²)** — up to `n` passes over `n - 1` roads.
* Space: **O(n)** — one mark per city.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1466/v1/ReorderRoutes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1466/v1/ReorderRoutesTest.java` | JUnit 6 tests |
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

* [v2-dfs-from-city-0-counting-outward-roads](../v2-dfs-from-city-0-counting-outward-roads/README.md): DFS from city 0 counting outward roads (`O(n)` time, `O(n)` space)
