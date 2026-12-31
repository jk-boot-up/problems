# 1000. Minimum Cost to Merge Stones — v2: Merge as far as possible

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-merge-stones/)

## Problem

One move merges exactly `k` neighbouring piles into one and costs the number of stones in them. Return the lowest total cost to get a single pile, or `-1`.

**Example**
```
[3,2,4,1], k = 2   → 20
[3,2,4,1], k = 3   → -1
[3,5,1,2,6], k = 3 → 25
```

**Constraints**
* up to `30` piles, `2 <= k <= 30`

## Approach: Merge as far as possible

> For each interval, the number of piles that remain is fixed; only the cost must be minimized.

**Interval DP.** Each move removes `k - 1` piles, so one pile is possible only if `(n - 1) % (k - 1) == 0`. `cost[i][j]` is the lowest cost to reduce the interval as far as possible. Split it so that the left part becomes exactly one pile: its length is 1, k, 2k-1, …. If the whole interval can become one pile, add one last merge with the sum of all its stones.

* Time: **O(n³ / k)** — intervals times split positions.
* Space: **O(n²)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1000/v2/MergeStones.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1000/v2/MergeStonesTest.java` | JUnit 6 tests |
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

* [v1-number-of-piles-as-a-state](../v1-number-of-piles-as-a-state/README.md): Number of piles as a state (`O(n³)` time, `O(n² · k)` space)
