# 815. Bus Routes — v2: BFS over buses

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

## Approach: BFS over buses

> Search level by level over buses instead of stops: each level is one more bus boarded.

**Each bus once.** Map every stop to the buses that serve it. From the current stops, board every bus not used yet and add all of its new stops to
the next level. The level at which `target` appears is the number of buses. Marking buses and stops as seen means each route is read once.

* Time: **O(L)** — `L` is the total length of all routes.
* Space: **O(L)** — the stop-to-bus map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0815/v2/BusRoutes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0815/v2/BusRoutesTest.java` | JUnit 6 tests |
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

* [v1-relax-the-cost-of-every-stop](../v1-relax-the-cost-of-every-stop/README.md): Relax the cost of every stop (`O(B · L)` time, `O(L)` space)
