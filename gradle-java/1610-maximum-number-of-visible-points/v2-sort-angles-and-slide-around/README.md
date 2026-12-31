# 1610. Maximum Number of Visible Points — v2: Sort angles and slide around

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-visible-points/)

## Problem

You stand at `location` and can turn freely. Your field of view covers `angle` degrees, borders included. Return the largest number of points visible at once. Points at your own location are always visible.

**Example**
```
points = [[2,1],[2,2],[3,3]], angle = 90, location = [1,1] → 3
points = [[1,0],[2,1]], angle = 13, location = [1,1]       → 1
```

**Constraints**
* up to `10^5` points, `0 <= angle < 360`

## Approach: Sort angles and slide around

> Turn points into directions, sort them, and slide a window of the viewing angle around the full circle.

**Directions on a circle.** `atan2` gives the direction of each point; points at the location are counted apart. Sort the directions and append each again plus 360°, so that a window may cross the zero direction. For each left end, extend the right end as long as the difference is at most `angle` (plus a tiny tolerance for rounding).

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the directions.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1610/v2/MaxVisiblePoints.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1610/v2/MaxVisiblePointsTest.java` | JUnit 6 tests |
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

* [v1-start-at-every-point](../v1-start-at-every-point/README.md): Start at every point (`O(n²)` time, `O(n)` space)
