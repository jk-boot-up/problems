# 1610. Maximum Number of Visible Points — v1: Start at every point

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

## Approach: Start at every point

> The best view can be turned until its edge touches a point; test each of these views.

**Brute force.** For each direction, count all points whose direction is at most `angle` further counterclockwise.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the directions.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1610/v1/MaxVisiblePoints.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1610/v1/MaxVisiblePointsTest.java` | JUnit 6 tests |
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

* [v2-sort-angles-and-slide-around](../v2-sort-angles-and-slide-around/README.md): Sort angles and slide around (`O(n log n)` time, `O(n)` space)
