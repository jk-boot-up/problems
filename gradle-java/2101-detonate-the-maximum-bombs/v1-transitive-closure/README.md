# 2101. Detonate the Maximum Bombs — v1: Transitive closure

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/detonate-the-maximum-bombs/)

## Problem

`bombs[i] = [x, y, r]`. A detonating bomb sets off every bomb whose centre is within its radius, and those go on in the same way. Return the most bombs that detonate if you start one.

**Example**
```
[[2,1,3],[6,1,4]]                            → 2
[[1,1,5],[10,10,5]]                          → 1
[[1,2,3],[2,3,1],[3,4,2],[4,5,3],[5,6,4]]    → 5
```

**Constraints**
* up to `100` bombs, values up to `10^5`

## Approach: Transitive closure

> Compute for all pairs whether one bomb finally sets off the other.

**Warshall's algorithm.** Start with the direct edges. For every middle bomb `m`, a bomb that reaches `m` also reaches everything `m` reaches. At the end, count the entries in each row.

* Time: **O(n³)** — three nested loops.
* Space: **O(n²)** — the matrix.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2101/v1/DetonateBombs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2101/v1/DetonateBombsTest.java` | JUnit 6 tests |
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

* [v2-dfs-from-every-bomb](../v2-dfs-from-every-bomb/README.md): DFS from every bomb (`O(n³)` time, `O(n)` space)
