# 174. Dungeon Game — v2: DP from the end

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/dungeon-game/)

## Problem

A knight walks from the top-left to the bottom-right room, only right or down. Each room changes his health by `dungeon[r][c]`. His health must always stay at 1 or more. Return the smallest starting health that is enough.

**Example**
```
[[-2,-3,3],[-5,-10,1],[10,30,-5]] → 7
[[0]]                             → 1
```

**Constraints**
* `1 <= m, n <= 200`, `-1000 <= dungeon[r][c] <= 1000`

## Approach: DP from the end

> Ask how much health is needed on entering a room, working backwards from the princess.

**Backwards.** Going forwards, both the sum and the lowest point matter. Backwards one number is enough: `need` in a room is the smaller need of the two next rooms minus the room's value, but at least 1. A single row is enough to store it.

* Time: **O(m · n)** — each room once.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0174/v2/DungeonGame.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0174/v2/DungeonGameTest.java` | JUnit 6 tests |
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

* [v1-binary-search-the-starting-health](../v1-binary-search-the-starting-health/README.md): Binary search the starting health (`O(m · n · log V)` time, `O(n)` space)
