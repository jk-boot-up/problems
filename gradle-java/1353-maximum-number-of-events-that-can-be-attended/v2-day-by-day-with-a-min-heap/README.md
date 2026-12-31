# 1353. Maximum Number of Events That Can Be Attended — v2: Day by day with a min-heap

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-events-that-can-be-attended/)

## Problem

`events[i] = [start, end]` can be attended on any single day from `start` to `end`. You can attend one event per day. Return the maximum number of events
you can attend.

**Example**
```
[[1,2],[2,3],[3,4]]       → 3
[[1,2],[2,3],[3,4],[1,2]] → 4
```

**Constraints**
* `1 <= events.length <= 10^5`, `1 <= start <= end <= 10^5`

## Approach: Day by day with a min-heap

> Each day, attend the open event that ends soonest.

**Most urgent first.** Sort by start day. Move through the days with a heap of end days of the events already open. Each day: add the events that start, throw
away those that have ended, and attend the one with the earliest end. When the heap is empty, jump to the next start.

* Time: **O(n log n)** — sorting, plus one push and pop per event.
* Space: **O(n)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1353/v2/MaxEventsAttended.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1353/v2/MaxEventsAttendedTest.java` | JUnit 6 tests |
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

* [v1-next-free-day-with-union-find](../v1-next-free-day-with-union-find/README.md): Next free day with union–find (`O(n log n + D)` time, `O(D)` space)
