# 630. Course Schedule III — v2: Replace the longest course

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/course-schedule-iii/)

## Problem

`courses[i] = [duration, lastDay]`: a course takes `duration` days without interruption and must be finished by `lastDay`. Only one at a time is possible, starting on day 1. Return the largest number of courses.

**Example**
```
[[100,200],[200,1300],[1000,1250],[2000,3200]] → 3
[[3,2],[4,3]]                                  → 0
```

**Constraints**
* `1 <= courses.length <= 10^4`

## Approach: Replace the longest course

> Take courses by deadline; if the time does not suffice, drop the longest one taken.

**Earliest deadline first.** Any set of courses that can be taken can also be taken in the order of the deadlines. Take each course; if the total time then exceeds its deadline, remove the longest one so far. The number stays the same, and the time gets as short as possible for the future.

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0630/v2/CourseSchedule.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0630/v2/CourseScheduleTest.java` | JUnit 6 tests |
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

* [v1-shortest-time-per-number-of-courses](../v1-shortest-time-per-number-of-courses/README.md): Shortest time per number of courses (`O(n²)` time, `O(n)` space)
