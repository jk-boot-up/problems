# 1642. Furthest Building You Can Reach — v2: Ladders for the largest climbs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/furthest-building-you-can-reach/)

## Problem

Going from building `i` to a taller building `i + 1` takes either one ladder or as many bricks as the height difference. Going down or level is free. Return the furthest building index you can reach from building 0.

**Example**
```
heights = [4,2,7,6,9,14,12], bricks = 5, ladders = 1              → 4
heights = [4,12,2,7,3,18,20,3,19], bricks = 10, ladders = 2       → 7
heights = [14,3,19,3], bricks = 17, ladders = 0                   → 3
```

**Constraints**
* `1 <= heights.length <= 10^5`

## Approach: Ladders for the largest climbs

> Use ladders first; when they run out, turn the smallest ladder climb into bricks.

**Change your mind later.** A min-heap holds the climbs that currently use ladders. Add every climb; once there are more climbs than ladders, take out the smallest and pay for it with bricks. So the ladders always cover the largest
climbs so far. When the bricks go negative, the walk ends.

* Time: **O(n log L)** — `L` ladders in the heap.
* Space: **O(L)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1642/v2/FurthestBuilding.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1642/v2/FurthestBuildingTest.java` | JUnit 6 tests |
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

* [v1-binary-search-on-the-distance](../v1-binary-search-on-the-distance/README.md): Binary search on the distance (`O(n log² n)` time, `O(n)` space)
