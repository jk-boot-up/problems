# 780. Reaching Points — v3: Go backwards with modulo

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

## Approach: Go backwards with modulo

> Backwards there is only one possible step: subtract the smaller coordinate from the larger, many times at once.

**Reverse with remainders.** The larger coordinate of a reachable point was just made by an addition, so the previous point is unique. Subtracting repeatedly is a modulo, as in Euclid's algorithm. Stop when a coordinate drops to its start value; then the
other must exceed its start by a multiple of the fixed coordinate.

* Time: **O(log max(tx, ty))** — like Euclid's algorithm.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0780/v3/ReachingPoints.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0780/v3/ReachingPointsTest.java` | JUnit 6 tests |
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

* [v1-search-forwards](../v1-search-forwards/README.md): Search forwards (`O(2^(tx + ty))` time, `O(tx + ty)` space)
* [v2-subtract-one-step-at-a-time](../v2-subtract-one-step-at-a-time/README.md): Subtract one step at a time (`O(max(tx, ty))` time, `O(1)` space)
