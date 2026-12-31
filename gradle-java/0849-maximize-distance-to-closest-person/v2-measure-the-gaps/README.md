# 849. Maximize Distance to Closest Person — v2: Measure the gaps

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-distance-to-closest-person/)

## Problem

`seats[i]` is 1 if taken, 0 if empty. At least one seat is taken and one is empty. Choose an empty seat with the largest distance to the closest person and return that distance.

**Example**
```
[1,0,0,0,1,0,1] → 2
[1,0,0,0]       → 3
[0,1]           → 1
```

**Constraints**
* `2 <= seats.length <= 2 * 10^4`

## Approach: Measure the gaps

> Inside a gap sit in the middle; at either end of the row sit at the very edge.

**Three kinds of gap.** Between two people at `a` and `b`, the middle seat has distance `(b - a) / 2`. Before the first person the distance is their index, and after the last person it is the number of seats to the end. Take the largest.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0849/v2/MaximizeDistance.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0849/v2/MaximizeDistanceTest.java` | JUnit 6 tests |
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

* [v1-distance-from-both-sides](../v1-distance-from-both-sides/README.md): Distance from both sides (`O(n)` time, `O(n)` space)
