# 780. Reaching Points — v1: Search forwards

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reaching-points/)

## Problem

From `(x, y)` you may go to `(x + y, y)` or `(x, x + y)`. Return whether `(tx, ty)` can be reached from `(sx, sy)`.

**Example**
```
(1,1) → (3,5): true
(1,1) → (2,2): false
(1,1) → (1,1): true
```

**Constraints**
* `1 <= sx, sy, tx, ty <= 10^9`

## Approach: Search forwards

> Try both moves from the start and stop when a coordinate gets too large.

**Depth-first search.** Each point has two successors. Branches end once a coordinate passes the target.

* Time: **O(2^(tx + ty))** — two choices per move in the worst case.
* Space: **O(tx + ty)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0780/v1/ReachingPoints.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0780/v1/ReachingPointsTest.java` | JUnit 6 tests |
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

* [v2-subtract-one-step-at-a-time](../v2-subtract-one-step-at-a-time/README.md): Subtract one step at a time (`O(max(tx, ty))` time, `O(1)` space)
* [v3-go-backwards-with-modulo](../v3-go-backwards-with-modulo/README.md): Go backwards with modulo (`O(log max(tx, ty))` time, `O(1)` space)
