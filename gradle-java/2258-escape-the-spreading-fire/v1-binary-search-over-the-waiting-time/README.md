# 2258. Escape the Spreading Fire — v1: Binary search over the waiting time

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

## Approach: Binary search over the waiting time

> If you can wait t minutes, you can also wait fewer; test single times.

**Really walk.** The times of the fire are computed once. For a waiting time, a search enters a cell only if you are there before the fire; at the goal, the same minute is enough. If waiting `m · n` minutes works, the fire never comes.

* Time: **O(m · n · log(m · n))** — one search per tested time.
* Space: **O(m · n)** — times and marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2258/v1/SpreadingFire.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2258/v1/SpreadingFireTest.java` | JUnit 6 tests |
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

* [v2-compare-two-arrival-times](../v2-compare-two-arrival-times/README.md): Compare two arrival times (`O(m · n)` time, `O(m · n)` space)
