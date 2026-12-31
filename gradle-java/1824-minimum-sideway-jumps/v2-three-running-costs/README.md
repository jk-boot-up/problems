# 1824. Minimum Sideway Jumps — v2: Three running costs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-sideway-jumps/)

## Problem

A frog starts in lane 2 of a road with three lanes and moves from point 0 to `n`. `obstacles[i]` is the lane blocked at point `i` (0 for none). It moves forward if the lane is free at the next point, and can jump to any free lane at the same point. Return the fewest side jumps.

**Example**
```
[0,1,2,3,0]   → 2
[0,1,1,3,3,0] → 0
[0,2,1,0,3,0] → 2
```

**Constraints**
* `1 <= n <= 5 * 10^5`

## Approach: Three running costs

> Track the fewest side jumps needed to stand in each of the three lanes at every point.

**Dynamic programming with three values.** At each point the blocked lane costs infinity. Going straight keeps the cost of a lane. Every free lane can also be reached by one jump from the cheapest free lane at this point.

* Time: **O(n)** — constant work per point.
* Space: **O(1)** — three values.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1824/v2/MinSidewayJumps.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1824/v2/MinSidewayJumpsTest.java` | JUnit 6 tests |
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

* [v1-greedy-jump-only-when-blocked](../v1-greedy-jump-only-when-blocked/README.md): Greedy: jump only when blocked (`O(n)` time, `O(1)` space)
