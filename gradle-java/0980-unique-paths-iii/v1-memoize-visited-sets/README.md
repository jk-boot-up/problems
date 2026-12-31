# 980. Unique Paths III — v1: Memoize visited sets

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-paths-iii/)

## Problem

In the grid, 1 is the start, 2 the end, 0 a free cell and -1 an obstacle. Return the number of paths from start to end (moving in four directions) that visit every cell without an obstacle exactly once.

**Example**
```
[[1,0,0,0],[0,0,0,0],[0,0,2,-1]] → 2
[[1,0,0,0],[0,0,0,0],[0,0,0,2]]  → 4
[[0,1],[2,0]]                    → 0
```

**Constraints**
* at most `20` cells

## Approach: Memoize visited sets

> Different walks can visit the same cells and end at the same place; count their continuations once.

**Bit mask DP.** The state is the current cell and the set of visited cells as bits. The number of ways to complete the path depends only on this state.

* Time: **O(4 · N · 2^N)** — `N` cells, all sets in the worst case.
* Space: **O(N · 2^N)** — only reached states are stored.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0980/v1/UniquePathsThree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0980/v1/UniquePathsThreeTest.java` | JUnit 6 tests |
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

* [v2-walk-and-count-the-free-cells](../v2-walk-and-count-the-free-cells/README.md): Walk and count the free cells (`O(3^(m · n))` time, `O(m · n)` space)
