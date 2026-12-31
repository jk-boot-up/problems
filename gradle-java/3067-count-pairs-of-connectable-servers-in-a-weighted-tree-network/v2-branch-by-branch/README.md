# 3067. Count Pairs of Connectable Servers in a Weighted Tree Network — v2: Branch by branch

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-pairs-of-connectable-servers-in-a-weighted-tree-network/)

## Problem

A tree connects the servers `0 … n-1` with weighted edges. Two servers `a < b`, both different from `c`, are connectable through `c` if their distances to `c` are divisible by `signalSpeed` and their ways to `c` share no edge. Return the number of such pairs for each `c`.

**Example**
```
[[0,1,1],[1,2,5],[2,3,13],[3,4,9],[4,5,2]], speed = 1 → [0,4,6,6,4,0]
[[0,6,3],[6,5,3],[0,3,1],[3,2,7],[3,1,6],[3,4,2]], speed = 3 → [2,0,0,0,0,0,2]
```

**Constraints**
* `2 <= n <= 1000`

## Approach: Branch by branch

> For each center, count the servers with a fitting distance in every branch and multiply.

**Different branches.** The ways share no edge exactly if `a` and `b` lie in different branches of `c`. A depth-first search counts the fitting servers in each branch. Each new branch with `x` servers forms `x · before` pairs with the branches already counted.

* Time: **O(n²)** — one complete search per center.
* Space: **O(n)** — lists and recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3067/v2/ConnectableServers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3067/v2/ConnectableServersTest.java` | JUnit 6 tests |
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

* [v1-distances-between-all-servers](../v1-distances-between-all-servers/README.md): Distances between all servers (`O(n³)` time, `O(n²)` space)
