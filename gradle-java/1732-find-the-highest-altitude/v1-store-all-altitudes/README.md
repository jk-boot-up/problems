# 1732. Find the Highest Altitude — v1: Store all altitudes

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-highest-altitude/)

## Problem

A biker starts at altitude 0; `gain[i]` is the change from point `i` to point `i + 1`. Return the highest altitude reached.

**Example**
```
[-5,1,5,0,-7] → 1,   [-4,-3,-2,-1,4,3,2] → 0
```

**Constraints**
* `1 <= n <= 100`

## Approach: Store all altitudes

> Compute the altitude of each point first, then search the largest one.

**Two steps.** The altitudes are the prefix sums, starting with 0. Only the largest is needed, so the array could be avoided.

* Time: **O(n)** — two passes.
* Space: **O(n)** — all altitudes.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1732/v1/HighestAltitude.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1732/v1/HighestAltitudeTest.java` | JUnit 6 tests |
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

* [v2-running-sum](../v2-running-sum/README.md): Running sum (`O(n)` time, `O(1)` space)
