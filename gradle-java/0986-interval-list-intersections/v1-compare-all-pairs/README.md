# 986. Interval List Intersections — v1: Compare all pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/interval-list-intersections/)

## Problem

Two lists of closed intervals are each sorted and free of overlaps. Return the intersection of the two lists.

**Example**
```
A = [[0,2],[5,10],[13,23],[24,25]], B = [[1,5],[8,12],[15,24],[25,26]]
→ [[1,2],[5,5],[8,10],[15,23],[24,24],[25,25]]
```

**Constraints**
* up to `1000` intervals per list

## Approach: Compare all pairs

> Intersect every interval of one list with every interval of the other.

**Brute force.** Because both lists are sorted, going through them in order also produces the intersections in order.

* Time: **O(m · n)** — all pairs.
* Space: **O(1)** — besides the output.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0986/v1/IntervalIntersections.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0986/v1/IntervalIntersectionsTest.java` | JUnit 6 tests |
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

* [v2-two-pointers](../v2-two-pointers/README.md): Two pointers (`O(m + n)` time, `O(1)` space)
