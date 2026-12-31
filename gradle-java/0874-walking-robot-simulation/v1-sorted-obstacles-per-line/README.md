# 874. Walking Robot Simulation — v1: Sorted obstacles per line

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/walking-robot-simulation/)

## Problem

A robot starts at `(0, 0)` facing north. Command -2 turns left, -1 turns right, and 1 to 9 walks that many steps, stopping in front of an obstacle. Return the largest squared distance from the origin ever reached.

**Example**
```
[4,-1,3], no obstacles          → 25
[4,-1,4,-2,4], obstacle (2, 4)  → 65
```

**Constraints**
* up to `10^4` commands and obstacles; an obstacle on the origin only blocks later returns

## Approach: Sorted obstacles per line

> Store the obstacles of each row and column sorted and jump directly to the next one.

**No single steps.** For a walk along a column, find the nearest obstacle in the direction of travel with a sorted set, and stop one cell before it. The cost does not depend on the number of steps, which matters if commands can be long.

* Time: **O((c + b) log b)** — one search per walk.
* Space: **O(b)** — the obstacles by row and by column.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0874/v1/WalkingRobot.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0874/v1/WalkingRobotTest.java` | JUnit 6 tests |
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

* [v2-set-of-obstacles](../v2-set-of-obstacles/README.md): Set of obstacles (`O(c + b)` time, `O(b)` space)
