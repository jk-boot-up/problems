# 815. Bus Routes — v1: Relax the cost of every stop

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/bus-routes/)

## Problem

`routes[i]` lists the stops that bus `i` repeats forever. Starting at stop `source`, return the fewest buses you must take to reach stop `target`,
or `-1`.

**Example**
```
routes = [[1,2,7],[3,6,7]], source = 1, target = 6                          → 2
routes = [[7,12],[4,5,15],[6],[15,19],[9,12,13]], source = 15, target = 12  → -1
```

**Constraints**
* up to `500` routes, `sum(routes[i].length) <= 10^5`

## Approach: Relax the cost of every stop

> Repeat: for each bus, its cheapest stop plus one bus is an upper bound for all its stops, until nothing changes.

**Bellman–Ford style.** Keep `cost[stop]`, the fewest buses to get there. For each route, find the cheapest stop on it; every other stop on the
route costs at most one bus more. Repeat full rounds until no cost drops. There can be at most one round per bus.

* Time: **O(B · L)** — `B` rounds over all `L` route entries.
* Space: **O(L)** — a cost per stop.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0815/v1/BusRoutes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0815/v1/BusRoutesTest.java` | JUnit 6 tests |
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

* [v2-bfs-over-buses](../v2-bfs-over-buses/README.md): BFS over buses (`O(L)` time, `O(L)` space)
