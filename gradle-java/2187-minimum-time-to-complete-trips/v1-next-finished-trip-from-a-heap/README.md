# 2187. Minimum Time to Complete Trips — v1: Next finished trip from a heap

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-time-to-complete-trips/)

## Problem

Bus `i` needs `time[i]` per trip and drives without pause; all buses drive independently. Return the shortest time in which they complete at least `totalTrips` trips together.

**Example**
```
time = [1,2,3], totalTrips = 5 → 3
time = [2], totalTrips = 1     → 2
```

**Constraints**
* `1 <= time.length <= 10^5`, `1 <= time[i], totalTrips <= 10^7`

## Approach: Next finished trip from a heap

> Take the trip that ends first, again and again.

**Simulation.** The heap holds the end of the current trip of each bus. The end of trip number `totalTrips` is the answer.

* Time: **O(k log n)** — one heap operation for each of the `k` trips.
* Space: **O(n)** — one entry per bus.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2187/v1/MinimumTripTime.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2187/v1/MinimumTripTimeTest.java` | JUnit 6 tests |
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

* [v2-search-the-time](../v2-search-the-time/README.md): Search the time (`O(n log(min · total))` time, `O(1)` space)
