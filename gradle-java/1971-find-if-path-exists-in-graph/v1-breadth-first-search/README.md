# 1971. Find if Path Exists in Graph — v1: Breadth-first search

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-if-path-exists-in-graph/)

## Problem

Given an undirected graph with `n` nodes and a list of edges, return whether there is a path from `source` to `destination`.

**Example**
```
n = 3, edges = [[0,1],[1,2],[2,0]], source = 0, destination = 2 → true
n = 6, edges = [[0,1],[0,2],[3,5],[5,4],[4,3]], source = 0, destination = 5 → false
```

**Constraints**
* `1 <= n <= 2 * 10^5`, up to `2 * 10^5` edges

## Approach: Breadth-first search

> Spread from the source and look whether the destination is reached.

**One search.** The neighbour lists contain each edge in both directions. This answers exactly one question; union–find can answer further ones without a new search.

* Time: **O(n + E)** — each node and each edge at most once per direction.
* Space: **O(n + E)** — neighbour lists, marks and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1971/v1/FindIfPathExists.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1971/v1/FindIfPathExistsTest.java` | JUnit 6 tests |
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

* [v2-union-find](../v2-union-find/README.md): Union–find (`O((n + E) · α(n))` time, `O(n)` space)
