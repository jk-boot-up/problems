# 1094. Car Pooling — v2: Heap of running trips

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/car-pooling/)

## Problem

A car with `capacity` empty seats drives east only. `trips[i] = [passengers, from, to]` picks up passengers at `from` and drops them at
`to`. Return whether every trip can be served.

**Example**
```
trips = [[2,1,5],[3,3,7]], capacity = 4 → false
trips = [[2,1,5],[3,3,7]], capacity = 5 → true
```

**Constraints**
* `1 <= trips.length <= 1000`, `0 <= from < to <= 1000`

## Approach: Heap of running trips

> Go through the trips by start and let passengers out in time.

**Simulation.** Sort by start. Before new passengers get in, remove all trips from the heap whose end has been reached. The heap is ordered by the end, so they are on top.

* Time: **O(n log n)** — sorting, and each trip enters and leaves the heap once.
* Space: **O(n)** — sorted copy and heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1094/v2/CarPooling.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1094/v2/CarPoolingTest.java` | JUnit 6 tests |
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

* [v1-count-at-each-boarding](../v1-count-at-each-boarding/README.md): Count at each boarding (`O(n²)` time, `O(1)` space)
* [v3-difference-array-sweep](../v3-difference-array-sweep/README.md): Difference array sweep (`O(n + L)` time, `O(L)` space)
