# 56. Merge Intervals — v2: Sort, then sweep

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Intervals &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/merge-intervals/)

## Problem

Given an array of `intervals` where `intervals[i] = [start, end]`, merge all overlapping intervals and return the
non-overlapping intervals that cover exactly the same ranges.

**Example 1**
```
Input:  [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
```

**Example 2**
```
Input:  [[1,4],[4,5]]
Output: [[1,5]]   (touching intervals overlap)
```

**Constraints**
* `1 <= intervals.length <= 10^4`; `0 <= start <= end <= 10^4`

## Approach: Sort, then sweep

> Sort by start; each interval either overlaps the last merged one (extend it) or starts a new one.

**Sort and sweep.** Sort by start. Keep the last merged interval; if the next start is `<=` its end, extend the end to the
maximum of both ends. Otherwise append the next interval as a new merged interval.

* Time: **O(n log n)** — sorting; the sweep is linear.
* Space: **O(n)** — the output (plus the sort's stack).

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0056/v2/MergeIntervals.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0056/v2/MergeIntervalsTest.java` | JUnit 6 tests |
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

* [v1-insert-one-after-the-other](../v1-insert-one-after-the-other/README.md): Insert one after the other (`O(n²)` time, `O(n)` space)
