# 757. Set Intersection Size At Least Two — v1: Go backwards by start

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Intervals &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/set-intersection-size-at-least-two/)

## Problem

Return the smallest size of a set of integers that contains at least two numbers from each interval `[start, end]`.

**Example**
```
[[1,3],[3,7],[8,9]]       → 5
[[1,3],[1,4],[2,5],[3,5]] → 3
[[1,2],[2,3],[2,4],[4,5]] → 5
```

**Constraints**
* up to `3000` intervals

## Approach: Go backwards by start

> Count how many points each interval still needs, from the last start to the first.

**Open demand.** Sort by start, falling. Each interval still needs a number of points (0, 1 or 2). Take the smallest integers from its start on, as many as needed, and reduce the demand of all remaining intervals that contain them.

* Time: **O(n²)** — every chosen interval looks at all remaining ones.
* Space: **O(n)** — the demands.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0757/v1/IntersectionSizeTwo.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0757/v1/IntersectionSizeTwoTest.java` | JUnit 6 tests |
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

* [v2-remember-the-two-largest-points](../v2-remember-the-two-largest-points/README.md): Remember the two largest points (`O(n log n)` time, `O(n)` space)
