# 1344. Angle Between Hands of a Clock — v1: Move the clock minute by minute

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/angle-between-hands-of-a-clock/)

## Problem

Given `hour` (1–12) and `minutes` (0–59), return the smaller angle in degrees between the hour and minute hands.

**Example**
```
hour = 12, minutes = 30 → 165
hour = 3,  minutes = 30 → 75
hour = 3,  minutes = 15 → 7.5
```

**Constraints**
* answers within `10^-5` are accepted

## Approach: Move the clock minute by minute

> Start both hands at 12 and turn them until the time is reached.

**Simulation in half degrees.** Per minute, the minute hand moves 12 half degrees and the hour hand 1 half degree; a full turn has 720. Using whole numbers avoids rounding. After `60 · hour + minutes` steps, compare both positions.

* Time: **O(1)** — at most 779 steps.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1344/v1/ClockAngle.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1344/v1/ClockAngleTest.java` | JUnit 6 tests |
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

* [v2-position-of-each-hand](../v2-position-of-each-hand/README.md): Position of each hand (`O(1)` time, `O(1)` space)
