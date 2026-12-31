# 1353. Maximum Number of Events That Can Be Attended — v1: Next free day with union–find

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

## Approach: Next free day with union–find

> Sort by end day and book the first free day at or after each start; a union–find skips over booked days.

**Book the earliest free day.** Handle events in order of end day. `next[d]` leads to the first free day `>= d`. If that day is within the event, book it and link
it to the following day. Path compression keeps lookups short.

* Time: **O(n log n + D)** — sorting, plus near-constant lookups over `D` days.
* Space: **O(D)** — one link per day.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1353/v1/MaxEventsAttended.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1353/v1/MaxEventsAttendedTest.java` | JUnit 6 tests |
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

* [v2-day-by-day-with-a-min-heap](../v2-day-by-day-with-a-min-heap/README.md): Day by day with a min-heap (`O(n log n)` time, `O(n)` space)
