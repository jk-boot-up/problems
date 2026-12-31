# 2054. Two Best Non-Overlapping Events — v2: Best finished event

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/two-best-non-overlapping-events/)

## Problem

`events[i] = [start, end, value]`, both ends included. Choose at most two events that do not overlap (the second starts after the first has ended) and return the largest sum of values.

**Example**
```
[[1,3,2],[4,5,2],[2,4,3]] → 4
[[1,3,2],[4,5,2],[1,5,5]] → 5
[[1,5,3],[1,5,1],[6,6,5]] → 8
```

**Constraints**
* `2 <= events.length <= 10^5`

## Approach: Best finished event

> Go through the events by start; the best value among those already finished is the partner.

**Two sorted orders.** Sort one copy by start and one by end. For each event by start, move the pointer in the second order over all events that ended before and keep their best value. The event together with this value is a candidate; 0 means attending only one.

* Time: **O(n log n)** — sorting; the scan is linear.
* Space: **O(n)** — the two copies.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2054/v2/TwoBestEvents.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2054/v2/TwoBestEventsTest.java` | JUnit 6 tests |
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

* [v1-all-pairs](../v1-all-pairs/README.md): All pairs (`O(n²)` time, `O(1)` space)
