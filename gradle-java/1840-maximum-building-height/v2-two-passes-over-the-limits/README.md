# 1840. Maximum Building Height — v2: Two passes over the limits

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-building-height/)

## Problem

Buildings `1 … n` stand in a row. Building 1 has height 0, neighbouring heights differ by at most 1, and `restrictions[i] = [id, maxHeight]` limits single buildings. Return the largest possible height of the tallest building.

**Example**
```
n = 5, restrictions = [[2,1],[4,1]]                 → 2
n = 6, restrictions = []                            → 5
n = 10, restrictions = [[5,3],[2,5],[7,4],[10,3]]   → 5
```

**Constraints**
* `2 <= n <= 10^9`, up to `10^5` restrictions

## Approach: Two passes over the limits

> Tighten each limit by its neighbours from both sides; the peak lies between two limits.

**Only restricted buildings matter.** Add `[1, 0]`, sort by id. From left to right, a limit is at most the previous one plus the distance; then the same from right to left. Now all limits can be reached at the same time. Between two of them with distance `d`, heights rise from both sides and meet at `(h1 + h2 + d) / 2`. Behind the last limit, the height rises until building `n`.

* Time: **O(r log r)** — sorting `r` restrictions.
* Space: **O(r)** — the sorted list.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1840/v2/MaximumBuildingHeight.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1840/v2/MaximumBuildingHeightTest.java` | JUnit 6 tests |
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

* [v1-compare-all-limits-with-each-other](../v1-compare-all-limits-with-each-other/README.md): Compare all limits with each other (`O(r²)` time, `O(r)` space)
