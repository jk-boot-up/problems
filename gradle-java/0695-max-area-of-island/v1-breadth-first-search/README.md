# 695. Max Area of Island — v1: Breadth-first search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-area-of-island/)

## Problem

In a binary grid, an island is a group of `1`s connected 4-directionally. Return the area of the largest island (0 if none).

**Example**
```
A grid with islands of sizes 1, 3, 4 and 6 → 6
```

**Constraints**
* `1 <= m, n <= 50`

## Approach: Breadth-first search

> Visit each island in rings with a queue and count its cells.

**Queue instead of recursion.** Each unvisited land cell starts a search. Cells are marked when they enter the queue, so none is counted twice. Large islands cannot overflow the call stack.

* Time: **O(m · n)** — each cell enters the queue at most once.
* Space: **O(m · n)** — marks and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0695/v1/MaxAreaOfIsland.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0695/v1/MaxAreaOfIslandTest.java` | JUnit 6 tests |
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

* [v2-dfs-flood-fill](../v2-dfs-flood-fill/README.md): DFS flood fill (`O(m·n)` time, `O(m·n)` space)
