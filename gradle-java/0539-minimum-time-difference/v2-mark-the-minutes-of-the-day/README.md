# 539. Minimum Time Difference — v2: Mark the minutes of the day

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

## Approach: Mark the minutes of the day

> A day has only 1440 minutes, so marks replace sorting.

**Buckets.** Mark every minute that occurs; a minute that is marked twice gives 0. Then walk through the day and compare neighbouring marks. The last and the first mark are neighbours across midnight.

* Time: **O(n)** — plus a walk over 1440 minutes.
* Space: **O(1)** — 1440 marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0539/v2/MinimumTimeDifference.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0539/v2/MinimumTimeDifferenceTest.java` | JUnit 6 tests |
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

* [v1-sort-the-times](../v1-sort-the-times/README.md): Sort the times (`O(n log n)` time, `O(n)` space)
