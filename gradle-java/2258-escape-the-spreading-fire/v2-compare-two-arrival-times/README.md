# 2258. Escape the Spreading Fire — v2: Compare two arrival times

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/escape-the-spreading-fire/)

## Problem

In the grid, 0 is grass, 1 is fire and 2 is a wall. You go from the upper left to the lower right cell, one cell per minute. After each of your moves, the fire spreads to all neighbouring grass cells. The goal may be reached in the same minute as the fire. Return the largest number of minutes you can wait before starting, `-1` if you cannot arrive, or `10^9` if you can wait forever.

**Example**
```
[[0,0,0,0],[0,1,2,0],[0,2,0,0]] → -1
[[0,0,0],[2,2,0],[1,2,0]]       → 1000000000
```

**Constraints**
* up to `2 * 10^4` cells

## Approach: Compare two arrival times

> Measure once for the person and once for the fire; the difference at the goal is the time to wait.

**Two searches.** If the fire can never reach the goal, waiting is free. If you cannot reach it, or the fire is faster, the answer is `-1`. Otherwise, `spare = fire − person` at the goal.
**Same minute.** With `spare` minutes of waiting, both arrive together. This is allowed only if the fire does not follow you on your last step: one neighbour of the goal must have a larger difference than `spare`. Otherwise, the answer is one less.

* Time: **O(m · n)** — two searches.
* Space: **O(m · n)** — two tables of times.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2258/v2/SpreadingFire.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2258/v2/SpreadingFireTest.java` | JUnit 6 tests |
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

* [v1-binary-search-over-the-waiting-time](../v1-binary-search-over-the-waiting-time/README.md): Binary search over the waiting time (`O(m · n · log(m · n))` time, `O(m · n)` space)
