# 1293. Shortest Path in a Grid with Obstacles Elimination — v2: BFS that remembers spare removals

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/)

## Problem

In a grid of 0 (empty) and 1 (obstacle), walk from the top-left to the bottom-right in the four directions. You may remove up to `k` obstacles. Return the fewest steps, or -1.

**Example**
```
[[0,0,0],[1,1,0],[0,0,0],[0,1,1],[0,0,0]], k = 1 → 6
[[0,1,1],[1,1,1],[1,0,0]], k = 1                 → -1
```

**Constraints**
* `1 <= m, n <= 40`, `1 <= k <= m * n`

## Approach: BFS that remembers spare removals

> A cell is worth visiting again only if you arrive with more removals left than before.

**State with a budget.** BFS over `(row, col, removals left)` reaches each state with the fewest steps. For each cell store the most removals left on any visit so far; an arrival with no more than that
is useless, because the earlier visit was at least as good in both respects. If `k` covers the obstacles on a straight path (`k >= m + n - 3`), the answer
is simply `m + n - 2`.

* Time: **O(m · n · k)** — each cell is queued at most `k + 1` times.
* Space: **O(m · n)** — the best budget per cell, plus the queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1293/v2/ShortestPathObstacles.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1293/v2/ShortestPathObstaclesTest.java` | JUnit 6 tests |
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

* [v1-bfs-over-all-states](../v1-bfs-over-all-states/README.md): BFS over all states (`O(m · n · k)` time, `O(m · n · k)` space)
