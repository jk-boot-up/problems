# 1094. Car Pooling — v1: Count at each boarding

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

## Approach: Count at each boarding

> The car can only become too full where somebody gets in.

**Brute force.** For the start of each trip, add the passengers of all trips that are running at this place. A trip that ends there does not count any more.

* Time: **O(n²)** — all pairs of trips.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1094/v1/CarPooling.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1094/v1/CarPoolingTest.java` | JUnit 6 tests |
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

* [v2-heap-of-running-trips](../v2-heap-of-running-trips/README.md): Heap of running trips (`O(n log n)` time, `O(n)` space)
* [v3-difference-array-sweep](../v3-difference-array-sweep/README.md): Difference array sweep (`O(n + L)` time, `O(L)` space)
