# 539. Minimum Time Difference — v1: Sort the times

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-time-difference/)

## Problem

Return the smallest difference in minutes between any two of the times `"HH:MM"`. The clock wraps around at midnight.

**Example**
```
["23:59","00:00"]         → 1
["00:00","23:59","00:00"] → 0
```

**Constraints**
* `2 <= timePoints.length <= 2 * 10^4`

## Approach: Sort the times

> After sorting, only neighbours can be closest.

**Independent of the range.** Convert to minutes, sort, compare neighbours, and finally the last with the first plus one day.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the minutes.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0539/v1/MinimumTimeDifference.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0539/v1/MinimumTimeDifferenceTest.java` | JUnit 6 tests |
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

* [v2-mark-the-minutes-of-the-day](../v2-mark-the-minutes-of-the-day/README.md): Mark the minutes of the day (`O(n)` time, `O(1)` space)
